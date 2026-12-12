#!/usr/bin/env python3
"""One campaign run: run id in, one amtstream run out.

    python run.py RUN_ID [--tier sweep|refine|hero] [--t-end TAU0] [--data ~/amtflow-data] [--cfl 0.5] [--stage S1]
                  [--pair-with ID] [--fresh] [--keep-going]
    python run.py --check-ids ID...                         parse and build (CPU) without running
    python run.py caps                                      what this runner can do, as JSON (loop contract)
    python run.py run --spec S.json --root STREAMS --ckpt DIR --status F.json --receipts DIR [--resume]     (loop contract)

RUN_ID   <ic>.<level>.<reading>.<amp>.N<grid>.s<seed>[.<variant>]     e.g.  n.M0r2000.R1.A1.N192.s0.chaos
         ic       a row of GOVERNING section 5 (nucleon.py), or b0300 for pitch 0.300, or d2 t3 he3 he4 (nuclides)
         level    M0r<Re> M1 M1b M2a M2b M3
         variant  tokens joined by '+': chaos noise mirror hero bundle X_b X_b_R X_scale X_M X_tw X_oval X_sgn cfl0.25 box6
                  sig0.75 dealias_alt f64 (CPU, float64). A prefix `swap:` or `ladder:` is allowed and ignored
Output   DATA/streams/RUN_ID/       the stream (proto/amtstream), named by REPORT-SHAPE section 3
         DATA/ckpt/RUN_ID/          restart state; rerunning the same command resumes from it
         DATA/status/RUN_ID.json    {state: running|done|aborted|blowup|interrupted|failed, t_tau0, eta_s, ...}, each minute
GPU      takes the host's GPU lock (~/ilk-lanes/amtflow-env/gpu.lock) and waits for it, except under `run` (the loop holds
         it) or AMTFLOW_GPULOCK=held; f64 runs on the CPU need none
Exit     0 done (or already done) · 2 bad id, option or spec · 3 aborted by an instrument check (receipt)
         4 blow-up (by RUN_ID: after one retry at half the step; under `run` the loop does the retry)
         5 not supported on this host · 75 stopped by SIGTERM with a checkpoint (run again to resume)
Stops    at the horizon, or 5 tau0 after the knot has lost its identity (PLAN section 4), unless --keep-going.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import math
import os
import re
import shutil
import signal
import sys
import time
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtstream")]
import torch  # noqa: E402
import amtstream as ams  # noqa: E402
from strict import STRICT, IDENTITY, Unresolved  # noqa: E402
import cores, measure as M, nucleon as NU, prov, solver as S, terms  # noqa: E402

TAU0 = NU.TAU0
PREREG_SHA = "94ca1d6c37fa28021dd3227bcb7df8248ca8ace9ab4d0ec88bfa197583245a55"
AMENDMENTS = ["A-001", "A-002", "A-003", "A-004"]
ID = re.compile(r"^(?P<ic>[A-Za-z0-9_]+)\.(?P<level>M0r\d+|M1b|M1|M2a|M2b|M3)\.(?P<reading>R[123])\.(?P<amp>A[12])"
                r"\.N(?P<N>\d+)\.s(?P<seed>\d+)(?:\.(?P<variant>[A-Za-z0-9_:+.-]+))?$")
SLICES = ["slice_eq", "slice_ax0", "slice_ax1", "slice_ax2", "slice_th0", "slice_th1", "slice_th2"]
# Core lines are traced at every diag sample, 0.05 tau0 (PREREG section 5). u_trk is the velocity on 80^3 every 0.25: the tracker works on vorticity filtered at 0.7 sigma, which damps what
# 80^3 drops to 1e-3, so the tracking can be redone from disk. Crops at full resolution (w_core, ~20 MB each) are refine/hero
CAD = dict(diag=0.05, core=0.05, trk=0.25, hist=0.5, u_lo=1.0)                              # tau0
# per tier, on top of CAD. Probes ride on core samples: they need the current core line
TIER = dict(sweep={}, refine=dict(w_core=0.5, slices=0.25, u_mid=0.5, tracers=0.1, probes=0.25, ckpt=10.0),
            hero=dict(w_core=0.5, slices=0.1, tracers=0.05, probes=0.1, vid=0.1, stream=0.5, ckpt=5.0))


def parse(rid):
    m = ID.match(rid)
    if not m:
        raise ValueError(f"bad run id {rid!r}")
    d = m.groupdict()
    d["N"], d["seed"] = int(d["N"]), int(d["seed"])
    v = dict(chaos=False, noise=False, mirror=False, swap=None, cfl=None, box=None, sigma=1.0, sphere=False, f64=False)
    for tok in filter(None, (d["variant"] or "").split("+")):
        x = tok.split(":", 1)[-1]
        m = re.match(r"^(cfl|box|sig)(\d+(?:\.\d+)?)$", x)
        if x in ("chaos", "noise", "mirror", "f64"):
            v[x] = True
        elif x == "dealias_alt":
            v["sphere"] = True
        elif x in NU.SWAPS + ["bundle"]:
            v["swap"] = x
        elif m:
            v[dict(cfl="cfl", box="box", sig="sigma")[m.group(1)]] = float(m.group(2))
        elif x != "hero":
            raise ValueError(f"unknown variant {tok!r}")
    return d, v


def jdump(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    t = path.with_suffix(".tmp")
    t.write_text(json.dumps(ams._jsonable(obj), indent=1) + "\n")
    os.replace(t, path)


def resume_writer(root, rid, seq, checkpoint_identity):
    """reopen a run's stream at record number `seq`: later records (made after the checkpoint) are dropped"""
    d = Path(root) / rid
    w = object.__new__(ams.Writer)
    w.root, w.id, w.dir = Path(root), rid, d
    w.meta = json.loads((d / "run.json").read_text())
    # Check before truncating the stream: a legacy resume into a strict stream would
    # otherwise publish regularized arithmetic with the original strict identity.
    params = w.meta["params"]
    stream_identity = {k: params.get(k) for k in checkpoint_identity}
    if (checkpoint_identity != stream_identity or checkpoint_identity["solver_identity"] != IDENTITY
            or w.meta.get("synthetic") or w.meta.get("run") != rid):
        raise ValueError("incompatible solver checkpoint/stream; use a separate fresh run")
    w.synthetic, w.compress, w.t_units = False, False, w.meta["t_units"]
    keep = []
    for line in (d / "records.jsonl").read_bytes().splitlines(True):
        if not line.endswith(b"\n"):
            continue
        record = json.loads(line)
        if record["kind"] == "end" or record["kind"] == "event" and record["name"] == "unresolved":
            raise ValueError("cannot resume a closed or unresolved stream")
        if len(keep) < seq:
            keep.append(line)
    if len(keep) < seq:
        raise RuntimeError("stream shorter than its checkpoint")
    ams._atomic_write(d / "records.jsonl", b"".join(keep))
    for f in (d / "chunks").iterdir():
        if int(f.name[:8]) >= seq:
            f.unlink()
    w.seq, w.t0 = seq, time.time() - (json.loads(keep[-1])["wall"] if keep else 0)
    w._log = open(d / "records.jsonl", "ab")
    w.event("resume", {"seq": seq})
    return w


