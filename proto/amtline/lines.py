"""lines: the Python boundary of amtline.ilk, for sweeps of 1D radial runs (proto/amtflow/cavity/radial.py's Line).

    from amtline import lines
    res = lines.run(jobs)                    # jobs: dicts as cavity/rung0b.py makes them -> one result per job, same order
    res = lines.run_parallel(jobs, procs=8)  # the same over processes, each process batching its share

A result is the series Line.look() gave at each record, plus `dead`, `steps`, and provenance: which tier ran (`tier`), the library's
sha256 and whether that cell's evidence passed in the ledger at the current hash (`evidence`). It loads the libraries `ilk check` built
in this checkout (proto/build/amtline/scratch/), as clebsch_ctypes does. Parameters travel as float32 (the column's contract); this
module rounds them once, so a run's recipe is the float32 values, and `recipe()` returns them.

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


def recipe(job, T, every):
    """a job as the column's arrays (float32): the numbers a run is defined by"""
    g = _radial()
    a, G, R = job["a"], job["G"], job.get("R")
    mu = job.get("mu", g.MU)
    tr = job.get("tr", g.R_E)
    ph = [a, G if np.isscalar(G) else float(G), R if R else 1.0, mu, tr, g.VS, g.NU_VISC, 1.0]
    dr = [job["p_out"], job["p_in"], job.get("u_wall", 0.0)]
    return np.array(ph, np.float32), np.array(dr, np.float32), np.float32(job.get("cfl", 0.4)), np.array([T, every], np.float32), np.float32(job.get("rout", 20.0))


def _radial():
    sys.path[:0] = [str(PROTO / "amtflow" / "cavity")]
    import radial
    return radial


def _modes(job):
    return (LAWS.index(job["law"]), ("spin", "curv", "fixed").index(job["hold"]), ("alm", "ucm").index(job.get("convected", "alm")),
            ("free", "driven").index(job.get("wall", "free")), ("mean", "min", "max").index(job.get("face", "mean")), int(bool(job.get("R"))))


def call(arrs, B, N, n0, R, modes, maxsteps, tier=None):
    """one call of the column on B runs; arrs = (phys, drv, cfl, tm, ro) float32 flat arrays; returns [B, R + 1, NF] float64"""
    phys, drv, cfl, tm, ro = (np.ascontiguousarray(a, np.float32) for a in arrs)
    rec = np.zeros((B * (R + 1) * NF, 2), np.int32)
    fn = _cell(tier)
    L = ctypes.c_long
    fn(rec.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), _f32(phys), _f32(drv), _f32(cfl), _f32(tm), _f32(ro), L(B), L(N), L(n0), L(R), *(L(m) for m in modes), L(maxsteps))
    return rec.view(np.float64).reshape(B, R + 1, NF)


def run(jobs, T=100.0, every=0.25, tau0=None, maxsteps=1_500_000, tier=None, batch=64):
    """jobs -> results, same order. T and every in tau0 units (as rung0b's work()); jobs of one mode set and grid are batched together.
    A job may carry its own `T`, `every`, `maxsteps`."""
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
            rec = call(arrs, len(part), N, N // 4, R, (law, hold, kind, wall, face, prof), ms, tier)
            for b, i in enumerate(part):
                nrec = int(rec[b, R, 3])
                d = {k: rec[b, :nrec, f].copy() for f, k in enumerate(FIELDS)}
                d.update(tau=d["t"] / tau0, steps=int(rec[b, R, 0]), dead=DEAD[int(rec[b, R, 1])], E0=float(rec[b, R, 2]), job=jobs[i]["id"] if "id" in jobs[i] else i)
                out[i] = d
    t = tier or bound_tier()
    for d in out:
        d.update(tier=t, lib=library_sha(), evidence=ledger_status(t))
    return out


def _work(a):
    jobs, kw = a
    return run(jobs, **kw)


def run_parallel(jobs, procs=None, chunk=16, **kw):
    """the same over `procs` processes (default: every core, one numeric thread each); jobs are dealt in chunks sorted by grid and mode so
    that a batch holds runs of one kind and length"""
    procs = procs or os.cpu_count()
    order = sorted(range(len(jobs)), key=lambda i: (jobs[i]["N"], jobs[i]["law"], jobs[i]["hold"], jobs[i].get("convected", ""), jobs[i].get("wall", ""),
                                                    jobs[i].get("face", ""), bool(jobs[i].get("R"))))
    chunks = [order[i:i + chunk] for i in range(0, len(order), chunk)]
    out = [None] * len(jobs)
    with mp.get_context("spawn").Pool(procs) as pool:
        for ids, res in zip(chunks, pool.imap(_work, [([jobs[i] for i in c], kw) for c in chunks])):
            for i, r in zip(ids, res):
                out[i] = r
    return out


# ---- the compressible column (crun)
def _cell_c(tier=None):
    fn = getattr(_load(), "ilk_crun" if tier is None else f"ilk_crun__{tier}")
    fn.restype = None
    return fn


def call_crun(arrs, B, N, n0, R, modes, maxsteps, tier=None, state=None):
    """one call of crun on B runs; arrs = (pc, law, alpha, cl, geo, ro, tmarks) float32; modes = (press, load, test, broken, mzero); state None starts fresh. Returns (records
    [B, R + 1, 24], states [B, S]); pass the states back as `state` to continue each run through the next marks"""
    pcv, law, alp, cl, geo, ro, tm = (np.ascontiguousarray(a, np.float32) for a in arrs)
    S = 16 + 7 * (N + 1) + 2 * N
    rec = np.zeros((B * (R + 1) * 24, 2), np.int32)
    st = np.zeros((B * S, 2), np.int32) if state is None else np.ascontiguousarray(state, np.float64).reshape(B * S).view(np.int32).reshape(B * S, 2).copy()
    L = ctypes.c_long
    _cell_c(tier)(rec.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), st.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), _f32(pcv), _f32(law), _f32(alp), _f32(cl), _f32(geo), _f32(ro), _f32(tm),
                  L(B), L(N), L(n0), L(R), *(L(m) for m in modes[:4]), L(modes[4]), L(0 if state is not None else 1), L(maxsteps))
    return rec.view(np.float64).reshape(B, R + 1, 24), st.view(np.float64).reshape(B, S)
