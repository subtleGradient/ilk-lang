#!/usr/bin/env python3
"""Boundary tests of the strict paths of planar2d.py and core1d.py (Tom's rule, proto/amtflow/AGENTS.md; task-amtflow-no-fudge).
Planted check runs; decide nothing.

    python shatter/strictcheck.py hash          prints one sha256 over regularized runs (both solvers) for the replay comparison:
                                                run it on the old code and on this code; equal means historical replay is preserved
    python shatter/strictcheck.py [smoke|full]  the strict tests -> receipts/strictcheck.json (full)

Strict tests: exact equality with the regularized path where no regularization acts; an explicit stop, the last valid state kept and
untouched, at every quantity that would need one (P <= 0, a planted vacuum start, a G6 pulse asking for P <= 0, alpha_s^2 < 0 under law
T, det C <= 0, a clock that cannot advance, artificial viscosity requested); exact limits (law T at alpha_s = 0 relaxes at once; no cap
on alpha_s^2 > 1); exact sampling times; and what the 1D strict path does with an irrotational vortex, a wall forced to c, an empty
cavity collapsing (Rayleigh) and an off-balance start (Gamma x 2) with no artificial viscosity."""
import hashlib
import inspect
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core1d as C  # noqa: E402
import ensemble2d as E  # noqa: E402
import planar2d as P  # noqa: E402
from core1d import Law  # noqa: E402

out = {}


def kw(cls):
    return dict(strict=False) if "strict" in inspect.signature(cls.__init__).parameters else {}


def note(name, ok, **k):
    out[name] = dict(ok=bool(ok), **k); print("ok  " if ok else "FAIL", name, {a: b for a, b in k.items()}, flush=True)


def legacy_hash():
    h = hashlib.sha256(); K2, K1 = kw(P.Run), kw(C.Run)
    for vn, law in (("A", Law()), ("B", Law(load="shear"))):
        for fam, M, x in (("G4", 1.2, {}), ("G6", 0.0, dict(dP=-3.0)), ("G1", 0.6, {})):
            rho, u, v, L = E.make(fam, M, 1.0, 0, 32, law, strict=False, **x)
            r = P.Run(law, 32, L, rho, u, v, **K2); r.run(20.0, 5.0)
            for k in ("U", "C", "last"):
                h.update(getattr(r, k).tobytes())
            h.update(repr((r.t, r.steps, r.lost, r.floor_mass)).encode())
    rho, u, v, L = E.make("G4", 1.2, 1.0, 0, 32, Law(), strict=False)
    r = P.Run(Law(), 32, L, rho, u, v, cut="broken", **K2); r.run(10.0, 5.0); h.update(r.U.tobytes() + r.C.tobytes() + repr((r.t, r.lost)).encode())
    x = (np.arange(32) + 0.5) / 2; X, Y = np.meshgrid(x, x, indexing="ij")
    r = P.Run(Law(press="K", test="never", broken="K", mu=0.0), 32, 16.0, np.where((X - 8) ** 2 + (Y - 8) ** 2 < 1, 1e-6, 1.0), 0 * X, 0 * X, **K2)
    r.run(1.0, 0.5); h.update(r.U.tobytes() + repr((r.t, r.floor_mass)).encode())               # the floor at work
    for law, gf, start in ((Law(), 1.0, "vortex"), (Law(), 2.0, "vortex"), (Law(load="shear", broken="T"), 1.0, "vortex"),
                           (Law(test="never", broken="K"), 1.0, "still")):
        s = C.Run(law, 1.0, gamma_factor=gf, N=200, n0=20, rout=50.0, start=start, mu_zero=start == "still", **K1)
        try:
            for _ in range(150):
                s.step()
        except FloatingPointError:                                                              # the same blow-up must happen in both
            h.update(b"blow-up %d" % s.steps)
        h.update(s.r.tobytes() + s.v.tobytes() + s.l.tobytes() + s.C.tobytes() + repr((s.t, s.lost, s.lostq)).encode())
    return h.hexdigest()


def expect_stop(fn, run=None):
    """-> (info or None, whether the run's state is unchanged by the failing step)"""
    before = run.state() if run is not None else None
    try:
        fn()
    except C.Unresolved as e:
        same = True
        if run is not None:
            after = run.state()
            same = all(np.array_equal(before[k], after[k]) if isinstance(before[k], np.ndarray) else before[k] == after[k] for k in before)
        return e.info, same
    return None, None


