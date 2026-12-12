"""lines: the Python boundary of amtline.ilk, for sweeps of 1D radial runs (proto/amtflow/cavity/radial.py's Line).

    from amtline import lines
    res = lines.run(jobs, regularized=True)                    # labelled diagnostic only
    res = lines.run_parallel(jobs, procs=8, regularized=True)  # the same over processes

A result is the series Line.look() gave at each record, plus `dead`, `steps`, and provenance: which tier ran (`tier`), the library's
sha256 and whether that cell's evidence passed in the ledger at the current hash (`evidence`). It loads the libraries `ilk check` built
in this checkout (proto/build/amtline/scratch/), as clebsch_ctypes does. Parameters travel as float32 triples (hi, mid, lo)
whose sum is the binary64 value exactly (`trip`); the tiers widen them once. A run's recipe is therefore its float64 values, with no rounding.

Every tier returns the same bits (the column's contract, checked by tiers_agree()), and a run's bits do not depend on its batch mates.
"""
from __future__ import annotations

import ctypes
import hashlib
import json
import math
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROTO = HERE.parent
NF, LAWS = 16, "KTSQIYN"
FIELDS = ["t", "a", "adot", "L_wall", "u_wall", "r_yield", "out", "J", "torque", "work", "lost", "E_swirl", "E_elastic", "E_radial", "E_pressure"]
DEAD = [None, "the cavity closed", "blow-up", "makes energy", "step limit"]

# ---- ROUTING RESOLVER: the only code in this file that names a library or a cell. It routes to the scratch build that `ilk check`
# just verified in this checkout (not a published platform folder). `tier` None takes the column's own name, which the build binds to the
# best tier that passed on this host; a tier name takes that tier's cell (for comparing tiers).
SCRATCH = PROTO / "build" / "amtline" / "scratch"
_lib = None


def _load():
    global _lib
    if _lib is None:
        ext = ".dylib" if sys.platform == "darwin" else ".so"
        path = SCRATCH / f"libamtline{ext}"
        if not path.exists():
            raise RuntimeError(f"no {path}: run ilk check proto/amtline.ilk first")
        _lib = ctypes.CDLL(str(path))
    return _lib


def _cell(tier=None):
    lib = _load()
    fn = getattr(lib, "ilk_lrun" if tier is None else f"ilk_lrun__{tier}")
    fn.restype = None
    return fn


def bound_tier():
    """the tier the build bound to the column's own name here, from the build's binding.json"""
    return json.loads((SCRATCH / "binding.json").read_text()).get("lrun")


def library_sha():
    ext = ".dylib" if sys.platform == "darwin" else ".so"
    return hashlib.sha256((SCRATCH / f"libamtline{ext}").read_bytes()).hexdigest()[:16]


def ledger_status(tier):
    """PASS or not, for the lrun cell of `tier` on this platform, from proto/ledger.json (hash staleness is ilk's to judge: `ilk check`)"""
    import platform
    key = f"amtline:lrun/{tier}@{platform.system().lower()}-{platform.machine()}"
    try:
        return json.loads((PROTO / "ledger.json").read_text())["cells"].get(key, {}).get("status", "unchecked")
    except OSError:
        return "no ledger"
# ---- END ROUTING RESOLVER


def _f32(a):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))


def trip(a):
    """float64 values -> float32 triples (hi, mid, lo), flat, whose sum (hi + mid) + lo is each value exactly. Checked, not assumed"""
    x = np.asarray(a, np.float64).ravel()
    hi = x.astype(np.float32); r = np.where(np.isfinite(x), x - hi.astype(np.float64), 0.0)        # an infinity travels as (inf, 0, 0)
    mid = r.astype(np.float32); lo = (r - mid.astype(np.float64)).astype(np.float32)
    back = (hi.astype(np.float64) + mid.astype(np.float64)) + lo.astype(np.float64)
    if not np.array_equal(back, x, equal_nan=False) or np.isnan(x).any():
        raise ValueError("a parameter is not carried exactly by three float32 (subnormal or non-finite?)")
    return np.ascontiguousarray(np.stack([hi, mid, lo], 1).ravel())