class Run:
    def __init__(self, a, loop=False):
        self.a, (self.d, self.v) = a, parse(a.id)
        if loop:
            self.v["cfl"] = None                                                  # the spec's cfl is final (the loop halves it on a retry)
        d, v = self.d, self.v
        self.level = d["level"]
        self.t_end = a.t_end * TAU0
        self.cfl = v["cfl"] or a.cfl
        self.box = v["box"] or (6.0 if self.level == "M2a" else 4.0)
        self.data = Path(a.data).expanduser()
        self.streams = Path(a.root) if a.root else self.data / "streams"
        self.ck = Path(a.ckpt) if a.ckpt else self.data / "ckpt" / a.id
        self.receipts = Path(a.receipts) if a.receipts else self.data / "receipts" / "aborts"
        self.statusf = Path(a.status) if a.status else self.data / "status" / f"{a.id}.json"
        self.receipt = None
        self.dev = torch.device("cpu") if v["f64"] else S.pick_device()
        self.g = S.Grid(d["N"], self.box, self.dev, torch.float64 if v["f64"] else torch.float32)
        if v["sphere"]:
            self.g.sphere()
        self.tier = dict(CAD, **TIER[a.tier])
        ic = d["ic"] + ("_bar" if v["mirror"] else "") + (f":{v['swap']}" if v["swap"] else "")
        kw = dict(reading=d["reading"], amp=d["amp"], seed=d["seed"], box=self.box, sigma_ratio=v["sigma"])
        self.ic = NU.nuclide(d["ic"], **kw) if d["ic"] in NU.NUCLIDES else NU.build(ic, **kw)
        self.X0s = self.ic.get("X0s") or [self.ic["X0"]]
        self.sig, self.Gam = self.ic["sigma"], self.ic["Gamma"]
        self.w_line = self.Gam / (math.pi * self.sig ** 2)
        # one histogram scale per amplitude, so that every kind shares bins (the neutron's straight-tube peak)
        G = NU.gamma(NU.M_N) if d["amp"] == "A1" else 2 * math.pi * NU.r_t(NU.M_N) * NU.VS
        self.w_ref = G / (math.pi * NU.r_t(NU.M_N) ** 2)
        self.model = terms.model(self.level, self.Gam, self.ic["M"])              # nu, terms, provenance
        self.workers = max(2, min(6, (os.cpu_count() or 4) - 2))
        self.pool = cf.ProcessPoolExecutor(self.workers, mp_context=__import__("multiprocessing").get_context("spawn"))
        self.jobs, self.rows = [], []                                             # core jobs in flight; diag rows waiting for them
        self.st = dict(next={}, E0=None, Eint=0.0, last=None, w0=None, dmin_ok=True, hist=[], t_first=None, t_untie=None, t_core=None,
                       t_rec=None, t_near=None, events=[], wall=0.0, dt_scale=1.0, gaps=[], knot0=None, gap_below=None, last_vals={})
        self.stopping = False

    # ---- start or resume
    def identity(self):
        identity = dict(solver_identity=IDENTITY, solver_backend=self.g.dev.type, amt_terms=self.model.prov,
                        grid_N=self.g.N, box_fm=self.box, level=self.level, cfl=self.cfl, tier=self.a.tier,
                        precision="float64" if self.v["f64"] else "float32", recipe_id=self.a.id)
        if STRICT and self.g.dev.type == "cuda":
            # Reject pre-fix strict-2 checkpoints, including mixed measurement histories.
            identity["compliance_divisor"] = "device"
        return identity

    def lock(self):
        """one process per run: a second one on the same stream would interleave its records"""
        import fcntl
        self.ck.parent.mkdir(parents=True, exist_ok=True)
        self._lk = open(self.ck.parent / f"{self.a.id}.lock", "w")
        try:
            fcntl.flock(self._lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            print(f"{self.a.id}: another process is running it", file=sys.stderr)
            os._exit(5)

    def open(self):
        rid, st = self.a.id, self.streams
        d = st / rid
        if self.a.fresh:
            shutil.rmtree(d, ignore_errors=True); shutil.rmtree(self.ck, ignore_errors=True)
        if (self.ck / "state.json").exists() and d.exists():
            self.st = json.loads((self.ck / "state.json").read_text())
            if self.st.get("identity") != self.identity():
                raise ValueError("missing or incompatible checkpoint identity; use a separate fresh run")
            z = np.load(self.ck / "field.npz")
            uh = torch.as_tensor(z["uh"], device=self.dev)
            self.flow = self.model.flow(self.g, uh, tracers=z["X"] if "X" in z else None)
            self.flow.t += self.st["t"]; self.flow.steps = self.st["step"]
            self.flow.diss += self.st["Eint"] / self.g.L ** 3
            self.meter = M.Meter(self.g, self.w_ref, self.st["w0"], self.st["centroid"])
            self.model.start(self.flow, self.st["w0"])
            self.w = resume_writer(st, rid, self.st["seq"], self.st["identity"])
            self.last_line = None
            print(f"resumed {rid} at t = {self.st['t'] / TAU0:.2f} tau0", flush=True)
            return
        if d.exists() or (self.ck / "state.json").exists():
            raise ValueError("unpaired stream/checkpoint; preserve it and choose a fresh data directory")
        g, ic = self.g, self.ic
        uh = 0
        if ic["w"] is not None:
            uh = uh + S.blobs(g, *(q[None] for q in ic["w"]))
        if ic["v"] is not None:
            uh = uh + g.project(S.blobs(g, *(q[None] for q in ic["v"]), raw=True))
        uh = self.perturb(uh)
        self.flow = self.model.flow(g, uh, tracers=self.tracers0() if "tracers" in self.tier else None)
        w2 = (g.phys(g.curl(uh[:, :3])) ** 2).sum(1)
        w0 = float(w2.max().sqrt())
        self.st["w0"] = w0
        self.meter = M.Meter(g, self.w_ref, w0, np.mean([X.mean(0) for X in self.X0s], 0))
        self.model.start(self.flow, w0)
        p = self.params()
        self.w = ams.Writer(st, label=rid, params=p, synthetic=False, solver="proto/amtflow/solver.py", run_id=rid,
                            device=prov.stamp(self.dev)["device"], seed=self.d["seed"], series=self.d["ic"], t_units="fm/c",
                            units=dict(length="fm", speed="c", time="fm/c", density="1 (rho_tau)"), extra=dict(code=prov.stamp(self.dev)))
        self.last_line = None

    def perturb(self, uh):
        amp = 1e-6 if self.v["chaos"] else 1e-3 if self.v["noise"] else 0.0
        self.amp, self.pseed = amp, None
        if not amp:
            return uh
        # the same physical field on every grid: |k_i| <= 12 (a quarter of k_max at N = 144; PREREG 7.1 asks < k_max/4)
        g, kc = self.g, min(12, self.g.K)
        self.pseed = [2026, 1210, self.d["seed"], 77]
        rng = np.random.default_rng(self.pseed)
        n = 2 * 12 + 1
        z = rng.normal(size=(3, n, n, 13, 2))
        z = (z[..., 0] + 1j * z[..., 1])
        idx = np.r_[0:13, -12:0]                                                  # wavenumber of each slot
        h = np.zeros((1, 3, 2 * g.K + 1, 2 * g.K + 1, g.K + 1), np.complex128)
        for i, a in enumerate(idx):
            for j, b in enumerate(idx):
                if abs(a) <= kc and abs(b) <= kc:
                    h[0, :, a, b, : kc + 1] = z[:, i, j, : kc + 1]
        q = torch.as_tensor(h, dtype=g.cdt, device=g.dev)
        q = g.project(g.compact(g.phys(q)))                                       # real, solenoidal
        rms = lambda f: float(((f.real ** 2 + f.imag ** 2) * g.wt).sum().sqrt())
        return uh + q * (amp * rms(uh) / rms(q))

    def tracers0(self):
        """PREREG/REPORT-SHAPE 3.2: 4 groups of 1024"""
        rng = np.random.default_rng([2026, 1210, self.d["seed"], 5])
        X, s = self.X0s[0], self.sig
        n = len(X)
        T = NU.d1(X); T /= np.linalg.norm(T, axis=1)[:, None]
        def around(r):
            i = (np.arange(1024) * n) // 1024
            a = rng.uniform(0, 2 * np.pi, 1024)
            F = np.stack([np.stack(M_, 0) for M_ in (cores.topo._frame(t) for t in T[i])])
            return X[i] + r * (np.cos(a)[:, None] * F[:, 0] + np.sin(a)[:, None] * F[:, 1])
        c, ax = X.mean(0), np.asarray(self.ic["axis"])
        e1, e2 = cores.topo._frame(ax)
        rho = np.linalg.norm((X - c) - ((X - c) @ ax)[:, None] * ax, axis=1)
        r, a = rho.min() * np.sqrt(rng.uniform(0, 1, 1024)), rng.uniform(0, 2 * np.pi, 1024)
        disc = c + (r * np.cos(a))[:, None] * e1 + (r * np.sin(a))[:, None] * e2
        q = rng.normal(size=(1024, 3)); q /= np.linalg.norm(q, axis=1)[:, None]
        return np.concatenate([around(0.5 * s), around(s), disc, c + 1.5 * rho.max() * q])[None]

    def params(self):
        d, v = self.d, self.v
        lad = dict(cfl="dt", box="box", sig="sigma", f64="precision", dealias_alt="dealias")
        control = (self.a.control if getattr(self.a, "control", None) else "chaos" if v["chaos"] else "noise" if v["noise"] else
                   "mirror" if v["mirror"] or d["ic"].endswith("_bar") else "bundle" if v["swap"] == "bundle" else f"swap:{v['swap']}" if v["swap"] else
                   next((f"ladder:{n}" for k, n in lad.items() if k in (d["variant"] or "")), "none"))
        p = dict(self.ic["params"])
        p.update(self.identity(), ic=d["ic"], nu=self.model.nu, Re_Gamma=self.Gam / self.model.nu,
                 dt="adaptive: cfl dx / max(|ux|+|uy|+|uz|)" + self.model.dt_note, dealias="2/3 sphere" if v["sphere"] else "2/3 cube",
                 perturb_amp=self.amp, perturb_seed=self.pseed, control=control, pair_with=self.a.pair_with,
                 stage=self.a.stage, prereg_sha256=PREREG_SHA, amendments=AMENDMENTS, tau0_fm_c=TAU0, t_planck_fm_c=1.6163e-20, alpha=NU.ALPHA,
                 t_end_tau0=self.a.t_end, cells_per_sigma=self.sig / self.g.dx, smoke_only=bool(self.sig / self.g.dx < 4), slices=self.planes(),
                 units=dict(length="fm", speed="c", time="fm/c", solver="the solver runs in these units directly; box side = box_fm"),
                 numerics=dict(hist_edges="128 log bins over [1e-5, 10] x w_ref, w_ref = Gamma_n/(pi sigma_n^2) of the amplitude, so that all kinds share bins",
                               hist_w999="percentiles from 4096 log bins", hist_qr="asinh(Q/<S:S>), asinh(R/<S:S>^1.5) in 64 x 64 bins on [-8, 8]",
                               core_cadence_tau0=self.tier["core"], core_values="traced at every diag row",
                               sh_w2="shells beyond box/2 see periodic images", tracer_step="Heun with tricubic Lagrange sampling",
                               perturbation="|k_i| <= 12 on every grid"))
        return p

    def planes(self):
        """REPORT-SHAPE 3.1, fixed from the initial knot: centre offset (from the centroid), normal, in-plane axes, side (fm)"""
        if hasattr(self, "_pl"):
            return self._pl
        X = self.X0s[0]
        c, ax = X.mean(0), np.asarray(self.ic["axis"], float)
        n = len(X)
        rho = (X - c) - ((X - c) @ ax)[:, None] * ax
        r = np.linalg.norm(rho, axis=1)
        e1, _ = cores.topo._frame(ax)
        three = r.max() - r.min() > 1e-3 and self.d["ic"] not in ("pi8",) and not self.d["ic"].startswith(("ring", "t25"))
        ia = [0, n // 3, 2 * n // 3] if three else [0, n // 4, n // 2]
        it = [n // 6, n // 2, 5 * n // 6]
        T = NU.d1(X); T /= np.linalg.norm(T, axis=1)[:, None]
        P = dict(slice_eq=dict(offset=[0, 0, 0], e1=e1.tolist(), e2=np.cross(ax, e1).tolist(), side=self.box))
        for k, i in enumerate(ia):
            q = rho[i] if r[i] > 1e-6 else e1
            a = q / np.linalg.norm(q) if three else np.cos(k * np.pi / 3) * e1 + np.sin(k * np.pi / 3) * np.cross(ax, e1)
            P[f"slice_ax{k}"] = dict(offset=[0, 0, 0], e1=np.asarray(a).tolist(), e2=ax.tolist(), side=self.box)
        for k, i in enumerate(it):
            a, b = cores.topo._frame(T[i])
            P[f"slice_th{k}"] = dict(offset=(X[i] - c).tolist(), e1=a.tolist(), e2=b.tolist(), side=1.2)
        self._pl = P
        return P

    # ---- sampling
    def due(self, name):
        c = self.tier.get(name) or self.tier["hist"]
        t = float(self.st["t"]) / TAU0
        if t + 1e-6 >= self.st["next"].get(name, 0.0):
            self.st["next"][name] = (math.floor(t / c + 1e-6) + 1) * c
            return True
        return False

    def sample(self):
        f, g, w, st = self.flow, self.g, self.w, self.st
        t, step = float(f.t.max()), f.steps
        st["t"], st["step"] = t, step
        tt = t / TAU0
        full = self.due("hist")
        v, H = self.meter.sample(f, nu_eff=self.model.nu_eff(f), full=full)
        st["centroid"] = self.meter.c.tolist()
        v.update(self.model.scalars(f, self.meter))
        core = self.due("core")
        row = dict(t=t, step=step, v=v, core=None)
        self.rows.append(row)
        if core:
            row["core"] = self.core_start(t, step)
        trk, probe = self.due("trk"), "probes" in self.tier and self.due("probes")
        if trk:
            self.put_lo("u_trk", 80, t, step)
        self.check(t, v)
        if full:
            e = self.meter.edges
            w.hist("hist_w", H["hist_w"], e, t=t, step=step, units="c/fm"); w.hist("hist_s", H["hist_s"], e, t=t, step=step, units="c/fm")
            w.hist("hist_qr", H["hist_qr"], np.linspace(-M.QR_MAX, M.QR_MAX, M.QR_N + 1), t=t, step=step, units="1",
                   attrs=dict(axes=["asinh(Q/<S:S>)", "asinh(R/<S:S>^1.5)"], Q="(|W|^2-|S|^2)/2", R="-det grad u"))
            w.scalars({f"k{i:03d}": x for i, x in enumerate(H["spec_E"]) if i}, t=t, step=step, name="spec_E", attrs=dict(dk=g.k0))
            w.field("sh_w2", H["sh_w2"], t=t, step=step, units="c^4/fm^4", comp_shape=[],
                    grid=ams.grid([M.SHELLS, M.LMAX + 1], spacing=[M.R_SH / M.SHELLS, 1], origin=[M.R_SH / M.SHELLS / 2, 0], axes=("r_shell", "l"), units="fm"))
        if self.due("u_lo"):
            self.put_lo("u_lo", 64, t, step)
        if "u_mid" in self.tier and self.due("u_mid"):
            self.put_lo("u_mid", 96, t, step)
        near = st["dmin_ok"] is False
        if "w_core" in self.tier and (self.due("w_core") or (near and trk)):
            self.put_crop(t, step)
        if "slices" in self.tier and self.due("slices"):
            self.put_slices(t, step)
        if "tracers" in self.tier and self.due("tracers"):
            self.put_tracers(t, step)
        if "vid" in self.tier and self.due("vid"):
            self.put_vid(t, step)
        if "stream" in self.tier and self.due("stream"):
            self.put_stream(t, step)
        self.drain(wait=probe or len(self.jobs) >= (2 * self.workers if g.N <= 256 else 3))
        if probe and self.last_line is not None:
            self.put_probes(t, step)

    def core_start(self, t, step):
        """hand the core-scale filtered vorticity (and u) to a worker: filtering cancels the anti-parallel threads of a
        reconnection, so that the lines that remain are the tubes"""
        g, uh = self.g, self.flow.uh[:, :3]
        wf = g.curl(uh) * torch.exp(-g.k2 * (cores.FILTER * self.sig) ** 2 / 4)
        m, f = cores.shared(None, g.N)
        for i, q in enumerate((uh, g.curl(uh), wf)):
            f[3 * i:3 * i + 3] = g.phys(q)[0].cpu().numpy()
        del f
        sig_t = math.sqrt(self.sig ** 2 + 4 * self.model.nu_core * t)
        j = self.pool.submit(cores.core_job_shared, m.name, g.N, g.L, self.sig, self.Gam, self.meter.wc, sig_t)
        j.add_done_callback(lambda _, m=m: (m.close(), m.unlink()))
        self.jobs.append((t, step, j))
        return j

    def drain(self, wait):
        """take finished core jobs in order, write them, test events; flush diag rows up to the first unfinished job"""
        while self.jobs and (wait or self.jobs[0][2].done()):
            t, step, j = self.jobs.pop(0)
            self.core_done(t, step, j.result())
        while self.rows and (self.rows[0]["core"] is None or self.rows[0].get("cv") is not None):
            r = self.rows.pop(0)
            vals = dict(r["v"], **{k: float("nan") for k in ("Gc", "dmin", "Wr", "ncomp", "adet", "sigma_core", "axial_flux", "core_length", "n_closed", "link")})
            vals.update(r.get("cv") or {})
            self.w.scalars(vals, t=r["t"], step=r["step"])

    def core_done(self, t, step, C):
        for r in self.rows:
            if r["t"] == t and r["core"] is not None:
                r["cv"] = C["values"]
        st, V, L = self.st, C["values"], C["lines"]
        if L:
            off = np.r_[0, np.cumsum([len(l["X"]) for l in L])]
            A = np.concatenate([l["attrs"] for l in L])
            lobe = np.concatenate([self.lobe(l["X"]) for l in L])
            self.w.polylines("core", np.concatenate([l["X"] for l in L]), off, t=t, step=step, units="fm", attrs_v=np.c_[A, lobe],
                             attr_names=["arclength", "w", "sigma", "tx", "ty", "tz", "curvature", "torsion", "alpha_s2", "axial_speed", "lobe"],
                             line_ids=np.arange(len(L)), closed=[l["closed"] for l in L],
                             attrs=dict(lines=[dict(det=l["det"], writhe=l["writhe"], length=l["length"], winding=l["winding"], w_mean=l["w_mean"], w_min=l["w_min"]) for l in L],
                                        links=C["links"], traced_on=f"vorticity filtered by exp(-k^2 ({cores.FILTER} sigma)^2/4)"))
            c = [l for l in L if l["closed"]]
            self.last_line = max(c, key=lambda l: l["length"])["X"] if c else None
        # events (PREREG section 4)
        key = (V["ncomp"], V["n_closed"], V["adet"])
        if st["knot0"] is None:
            st["knot0"] = key
            self.start_check(C)
        tt, say = t / TAU0, lambda n, **k: (self.w.event(n, dict(k, t_tau0=tt, **{a: V[a] for a in ("dmin", "Wr", "ncomp", "adet", "Gc")}), t=t, step=step),
                                            st["events"].append([n, tt]))
        st["hist"].append([tt, *key])
        st["gaps"].append(V["dmin"] if math.isfinite(V["dmin"]) else None)
        st["dmin_ok"] = bool(V["dmin"] > 3 * self.sig and list(key) == list(st["knot0"]))
        if V["dmin"] < 2 * self.sig and st["gap_below"] is None:
            st["gap_below"] = tt
        if math.isfinite(V["dmin"]) and V["dmin"] >= 2 * self.sig and list(key) == list(st["knot0"]):
            if st["gap_below"] is not None and st["t_near"] is None and st["t_rec"] is None:
                st["t_near"] = st["gap_below"]; say("near_miss", since=st["gap_below"])
            st["gap_below"] = None
        bad = [h for h in st["hist"][-3:]]
        if st["t_untie"] is None and len(bad) == 3 and all(h[1:] != list(st["knot0"]) for h in bad):
            st["t_untie"] = bad[0][0]; say("untie", t_untie=bad[0][0], states=bad)
            # t_rec: the first time that has d_min < 2 sigma AND the change within the next 2 tau0 (his neutron starts at
            # exactly 2 sigma, so the gap condition alone holds from t = 0)
            g_ = [h[0] for h, m in zip(st["hist"], st["gaps"]) if m is not None and m < 2 * self.sig and bad[0][0] - 2.0 - 1e-6 <= h[0] <= bad[0][0]]
            if g_ and st["t_rec"] is None:
                st["t_rec"] = g_[0]; say("rec", t_rec=g_[0])
        st["last_vals"].update({k: V[k] for k in ("Wr", "dmin", "ncomp", "adet", "Gc")})

    def lobe(self, X):
        """which third of the turn a vertex sits in (0, 1, 2 from the first lobe apex), about the knot's initial axis"""
        pl = self.planes()
        e = [np.asarray(pl[f"slice_ax{k}"]["e1"]) for k in range(3)]
        return np.argmax(np.stack([(X - X.mean(0)) @ q for q in e], 1), 1).astype(np.float32)

    # ---- checks (PREREG section 8)
    def abort(self, reason, **k):
        self.w.event("abort", dict(k, reason=reason), t=self.st["t"], step=self.st["step"])
        self.receipt = self.receipts / f"{self.a.id}.json"
        self.reason = reason
        jdump(self.receipt, dict(run=self.a.id, reason=reason, **k, t_tau0=self.st["t"] / TAU0, provenance=prov.stamp(self.dev)))
        raise SystemExit(3)

    def start_check(self, C):
        """the instruments at t = 0 against the curve that was laid down"""
        V, res = C["values"], {}
        if self.d["reading"] == "R3" or self.d["ic"] in NU.NUCLIDES:
            return
        X = self.X0s[0]
        Y, L = cores.topo.resample(X, 480)
        res = dict(Wr_curve=cores.topo.writhe(Y), Wr=V["Wr"], det_curve=cores.topo.determinant(Y), det=V["adet"], length_curve=L, length=V["core_length"],
                   Gc_over_Gamma=V["Gc"] / self.Gam, H0_over_G2=self.rows[0]["v"]["H"] / self.Gam ** 2 if self.rows else None)
        if C["lines"]:
            P = np.concatenate([l["X"] for l in C["lines"]])
            d = P[:, None] - Y[None]; d -= self.box * np.round(d / self.box)
            res["max_offset_over_sigma"] = float(np.linalg.norm(d, axis=-1).min(1).max() / self.sig)
        self.w.event("start_check", res, t=0.0, step=0)
        self.st["start_check"] = res
        if self.d["ic"] in ("n", "p", "p_med", "n_bar", "p_bar") and (V["ncomp"], V["adet"]) != (1, 3):
            self.abort("the instruments do not recognise the initial trefoil", **res)

    def check(self, t, v):
        st = self.st
        if STRICT:
            for quantity in ("E", "eps", "wmax", "div_rms", "E_elastic"):
                if quantity in v and not math.isfinite(v[quantity]):
                    raise Unresolved("nonfinite global diagnostic", quantity=quantity, value=str(v[quantity]))
        if not math.isfinite(v["E"]):
            raise FloatingPointError
        if v["div_rms"] > 1e-5:
            self.abort("divergence", div_rms=v["div_rms"], tol=1e-5)
        V = self.g.L ** 3
        st["Eint"] = float(self.flow.dissipated(self.model.rate(self.flow, v["eps"], V))) * V                # integrated by the solver, step by step
        E = v["E"] + v.get("E_elastic", 0.0)                                      # M3 stores energy in the stress, tr(tau)/2
        if st["E0"] is None:
            st["E0"] = E
        else:
            lost = st["E0"] - E
            v["energy_budget_err"] = (lost - st["Eint"]) / (max(st["Eint"], 1e-30) if not STRICT else st["Eint"]) if (st["Eint"] != 0 or not STRICT) else float("nan")
            if STRICT and t > TAU0 and not math.isfinite(v["energy_budget_err"]):
                raise Unresolved("undefined energy balance", quantity="Eint", value=st["Eint"])
            if t > TAU0 and abs(v["energy_budget_err"]) > 0.01:
                self.abort("energy balance dE/dt = -eps not closed to 1 %", err=v["energy_budget_err"], E0=st["E0"], E=E, dissipated=st["Eint"])
        if st["t_core"] is None and v["wmax"] < 0.1 * st["w0"]:
            st["t_core"] = t / TAU0
            st["events"].append(["core_loss", t / TAU0])
            self.w.event("core_loss", dict(t_tau0=t / TAU0, wmax=v["wmax"], w0=st["w0"]), t=t, step=self.flow.steps)
        st["last_vals"].update(E=v["E"], Z=v["Z"], H=v["H"], wmax=v["wmax"], kmax_eta=self.g.K * self.g.k0 * (self.model.nu ** 3 / (max(v["eps"] / self.g.L ** 3, 1e-30) if not STRICT else v["eps"] / self.g.L ** 3)) ** 0.25 if (v["eps"] > 0 or not STRICT) else float("nan"),
                               budget=v.get("energy_budget_err"), c3=v["c3_err"])

    # ---- snapshots
    def put_lo(self, name, n, t, step):
        g = self.g
        f = M.lowpass(g, self.flow.uh[:, :3], n)[0].cpu().numpy()
        self.w.field(name, f, t=t, step=step, grid=ams.grid([n] * 3, spacing=g.L / n, periodic=True, units="fm"), units="c", enc="f16", compress=True)

    def put_crop(self, t, step):
        """full-resolution vorticity in the box that holds the cores: enough to redo the tracking from disk"""
        g = self.g
        w = g.phys(g.curl(self.flow.uh[:, :3]))[0]
        w2 = (w ** 2).sum(0)
        b = M.crop_box(g, w2, self.meter.c, (0.1 * self.st["w0"]) ** 2)
        q = M.crop(w, b).cpu().numpy()
        self.w.field("w_core", q, t=t, step=step, units="c/fm", enc="f16",
                     grid=ams.grid(list(q.shape[1:]), spacing=g.dx, origin=[s * g.dx for s, _ in b], units="fm"),
                     attrs=dict(start=[s for s, _ in b], N=g.N, note="|w| > 0.1 w_max(0) lies inside; indices mod N"))

    def components(self):
        """the 10 slice components, one scalar field [1, 1, N, N, N] at a time (all at once do not fit 8 GB at 384^3):
        u, w, |S|, alpha_s^2 (the level's reading), p, u.w. p = -lap^-1 div(u x w) - u^2/2, without the parts that a
        variable viscosity or an elastic stress add"""
        g, uh = self.g, self.flow.uh[:, :3]
        u, w = g.phys(uh), g.phys(g.curl(uh))
        for q in (u, w):
            for i in range(3):
                yield q[:, i:i + 1]
        yield (2 * S.strain2(g, uh)).sqrt()[:, None]
        yield M.compliance((u ** 2).sum(1), (w ** 2).sum(1), self.meter.wc)[0 if self.level == "M2a" else 1][:, None]
        P = 0
        for i, k in enumerate((g.kx, g.ky, g.kz)):
            j, l = (i + 1) % 3, (i + 2) % 3
            P = P - 1j * k * g.compact(u[:, j] * w[:, l] - u[:, l] * w[:, j])
        yield (g.phys(P * g.k2i) - 0.5 * (u ** 2).sum(1))[:, None]
        yield (u * w).sum(1, keepdim=True)

    def sampled(self, fields, X):
        """values [P, n_fields] of a stream of scalar fields at X [P, 3]"""
        X = torch.as_tensor(np.asarray(X)[None], dtype=self.g.dt, device=self.g.dev)
        return np.concatenate([S.sample(self.g, f, X)[0].cpu().numpy() for f in fields], 1)

    def put_slices(self, t, step):
        g, pl, X = self.g, self.planes(), []
        for P in pl.values():
            n = int(round(P["side"] / g.dx)) // 2 * 2
            q = (np.arange(n) - n // 2) * g.dx
            X.append((self.meter.c + np.asarray(P["offset"]) + q[:, None, None] * np.asarray(P["e1"]) + q[None, :, None] * np.asarray(P["e2"])).reshape(-1, 3))
        V = np.split(self.sampled(self.components(), np.concatenate(X)), np.cumsum([len(x) for x in X])[:-1])
        for (name, P), v in zip(pl.items(), V):
            n = int(round(len(v) ** 0.5))
            v = v.T.reshape(10, n, n)
            self.w.slice(name, v, t=t, step=step, axis="normal", index=0, position=0.0, units="c, c/fm", enc="f16", compress=True,
                         components=["ux", "uy", "uz", "wx", "wy", "wz", "S", "alpha_s2", "p", "h"],
                         grid=ams.grid([n, n], spacing=g.dx, origin=-(n // 2) * g.dx, axes=("e1", "e2"), units="fm"),
                         attrs=dict(centre=self.meter.c.tolist(), plane=P))

    def put_tracers(self, t, step):
        g, f = self.g, self.flow
        u, w = f.fields(f.uh[:, :3])
        a = M.compliance((u ** 2).sum(1), (w ** 2).sum(1), self.meter.wc)[1]
        q = S.sample(g, torch.cat([u, (w ** 2).sum(1, keepdim=True).sqrt(), a[:, None]], 1), f.X)[0].cpu().numpy()
        n = q.shape[0]
        self.w.particles("tracers", np.arange(n), f.X[0].cpu().numpy(), t=t, step=step, units="fm", attrs=np.c_[q, np.arange(n) // 1024],
                         attr_names=["ux", "uy", "uz", "w", "alpha_s2", "group"])

    def put_vid(self, t, step):
        g, n = self.g, 128
        h = S.Grid(n, g.L, g.dev, g.dt)
        u = M.lowpass(g, self.flow.uh[:, :3], n)
        uh = h.compact(u)
        w2 = (h.phys(h.curl(uh)) ** 2).sum(1)
        s = (2 * S.strain2(h, uh)).sqrt()
        a = M.compliance((u ** 2).sum(1), w2, self.meter.wc)[0 if self.level == "M2a" else 1]
        v = torch.cat([u, w2.sqrt()[:, None], s[:, None], a[:, None]], 1)[0].cpu().numpy()
        self.w.field("vid", v, t=t, step=step, grid=ams.grid([n] * 3, spacing=g.L / n, periodic=True, units="fm"), units="c, c/fm", enc="f16", compress=True,
                     components=["ux", "uy", "uz", "w", "S", "alpha_s2"])

    def put_probes(self, t, step):
        """72 stations on the core line just traced x (centre + 8 points at sigma_core(0))"""
        g, uh = self.g, self.flow.uh[:, :3]
        X, _ = cores.topo.resample(self.last_line, 72)
        T = NU.d1(X); T /= np.linalg.norm(T, axis=1)[:, None]
        P, A = [], np.arange(8) * np.pi / 4
        for x, d in zip(X, T):
            a, b = cores.topo._frame(d)
            P.append(np.concatenate([x[None], x + self.sig * (np.cos(A)[:, None] * a + np.sin(A)[:, None] * b)]))
        P = np.concatenate(P)
        k = (g.kx, g.ky, g.kz)
        G = (g.phys(1j * k[j] * uh[:, i])[:, None] for i in range(3) for j in range(3))
        q = np.concatenate([self.sampled(self.components(), P), self.sampled(G, P)], 1)
        st = np.repeat(np.arange(72), 9)
        lobe = np.repeat(self.lobe(X), 9)
        self.w.particles("amt_probe", np.arange(len(P)), P, t=t, step=step, units="fm", attrs=np.c_[st, lobe, q[:, 7], q[:, :3], q[:, 3:6], q[:, 10:19], q[:, 8]],
                         attr_names=["station", "lobe", "alpha_s2", "vperp_x", "vperp_y", "vperp_z", "Omega_x", "Omega_y", "Omega_z",
                                     *[f"du{a}_d{b}" for a in "xyz" for b in "xyz"], "p"])

    def put_stream(self, t, step):
        """512 seeds, 256 points each, RK4 in the frozen field with steps of 0.5 sigma"""
        g = self.g
        u = g.phys(self.flow.uh[:, :3])
        rng = np.random.default_rng([2026, 1210, self.d["seed"], 9])
        X0, ax = self.X0s[0], np.asarray(self.ic["axis"])
        e1, e2 = cores.topo._frame(ax)
        c = self.meter.c
        rho = np.linalg.norm((X0 - X0.mean(0)) - ((X0 - X0.mean(0)) @ ax)[:, None] * ax, axis=1)
        r, a = rho.min() * np.sqrt(rng.uniform(0, 1, 256)), rng.uniform(0, 2 * np.pi, 256)
        disc = c + (r * np.cos(a))[:, None] * e1 + (r * np.sin(a))[:, None] * e2
        l0 = np.asarray(self.planes()["slice_ax0"]["e1"])
        b = np.arange(256) * 2 * np.pi / 256
        ring = c + rho.max() * l0 + 2 * self.sig * (np.cos(b)[:, None] * l0 + np.sin(b)[:, None] * ax)
        P = torch.as_tensor(np.concatenate([disc, ring])[None], dtype=g.dt, device=g.dev)
        h = 0.5 * self.sig
        f = lambda q: (lambda v: v / (v.norm(dim=-1, keepdim=True).clamp_min(1e-9) if not STRICT else v.norm(dim=-1, keepdim=True)))(S.sample(g, u, q))   # strict: a stagnation point has no direction: NaN, the line ends there
        out = [P]
        for _ in range(255):
            k1 = f(P); k2 = f(P + h / 2 * k1); k3 = f(P + h / 2 * k2); k4 = f(P + h * k3)
            P = P + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            out.append(P)
        Y = torch.stack(out, 2)[0].cpu().numpy().reshape(-1, 3)
        self.w.particles("stream_seeds", np.arange(512), Y[::256], t=t, step=step, units="fm")
        self.w.polylines("stream", Y, np.arange(513) * 256, t=t, step=step, units="fm")

    # ---- checkpoints and status
    def checkpoint(self, keep=None):
        self.drain(wait=True)
        f, st = self.flow, self.st
        tmp = self.ck.with_name(self.ck.name + ".new")
        shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
        z = dict(uh=f.uh.cpu().numpy())
        if f.X is not None:
            z["X"] = f.X.cpu().numpy()
        np.savez(tmp / "field.npz", **z)
        st.update(t=float(f.t.max()), step=f.steps, seq=self.w.seq, wall=time.time() - self.w.t0, identity=self.identity())
        (tmp / "state.json").write_text(json.dumps(ams._jsonable(st)))
        old = self.ck.with_name(self.ck.name + ".old")
        if self.ck.exists():
            for p in self.ck.glob("field-t*.npz"):
                p.rename(tmp / p.name)
            shutil.rmtree(old, ignore_errors=True); self.ck.rename(old)
        if keep is not None:
            shutil.copy(tmp / "field.npz", tmp / f"field-t{keep:06.2f}.npz")
        tmp.rename(self.ck)
        shutil.rmtree(old, ignore_errors=True)

    def status(self, state, **k):
        st = self.st
        tt = st.get("t", 0.0) / TAU0
        el = time.time() - self.t0
        done = tt - self.tt0
        jdump(self.statusf, dict(run=self.a.id, state=state, solver_identity=IDENTITY, horizon_tau0=self.a.t_end, step=st.get("step", 0), heartbeat=time.time(),
              receipt=str(self.receipt) if self.receipt else None, **{"message": None, "exit": None, **{q: k.pop(q) for q in ("message", "exit") if q in k}}, pid=os.getpid(), host=os.uname().nodename, updated=time.strftime("%FT%T%z"),
              t_tau0=tt, t_end_tau0=self.a.t_end, steps=st.get("step", 0), wall_s=el, s_per_tau0=el / done if done > 0.2 else None,
              eta_s=(self.a.t_end - tt) * el / done if done > 0.2 else None, events=st["events"], t_rec=st["t_rec"], t_untie=st["t_untie"], t_core=st["t_core"],
              t_life=self.t_life(), start_check=st.get("start_check"), last=st["last_vals"], stream=str(self.streams / self.a.id), **k))

    def t_life(self):
        x = [q for q in (self.st["t_untie"], self.st["t_core"]) if q is not None]
        return min(x) if x else None

    def go(self):
        self.t0, self.tt0 = time.time(), 0.0
        self.open()
        st, f = self.st, self.flow
        self.tt0 = st.get("t", 0.0) / TAU0
        signal.signal(signal.SIGTERM, lambda *_: setattr(self, "stopping", True))
        signal.signal(signal.SIGINT, lambda *_: setattr(self, "stopping", True))
        if "t" not in st:
            self.sample()
            self.checkpoint()
        beat = ck = time.time()
        ckn = None
        h = CAD["diag"] * TAU0
        end = float(f.t.new_tensor(self.t_end))
        if STRICT and (not math.isfinite(end) or end <= 0):
            raise Unresolved("invalid horizon", quantity="t_end", value=self.t_end)
        while True:
            k = int(round(st["t"] / h)) + 1
            if STRICT:
                if st["t"] == end:
                    break
                target = min(float(f.t.new_tensor(k * h)), end)
                if target <= st["t"]:
                    raise Unresolved("sampling clock cannot advance", quantity="target", value=target)
            else:
                if k * h > self.t_end * (1 + 1e-9):
                    break
                target = k * h
            while float(f.t.max()) < (target if STRICT else target * (1 - 1e-7)):
                f.step(cfl=self.cfl * st["dt_scale"], t_end=target, dt_max=self.model.dt_max(f, self.cfl * st["dt_scale"]))
            if not bool(torch.isfinite(f.w_max).all()) or float(f.w_max) > 1e4 * st["w0"]:
                if STRICT:
                    raise Unresolved("peak vorticity guard", quantity="w_max", value=float(f.w_max))
                raise FloatingPointError
            self.sample()
            now = time.time()
            if now - beat > 60 or k == 1:
                self.status("running"); beat = now
            c = self.tier.get("ckpt")
            tt = st["t"] / TAU0
            if c and tt + 1e-6 >= (ckn if ckn is not None else (math.floor(self.tt0 / c + 1e-6) + 1) * c):
                ckn = (math.floor(tt / c + 1e-6) + 1) * c
                self.checkpoint(keep=tt); ck = now
            elif now - ck > 240:
                self.checkpoint(); ck = now
            if self.stopping:
                self.checkpoint(); self.status("interrupted", message="SIGTERM: checkpointed", exit=75)
                raise SystemExit(75)
            L = self.t_life()
            if L is not None and tt > L + 5 and not self.a.keep_going:
                break
        self.drain(wait=True)                                                     # the horizon's own sample is already in
        g = self.g
        self.w.field("u_final", g.phys(f.uh[:, :3])[0].cpu().numpy(), t=st["t"], step=f.steps, grid=ams.grid([g.N] * 3, spacing=g.dx, periodic=True, units="fm"), units="c", enc="f32")
        st["wall"] = time.time() - self.w.t0
        self.w.close("ok", t_end_tau0=st["t"] / TAU0, t_life=self.t_life(), t_rec=st["t_rec"], t_untie=st["t_untie"], t_core=st["t_core"],
                     censored=self.t_life() is None, events=st["events"], wall_s=st["wall"], steps=f.steps)
        self.status("done", exit=0, censored=self.t_life() is None)
        shutil.rmtree(self.ck, ignore_errors=True) if self.a.tier == "sweep" else None


_LOCK = []


def gpu_lock(dev):
    """one process on the GPU at a time, whoever starts it (bench/gpulock.py holds the same file)"""
    if dev.type == "cpu" or os.environ.get("AMTFLOW_GPULOCK") == "held":
        return
    import fcntl
    p = Path("~/ilk-lanes/amtflow-env/gpu.lock").expanduser()
    p.parent.mkdir(parents=True, exist_ok=True)
    _LOCK.append(open(p, "w"))
    fcntl.flock(_LOCK[0], fcntl.LOCK_EX)


# M3 is withheld from the loop (2026-12-10): its energy ledger closes to 1e-4, but at A1 the Maxwell stress loses positive
# definiteness near 1 tau0 (V_not_spd), which the exact equations forbid, and N 96 then blows up. By hand it still runs
CAPS = [f"level:{x}" for x in ("M0r500", "M0r2000", "M1", "M1b", "M2a", "M2b")] + ["reading:R2", "reading:R3", "amp:A2"]


def check_id(i):
    d, v = parse(i)
    terms.parse_level(d["level"])
    if d["ic"] not in NU.NUCLIDES:
        NU.build(d["ic"] + (f":{v['swap']}" if v["swap"] else ""), d["reading"], d["amp"], d["seed"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("id", nargs="?"); ap.add_argument("--tier", default="sweep", choices=list(TIER)); ap.add_argument("--t-end", type=float, default=20.0)
    ap.add_argument("--data", default="~/amtflow-data"); ap.add_argument("--cfl", type=float, default=0.5); ap.add_argument("--stage", default="S1")
    ap.add_argument("--pair-with"); ap.add_argument("--fresh", action="store_true"); ap.add_argument("--keep-going", action="store_true")
    ap.add_argument("--check-ids", nargs="+")
    for o in ("--spec", "--root", "--ckpt", "--status", "--receipts"):
        ap.add_argument(o)
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()
    if a.id == "caps":
        print(json.dumps(CAPS)); return
    if a.check_ids:
        bad = 0
        for i in a.check_ids:
            try:
                check_id(i); print("ok ", i)
            except Exception as e:  # noqa: BLE001
                bad = 2; print("BAD", i, "--", e)
        sys.exit(bad)
    loop = a.id == "run"
    if loop:
        os.environ["AMTFLOW_GPULOCK"] = "held"
        sp = json.loads(Path(a.spec).read_text())
        refuse = lambda code, state, msg: (jdump(a.status, dict(run=sp.get("run"), state=state, message=msg, exit=code, t_tau0=0.0, heartbeat=time.time(), receipt=None)), sys.exit(code))
        try:
            check_id(sp["run"])
            a.id, a.t_end, a.tier, a.cfl = sp["run"], float(sp["horizon_tau0"]), sp.get("tier", "sweep"), float(sp["cfl"])
            a.stage, a.pair_with, a.control, a.fresh = sp.get("stage"), sp.get("pair_with"), sp.get("control"), not a.resume
            d, v = parse(a.id)
            v["cfl"] = None
            if abs((v["box"] or (6.0 if d["level"] == "M2a" else 4.0)) - float(sp.get("box_fm", 4.0))) > 1e-9 or d["N"] != sp["N"]:
                raise ValueError("the spec's box or N disagrees with the run id")
        except (KeyError, ValueError) as e:
            refuse(2, "refused", repr(e))
        need = 43 * d["N"] ** 3 * (3 if d["level"].startswith("M2") else 5 if d["level"] == "M3" else 1) * 2e-9 + 0.4
        have = torch.cuda.get_device_properties(0).total_memory / 1e9 - 0.6 if torch.cuda.is_available() else 18.0
        if need > have and not v["f64"]:
            refuse(5, "unsupported", f"needs about {need:.1f} GB of GPU memory, {have:.1f} here")
    if not a.id:
        ap.error("a run id is needed")
    S_ = Path(a.status) if a.status else Path(a.data).expanduser() / "status" / f"{a.id}.json"
    if not loop and not a.fresh and S_.exists():
        s = json.loads(S_.read_text())
        if s.get("solver_identity", "legacy-floors") != IDENTITY:
            ap.error("existing run has another solver identity; choose a separate data directory")
        if s["state"] == "unresolved":
            sys.exit(6)
        if s["state"] in ("done", "aborted", "blowup") and s.get("t_end_tau0", 0) >= a.t_end:
            print(a.id, "already", s["state"]); sys.exit(dict(done=0, aborted=3, blowup=4)[s["state"]])
    try:
        r = Run(a, loop)
    except ValueError as e:
        print(e, file=sys.stderr); sys.exit(2)
    code = 0
    try:
        r.lock()
        gpu_lock(r.dev)
        try:
            r.go()
        except FloatingPointError:
            if loop:
                raise
            print(f"blow-up near t = {float(r.flow.t.max()) / TAU0:.2f} tau0: once more from the checkpoint at half the step", flush=True)
            s = json.loads((r.ck / "state.json").read_text())
            if s["dt_scale"] < 1:
                raise
            s["dt_scale"] = 0.5
            (r.ck / "state.json").write_text(json.dumps(s))
            r.w._log.close()
            r.jobs, r.rows = [], []
            a.fresh = False
            r.go()
    except SystemExit as e:
        code = e.code
        if code == 3:
            r.w.close("aborted"); r.status("aborted", message=r.reason, exit=3)
    except Unresolved as e:
        # no-fudge rule: the model is singular or undefined here. Stop, keep the diagnostic state, never a physical result
        code = 6
        # A stage can fail between two samples; report the actual accepted clock.
        r.st.update(t=float(r.flow.t.max()), step=r.flow.steps)
        t_ = r.st["t"] / TAU0
        # AGENTS.md: record the offending quantity, location, time, step, resolution and recipe, and preserve the last valid state
        e.state.update(t_tau0=t_, step=r.st.get("step"), resolution_N=r.g.N, box_fm=r.box, dx_fm=r.g.dx, cell_position_fm=(
            [round(float(i) * r.g.dx, 6) for i in e.state["cell_index"][-3:]] if e.state.get("cell_index") else None),
            recipe=dict(run=a.id, level=r.level, reading=r.d["reading"], amplitude=r.d["amp"], ic=r.d["ic"],
                        seed=r.d["seed"], cfl=r.cfl, precision=str(r.g.dt), solver_identity=IDENTITY, commit=os.environ.get("AMTFLOW_COMMIT"),
                        model_terms=getattr(r.model, "prov", None)),
            state_kind="accepted" if r.flow.steps else "initial input, not established valid",
            last_valid_state=str(r.ck / "last_valid_unresolved.npz"))
        try:                                                        # the state before the step that could not be taken
            r.ck.mkdir(parents=True, exist_ok=True)
            tracers = {} if r.flow.X is None else dict(X=r.flow.X.cpu().numpy())
            np.savez(r.ck / "last_valid_unresolved.npz", uh=r.flow.uh.cpu().numpy(), t=r.st["t"], step=r.flow.steps, **tracers)
        except Exception as ex_:  # noqa: BLE001
            e.state["last_valid_state"] = f"not written: {ex_!r}"
        r.w.event("unresolved", dict(reason=e.what, **e.state), t=r.st.get("t", 0), step=r.st.get("step"))
        r.w.close("unresolved: " + e.what[:80])
        r.receipt = r.receipts / f"{a.id}.unresolved.json"
        jdump(r.receipt, dict(run=a.id, state="unresolved", reason=e.what, t_tau0=t_, diagnostic=e.state, last=r.st.get("last_vals"),
                              solver_identity=IDENTITY, provenance=prov.stamp(r.dev)))
        r.status("unresolved", message=e.what, exit=6)
    except FloatingPointError:
        code = 4
        msg = f"blow-up (NaN, or the peak vorticity beyond 1e4 of its start) near t = {float(r.st.get('t', 0)) / TAU0:.2f} tau0"
        r.w.event("abort", dict(reason=msg)); r.w.close("blow-up")
        r.receipt = r.receipts / f"{a.id}.json"
        jdump(r.receipt, dict(run=a.id, reason=msg, last=r.st["last_vals"], provenance=prov.stamp(r.dev)))
        r.status("blowup", message=msg, exit=4)
    except torch.OutOfMemoryError as e:
        code = 5; r.status("unsupported", message=str(e)[:200], exit=5)
    except Exception as e:
        r.status("failed", message=repr(e), exit=1); raise
    finally:
        r.pool.shutdown(wait=False, cancel_futures=True)
    sys.exit(code)


if __name__ == "__main__":
    main()