def tests(full):
    N = 64 if full else 32
    ideal = Law(press="K", test="never", broken="K", mu=0.0)
    # 1 equality where nothing is regularized: a sound wave (no cut-off, no floor, no cap reached)
    x = (np.arange(N) + 0.5) / N; rho0 = 1 + 1e-3 * np.sin(2 * math.pi * x); u0 = 1e-3 * np.sin(2 * math.pi * x)
    a = P.Run(ideal, N, 1.0, np.tile(rho0[:, None], (1, N)), np.tile(u0[:, None], (1, N)), np.zeros((N, N)), strict=True); a.run(1.0, 0.25)
    b = P.Run(ideal, N, 1.0, np.tile(rho0[:, None], (1, N)), np.tile(u0[:, None], (1, N)), np.zeros((N, N)), strict=False); b.run(1.0, 0.25)
    note("2D: strict equals the regularized path bit for bit where nothing is regularized (sound wave)", np.array_equal(a.U, b.U) and np.array_equal(a.C, b.C)
         and a.steps == b.steps, steps=a.steps)
    note("2D: strict sampling lands exactly on its times (no 1e-12 skip)", a.t == 1.0, t=a.t)
    # 2 a rarefaction to P = 0: the regularized path opens a void with no breaking at all; strict stops there, state kept
    u = np.where(np.repeat(((np.arange(N) + 0.5) * 8.0 / N)[:, None], N, 1) < 4.0, -0.8, 0.8)
    r = P.Run(ideal, N, 8.0, np.ones((N, N)), u, np.zeros((N, N)), strict=True); stop = None
    while stop is None and r.t < 1.0:
        info, same = expect_stop(lambda: r.step(t_end=1.0), r)
        stop = info
    note("2D strict: a rarefaction reaching the cut-off stops (Unresolved), the last valid state untouched and inside the domain",
         stop is not None and "cut-off" in stop["what"] and same and float(r.U[0].min()) > r.rc, stop=stop, rho_min_kept=float(r.U[0].min()))
    # 3 a planted vacuum and a G6 pulse asking for P <= 0: refused at the start
    X, Y = np.meshgrid((np.arange(N) + 0.5) * 16 / N, (np.arange(N) + 0.5) * 16 / N, indexing="ij")
    info, _ = expect_stop(lambda: P.Run(ideal, N, 16.0, np.where((X - 8) ** 2 + (Y - 8) ** 2 < 1, 1e-6, 1.0), 0 * X, 0 * X, strict=True))
    note("2D strict: a planted void (density 1e-6) is refused at the start", info is not None and info["stage"] == "start", stop=info)
    info, _ = expect_stop(lambda: E.make("G6", 0.0, 1.0, 0, N, Law(), dP=-3.0, strict=True))
    ok6 = E.make("G6", 0.0, 1.0, 0, N, Law(), dP=-0.3, strict=True)[0].min() > 0
    note("2D strict: a G6 pulse asking for P <= 0 is refused (no clamp); dP = -0.3 is made unclamped", info is not None and ok6, stop=info)
    # 4 law T: alpha_s^2 = 0 relaxes at once (exact limit); alpha_s^2 < 0 in unbroken medium stops
    T = Law(load="shear", test="never", broken="T", alpha=0.25); vs = 0.5; n = 8                 # alpha 1/4: u^2/alpha = 1 exactly in float64
    r = P.Run(T, n, 1.0, np.ones((n, n)), np.full((n, n), vs), np.zeros((n, n)), strict=True); r.C[1] = 0.1
    mu, tr, _, brk = r.coefficients(); r.relax(tr, 0.01, mu, brk)
    note("2D strict, law T at alpha_s = 0 exactly: t_r = 0 and the strain relaxes at once (C = 1), no 1e-12 floor", (tr == 0).all() and (r.C[1] == 0).all(),
         alpha_s2=float(r.a2.max()))
    info, _ = expect_stop(lambda: P.Run(T, n, 1.0, np.ones((n, n)), np.full((n, n), 1.05 * vs), np.zeros((n, n)), strict=True))
    note("2D strict, law T: alpha_s^2 < 0 in unbroken medium stops (no clip to 0)", info is not None and "alpha_s^2" in info["what"], stop=info)
    # 5 no cap at 1: law Q in compression (alpha_s^2 = P/P_c > 1)
    Q = Law(test="never", broken="Q")
    r = P.Run(Q, n, 1.0, np.full((n, n), 1.2), np.zeros((n, n)), np.zeros((n, n)), strict=True); mu = r.coefficients()[0]
    rl = P.Run(Q, n, 1.0, np.full((n, n), 1.2), np.zeros((n, n)), np.zeros((n, n)), strict=False); mul = rl.coefficients()[0]
    note("2D strict, law Q: mu alpha_s^2 with alpha_s^2 = 1.36 > 1, not capped at 1 (the regularized path caps it)",
         np.allclose(mu, Q.alpha * Q.mu * r.a2) and np.allclose(mul, Q.alpha * Q.mu), alpha_s2=float(r.a2[0, 0]), mu_strict=float(mu[0, 0]), mu_capped=float(mul[0, 0]))
    # 6 det C <= 0, and a clock that cannot advance
    r = P.Run(ideal, n, 1.0, np.ones((n, n)), np.zeros((n, n)), np.zeros((n, n)), strict=True); r.C[0, 0, 0] = -1.0
    info, same = expect_stop(lambda: r.step(), r)
    note("2D strict: det C <= 0 stops, state untouched", info is not None and "det" in info["what"] and same, stop=info)
    r = P.Run(ideal, n, 1.0, np.ones((n, n)), np.zeros((n, n)), np.zeros((n, n)), strict=True); r.t = 1.0
    info, same = expect_stop(lambda: r.step(t_end=1.0 + 1e-17), r)
    note("2D strict: a step that cannot advance t in float64 stops (no forced minimum step, no skip)", info is not None and "clock" in info["what"] and same, stop=info)
    # 7 1D: artificial viscosity refused; strict paths
    try:
        C.Run(Law(), 1.0, N=100, n0=10, rout=20.0, strict=True); av = False
    except ValueError:
        av = True
    note("1D strict: artificial viscosity (cq, cl) is refused", av)
    Ns = 600 if full else 200
    lw = Law(press="K", test="never", broken="K", cq=0.0, cl=0.0)
    s = C.Run(lw, 1.0, N=Ns, n0=Ns // 15, rout=1000.0 if full else 50.0, mu_zero=True, strict=True); T1 = 2 * math.pi / s.uw; a = []; stop = None
    try:
        for k in range(1, 21):
            while s.t < k * T1 / 4:
                s.step(t_end=k * T1 / 4)
            a.append(s.r[0])
    except C.Unresolved as e:
        stop = e.info
    note("1D strict: the irrotational vortex at its Bernoulli wall runs 5 turns inside the domain, wall steady", stop is None and max(abs(np.array(a) - 1)) < 1e-3,
         a_range=[float(min(a)), float(max(a))] if a else None, stop=stop)

    def go(s, t_end, every):
        rows = []
        try:
            k = 1
            while s.t < t_end:
                while s.t < min(t_end, k * every):
                    s.step(t_end=min(t_end, k * every))
                rows.append((s.t, float(s.r[0]), float(s.l[0] / s.r[0]))); k += 1
            return rows, None
        except C.Unresolved as e:
            return rows, e.info
    s = C.Run(lw, 1.0, N=Ns, n0=Ns // 15, rout=1000.0 if full else 50.0, mu_zero=True, strict=True)
    rc = np.sqrt((s.r[1:] ** 2 + s.r[:-1] ** 2) / 2); D = 0.5 * rc ** -2.0; rho = 1 / (1 + D)      # wall at c, radial balance (wallbalance.py C)
    s.m = rho * 0.5 * np.diff(s.r ** 2); s.l = np.ones_like(s.l); s.Pout = float(C.pressure(float(rho[-1]), 0, 0.5))
    rows, stop = go(s, 5 * 2 * math.pi, 2 * math.pi / 4)
    note("1D strict: an irrotational wall forced to c (diagnostic): contracts towards the Bernoulli wall, or stops if it leaves the domain",
         True, a_min=min(q[1] for q in rows) if rows else None, u_wall_last=rows[-1][2] if rows else None, stop=stop)
    s = C.Run(lw, 1.0, N=Ns, n0=Ns // 15, rout=1000.0 if full else 50.0, mu_zero=True, strict=True)
    n_c = 1 / (2 * (math.exp(0.5) - 1)); rc = np.sqrt((s.r[1:] ** 2 + s.r[:-1] ** 2) / 2); D = rc ** (-2 * n_c) / (2 * n_c); rho = 1 / (1 + D)
    s.m = rho * 0.5 * np.diff(s.r ** 2); s.l = rc ** (1 - n_c); s.Pout = float(C.pressure(float(rho[-1]), 0, 0.5))
    rows, stop = go(s, 5 * 2 * math.pi, 2 * math.pi / 4)
    note("1D strict: the co-rotating sheath u = c (R/r)^0.771 in radial balance, wall at c (diagnostic): steady, or where it stops",
         True, a_range=[min(q[1] for q in rows), max(q[1] for q in rows)] if rows else None, turns=rows[-1][0] / (2 * math.pi) if rows else 0.0, stop=stop)
    s = C.Run(lw, 1.0, N=Ns, n0=Ns // 15, rout=8.0, start="still", mu_zero=True, strict=True)
    rows, stop = go(s, 3.0, 0.05)
    note("1D strict: an empty cavity collapsing (Rayleigh) stops as Unresolved at the axis singularity, not as a disappearance",
         stop is not None, t_last=rows[-1][0] if rows else None, a_last=rows[-1][1] if rows else None, stop=stop)
    s = C.Run(Law(cq=0.0, cl=0.0), 1.0, gamma_factor=2.0, N=Ns, n0=Ns // 15, rout=1000.0 if full else 50.0, strict=True)
    rows, stop = go(s, 5 * 2 * math.pi / s.uw, 2 * math.pi / s.uw / 4)
    note("1D strict: his defaults (A) with Gamma x 2 and no artificial viscosity (diagnostic: how far it runs, why it stops)", True,
         t_last=rows[-1][0] if rows else 0.0, stop=stop)


if __name__ == "__main__":
    if sys.argv[1:2] == ["hash"]:
        print(legacy_hash()); sys.exit(0)
    full = sys.argv[1:2] == ["full"]
    tests(full)
    if full:
        (HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "strictcheck.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("all pass" if all(v["ok"] for v in out.values()) else "SOME FAIL")