def recipe(job, T, every):
    """a job as the column's arrays (float64, exact): the numbers a run is defined by"""
    g = _radial()
    a, G, R = job["a"], job["G"], job.get("R")
    mu = job.get("mu", g.MU)
    tr = job.get("tr", g.R_E)
    ph = [a, G if np.isscalar(G) else float(G), R if R else 1.0, mu, tr, g.VS, g.NU_VISC, 1.0]
    dr = [job["p_out"], job["p_in"], job.get("u_wall", 0.0)]
    return np.array(ph, np.float64), np.array(dr, np.float64), np.float64(job.get("cfl", 0.4)), np.array([T, every], np.float64), np.float64(job.get("rout", 20.0))


def _radial():
    sys.path[:0] = [str(PROTO / "amtflow" / "cavity")]
    import radial
    return radial


def _modes(job):
    return (LAWS.index(job["law"]), ("spin", "curv", "fixed").index(job["hold"]), ("alm", "ucm").index(job.get("convected", "alm")),
            ("free", "driven").index(job.get("wall", "free")), ("mean", "min", "max").index(job.get("face", "mean")), int(bool(job.get("R"))))


def call(arrs, B, N, n0, R, modes, maxsteps, tier=None, *, regularized=None):
    """one call of the column on B runs; arrs = (phys, drv, cfl, tm, ro) flat arrays, taken as float64 and sent exactly; returns [B, R + 1, NF] float64"""
    _gate(regularized)
    phys, drv, cfl, tm, ro = (trip(a) for a in arrs)
    rec = np.zeros((B * (R + 1) * NF, 2), np.int32)
    fn = _cell(tier)
    L = ctypes.c_long
    fn(rec.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), _f32(phys), _f32(drv), _f32(cfl), _f32(tm), _f32(ro), L(B), L(N), L(n0), L(R), *(L(m) for m in modes), L(maxsteps))
    return rec.view(np.float64).reshape(B, R + 1, NF)


REGULARIZED = ("gated (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): lrun and crun replay paths with regularizations "
               "(lrun = cavity/radial.py's Line: alpha_s^2 clipped at 0, 1e-12 floors and offsets, a stop at a < 0.01 a0 labelled 'closed'; "
               "crun = core1d's regularized path: artificial viscosity, floors). Pass regularized=True to run them as a labelled diagnostic; "
               "audit: proto/amtflow/SHATTER-STRICT.md section 7")


def _gate(regularized):
    if regularized is not True:
        raise PermissionError(REGULARIZED)


def run(jobs, T=100.0, every=0.25, tau0=None, maxsteps=1_500_000, tier=None, batch=64, regularized=None):
    """jobs -> results, same order. T and every in tau0 units (as rung0b's work()); jobs of one mode set and grid are batched together.
    regularized=True is required: the path is diagnostic only (see REGULARIZED).
    A job may carry its own `T`, `every`, `maxsteps`."""
    _gate(regularized)
    rad = _radial()
    tau0 = tau0 or rad.TAU0
    groups = {}
    for i, j in enumerate(jobs):
        key = (j["N"], *_modes(j), j.get("T", T), j.get("every", every), j.get("maxsteps", maxsteps))
        groups.setdefault(key, []).append(i)
    out = [None] * len(jobs)
    for key, idx in groups.items():
        N, law, hold, kind, wall, face, prof, Tj, ev, ms = key
        n = int(round(Tj / ev))
        R = n + 1
        for s in range(0, len(idx), batch):
            part = idx[s:s + batch]
            rs = [recipe(jobs[i], Tj * tau0, ev * tau0) for i in part]
            arrs = (np.concatenate([r[0] for r in rs]), np.concatenate([r[1] for r in rs]), np.array([r[2] for r in rs]),
                    np.concatenate([r[3] for r in rs]), np.array([r[4] for r in rs]))
            rec = call(arrs, len(part), N, N // 4, R, (law, hold, kind, wall, face, prof), ms, tier, regularized=regularized)
            for b, i in enumerate(part):
                nrec = int(rec[b, R, 3])
                d = {k: rec[b, :nrec, f].copy() for f, k in enumerate(FIELDS)}
                d.update(tau=d["t"] / tau0, steps=int(rec[b, R, 0]), dead=DEAD[int(rec[b, R, 1])], E0=float(rec[b, R, 2]), job=jobs[i]["id"] if "id" in jobs[i] else i)
                out[i] = d
    t = tier or bound_tier()
    for d in out:
        d.update(tier=t, lib=library_sha(), evidence=ledger_status(t), scope="regularized diagnostic")
    return out


def _work(a):
    jobs, kw = a
    t0 = time.process_time()
    res = run(jobs, **kw)
    cpu = time.process_time() - t0
    return res, cpu


def run_parallel(jobs, procs=None, chunk=4, hints=None, return_cpu=False, **kw):
    """the same over `procs` processes (default: every core, one numeric thread each). Jobs of one mode and grid are cut into groups of `chunk` (four: one SIMD
    group) with similar expected lengths (`hints`: expected steps per job, e.g. from an earlier sweep; default N x T), and the groups are dealt longest first, so
    that a run that cannot be shortened (a run is sequential) starts first and the short ones fill in around it.
    regularized=True is required, as for run; checked here, before any worker starts"""
    _gate(kw.get("regularized"))
    procs = procs or os.cpu_count()
    T = kw.get("T", 100.0)
    h = hints or [j["N"] * j.get("T", T) for j in jobs]
    order = sorted(range(len(jobs)), key=lambda i: (jobs[i]["N"], jobs[i]["law"], jobs[i]["hold"], jobs[i].get("convected", ""), jobs[i].get("wall", ""),
                                                    jobs[i].get("face", ""), bool(jobs[i].get("R")), -h[i]))
    chunks = [order[i:i + chunk] for i in range(0, len(order), chunk)]
    # a task is a few groups of one mode, so that lanes refill from runs of the same kind
    chunks.sort(key=lambda c: -sum(h[i] for i in c))
    out, cpu = [None] * len(jobs), 0.0
    with mp.get_context("spawn").Pool(procs) as pool:
        for ids, (res, c) in zip(chunks, pool.imap(_work, [([jobs[i] for i in c], kw) for c in chunks])):
            cpu += c
            for i, r in zip(ids, res):
                out[i] = r
    return (out, cpu) if return_cpu else out


# ---- the compressible column (crun)
def _cell_c(tier=None):
    fn = getattr(_load(), "ilk_crun" if tier is None else f"ilk_crun__{tier}")
    fn.restype = None
    return fn


def call_crun(arrs, B, N, n0, R, modes, maxsteps, tier=None, state=None, regularized=None):
    """one call of crun on B runs; arrs = (pc, law, alpha, cl, geo, ro, tmarks), taken as float64 and sent exactly; modes = (press, load, test, broken, mzero); state None starts fresh. Returns (records
    [B, R + 1, 24], states [B, S]); pass the states back as `state` to continue each run through the next marks.
    regularized=True is required: crun has no strict path (it mirrors core1d's regularized one: artificial viscosity, the 1e-12 start
    floor, the 1e-300 clamps, and a stop at r_wall < 0.01 a0 reported as a death). See REGULARIZED and proto/amtflow/STRICT-GATES.md"""
    _gate(regularized)
    pcv, law, alp, cl, geo, ro, tm = (trip(a) for a in arrs)
    S = 16 + 7 * (N + 1) + 2 * N
    rec = np.zeros((B * (R + 1) * 24, 2), np.int32)
    st = np.zeros((B * S, 2), np.int32) if state is None else np.ascontiguousarray(state, np.float64).reshape(B * S).view(np.int32).reshape(B * S, 2).copy()
    L = ctypes.c_long
    _cell_c(tier)(rec.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), st.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), _f32(pcv), _f32(law), _f32(alp), _f32(cl), _f32(geo), _f32(ro), _f32(tm),
                  L(B), L(N), L(n0), L(R), *(L(m) for m in modes[:4]), L(modes[4]), L(0 if state is not None else 1), L(maxsteps))
    return rec.view(np.float64).reshape(B, R + 1, 24), st.view(np.float64).reshape(B, S)


def s1_jobs(jobs, marks, N=None, maxsteps=10 ** 9, tier=None, batch=32, regularized=None):
    """sweep1d.py's work() through the native column, rows only: for each S1 job (dicts as sweep1d.jobs() makes them) the records at `marks` (turns; 0 is added),
    stopping where work() stops. Returns one dict per job: `rows` (list of dicts with the keys of core1d.Run.look() plus E_near, J_near and turn), `dead`
    (None, 'blow-up', 'the cavity closed', 'spun down', 'books'), `steps`, and `tier`. Profiles and snapshots are not made here; call_crun(state=...) continues a run.
    Jobs of one mode set are batched together."""
    _gate(regularized)
    sys.path[:0] = [str(PROTO / "amtflow" / "shatter"), str(PROTO / "amtline.ilk")]
    import hooks
    core = hooks._core1d()
    AXN = ("de", "tresca_k", "heal", "tr", "place", "mu")
    PRIM = ["t", "a", "G", "u_wall", "rho_wall", "r_broken", "n_broken", "voids_inside", "J", "books", "lost", "lostq", "E_radial", "E_swirl", "E_internal", "E_elastic", "E_outer", "E_total", "E_near", "J_near"]
    groups = {}
    for i, j in enumerate(jobs):
        L = j["law"]
        key = (hooks.PRESS.index(L["press"]), hooks.LOAD.index(L["load"]), hooks.TEST.index(L["test"]), hooks.BROKEN.index(L["broken"]), int(bool(j.get("ideal"))), j.get("N", N or 600))
        groups.setdefault(key, []).append(i)
    out = [None] * len(jobs)
    R = 1 + len(marks)
    for key, idx in groups.items():
        modes, n = key[:5], key[5]
        for s0 in range(0, len(idx), batch):
            part = idx[s0:s0 + batch]
            jb = [jobs[i] for i in part]
            B = len(jb)
            pcv = np.array([j["law"]["pc"] for j in jb], np.float64)
            law = np.array([[j["law"][a] for a in AXN] + [j["cq"]] for j in jb], np.float64)
            alp = np.array([j["law"]["alpha"] for j in jb], np.float64)
            clv = np.array([j["law"]["cl"] for j in jb], np.float64)
            geo = np.array([[j["a0"], j["gf"]] for j in jb], np.float64)
            ro = np.full(B, 1000.0, np.float64)
            uw = [core.wall_speed(j["law"]["press"], j["law"]["pc"]) for j in jb]
            tm = np.array([[0.0] + [m * 2 * math.pi * j["a0"] / u for m in marks] for j, u in zip(jb, uw)], np.float64)
            rec, st = call_crun((pcv, law.ravel(), alp, clv, geo.ravel(), ro, tm.ravel()), B, n, 40 * n // 600, R, modes, maxsteps, tier, regularized=True)
            for b, i in enumerate(part):
                k = int(rec[b, R, 2])
                rows = [dict(zip(PRIM, rec[b, r, :20].tolist()), turn=([0.0] + list(marks))[r]) for r in range(k)]
                out[i] = dict(rows=rows, dead=[None, "blow-up", "the cavity closed", "spun down", "books", "step limit"][int(rec[b, R, 1])], steps=int(rec[b, R, 0]), tier=tier or bound_tier(), id=jobs[i].get("id"))
    return out
