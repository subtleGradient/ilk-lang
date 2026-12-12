#!/usr/bin/env python3
"""Known-answer checks of planar2d.py (runs labelled `planted`: they check the instrument and score nothing).

    python shatter/check2d.py smoke --regularized   tiny grids, seconds (allowed on gold); prints, writes nothing
    python shatter/check2d.py full --regularized    the grids the pass marks are set from (tosh or cake) -> receipts/check2d.json

Gated: these runs are planar2d's regularized path, a diagnostic (proto/amtflow/STRICT-GATES.md).

 1 isothermal Riemann problem (law S: P = P_c + c^2 (rho - 1)) against its exact solution; L1 error falls with the grid
 2 a sound wave crosses the box once: speed c, phase error falls with the grid
 3 a shear wave in his Maxwell medium against the exact telegraph solution of one mode
 4 a uniform shear stress relaxes as exp(-t/t_r) exactly
 5 the energy books of a smooth generic flow: the unbooked (numerical) loss falls with the grid
 6 a mirror-image start gives the mirror image
 7 a re-run from a stored state is bit for bit
 8 four hollow vortices, ideal medium: the void's edge sits where Bernoulli puts it, and the numerical floor (loss of circulation and
   radius drift per turn) is measured on each grid
 9 an empty cylinder collapses as the 1D code says (Rayleigh in the compressible medium), within the grid's error"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import planar2d as P  # noqa: E402
from core1d import ALPHA0, Law, Run as Run1, equilibrium, wall_speed  # noqa: E402

# GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): every run below is planar2d's regularized path (strict=False:
# density floor 1e-6, pressure cut-off, clamps). Register: proto/amtflow/STRICT-GATES.md
if "--regularized" not in sys.argv:
    raise SystemExit("gated: these known-answer checks run planar2d's regularized path (density floor 1e-6, pressure cut-off); they "
                     "verify the historical instrument, not the strict one. The strict boundary tests are shatter/strictcheck.py and "
                     "the refinement receipts shatter/flux2d.py and shatter/dt2d.py. Re-run with `smoke|full --regularized` for the "
                     "historical diagnostic (receipts/check2d.json)")

FULL = "full" in sys.argv[1:]
G = (64, 128, 256) if FULL else (16, 32)
out = {}


def note(k, ok, **v):
    out[k] = dict(ok=bool(ok), **v)
    fmt = lambda b: float(f"{b:.4g}") if isinstance(b, float) else [fmt(x) for x in b] if isinstance(b, list) else b  # noqa: E731
    print("ok  " if ok else "FAIL", k, {a: fmt(b) for a, b in v.items()}, flush=True)


def falls(e):
    return all(b < a for a, b in zip(e, e[1:]))


# 1 isothermal Riemann problem
def iso_exact(x, t, rl, rr, ul, ur):
    f = lambda rs, rk: (rs - rk) / math.sqrt(rs * rk) if rs > rk else math.log(rs / rk)  # noqa: E731
    rs = brentq(lambda rs: f(rs, rl) + f(rs, rr) + ur - ul, 1e-6, 50)
    us = ul - f(rs, rl)
    xi = x / t; rho = np.empty_like(xi)
    for n, s in enumerate(xi):
        if s < us:
            if rs > rl:
                sh = ul - math.sqrt(rs / rl)                     # left shock speed (c = 1)
                rho[n] = rl if s < sh else rs
            else:
                rho[n] = rl if s < ul - 1 else (rs if s > us - 1 else rl * math.exp(-(s - ul + 1)))
        else:
            if rs > rr:
                sh = ur + math.sqrt(rs / rr)
                rho[n] = rr if s > sh else rs
            else:
                rho[n] = rr if s > ur + 1 else (rs if s < us + 1 else rr * math.exp(s - ur - 1))
    return rho


law = Law(press="S", pc=0.5, test="never", broken="K", mu=0.0)
for name, (rl, rr, ul, ur) in (("shock and rarefaction", (1.5, 1.0, 0.0, 0.0)), ("two rarefactions", (1.0, 1.0, -0.3, 0.3)), ("two shocks", (1.0, 1.0, 0.4, -0.4))):
    err = []
    for N in G:
        L = 2.0; x = (np.arange(N) + 0.5) * L / N - L / 2
        X = x[:, None]
        # one interface in the middle of a periodic box: left state on [-L/2, 0), right on [0, L/2)
        rho = np.where(X < 0, rl, rr); u = np.where(X < 0, ul, ur)
        r = P.Run(law, N, L, np.tile(rho, (1, N)), np.tile(u, (1, N)), np.zeros((N, N)), strict=False)
        T = 0.3; r.run(T, T)
        got = r.prim()[0][:, 0]
        want = iso_exact(x, T, rl, rr, ul, ur)
        k = np.abs(x) < L / 2 - 1.6 * T                                                  # beyond the reach of the waves from the box's other interface
        err.append(float(np.abs(got - want)[k].mean()))
    note(f"isothermal Riemann, {name}", falls(err) and err[-1] < (0.02 if FULL else 0.1), L1=err)

# 2 a sound wave once across
err = []
for N in G:
    L, eps = 1.0, 1e-4; x = (np.arange(N) + 0.5) * L / N
    rho0 = 1 + eps * np.sin(2 * math.pi * x); u0 = eps * np.sin(2 * math.pi * x)
    r = P.Run(law, N, L, np.tile(rho0[:, None], (1, N)), np.tile(u0[:, None], (1, N)), np.zeros((N, N)), strict=False); r.run(1.0, 1.0)
    got = r.prim()[0][:, 0] - 1
    c = np.vdot(got, np.sin(2 * math.pi * x)) / np.vdot(np.sin(2 * math.pi * x), np.sin(2 * math.pi * x)); s_ = np.vdot(got, np.cos(2 * math.pi * x)) / np.vdot(np.cos(2 * math.pi * x), np.cos(2 * math.pi * x))
    err.append(abs(math.atan2(s_, c)) / (2 * math.pi))                                  # phase error as a fraction of a wavelength
note("sound wave, phase error after one crossing", falls(err) and err[-1] < (0.01 if FULL else 0.1), phase=err)

# 3 shear wave in his Maxwell medium (mu raised so that the wave is resolved in a short run)
err = []
for N in G:
    L, eps, mu = 4.0, 1e-4, 0.25
    lw = Law(press="K", test="never", broken="K", mu=mu / ALPHA0); x = (np.arange(N) + 0.5) * L / N; k = 2 * math.pi / L
    r = P.Run(lw, N, L, np.ones((N, N)), np.zeros((N, N)), np.tile(eps * np.sin(k * x)[:, None], (1, N)), strict=False)
    Om = math.sqrt(mu * k * k - 0.25); rows = []
    r.run(4.0, 1.0, lambda r: rows.append((r.t, np.vdot(r.prim()[2][:, 0], np.sin(k * x)) / np.vdot(np.sin(k * x), np.sin(k * x)) / eps)))
    err.append(max(abs(a - math.exp(-t / 2) * (math.cos(Om * t) + math.sin(Om * t) / (2 * Om))) for t, a in rows))
note("shear wave with Maxwell relaxation, against the telegraph solution", falls(err) and err[-1] < (0.01 if FULL else 0.1), max_error=err)

# 4 uniform stress relaxes exactly
lw = Law(press="K", test="never", broken="K"); N = G[0]
r = P.Run(lw, N, 1.0, np.ones((N, N)), np.zeros((N, N)), np.zeros((N, N)), strict=False); r.C[1] = 0.1; rows = []
r.run(3.0, 1.0, lambda r: rows.append((r.t, float(r.C[1].mean()))))
d = max(abs(c / 0.1 - math.exp(-t)) for t, c in rows)
note("uniform shear stress relaxes as exp(-t/t_r)", d < 1e-12, max_error=d)

# 5 books of a smooth generic flow
import ensemble2d as E  # noqa: E402
err = []
for N in G:
    lw = Law(press="K", test="never", broken="K"); rho, u, v, L = E.make("G1", 0.1, 1.0, 0, N, lw, strict=False)
    r = P.Run(lw, N, L, rho, u, v, strict=False); r.run(2.0, 2.0); err.append(abs(r.look()["books"]))
note("books of a smooth flow (M = 0.1): numerical loss falls with the grid", falls(err), unbooked=err)

# 6 mirror image
N = G[-1] if not FULL else 128; lw = Law(load="shear"); rho, u, v, L = E.make("G1", 0.6, 1.0, 1, N, lw, strict=False)
a = P.Run(lw, N, L, rho, u, v, strict=False); b = P.Run(lw, N, L, rho[::-1], -u[::-1], v[::-1], strict=False)
a.run(1.0, 1.0); b.run(1.0, 1.0)
d = max(float(np.abs(a.U[0] - b.U[0][::-1]).max()), float(np.abs(a.U[1] + b.U[1][::-1]).max()), float(np.abs(a.U[2] - b.U[2][::-1]).max()))
note("mirror-image start gives the mirror image", d < 1e-9 and a.steps == b.steps, largest_difference=d)

# 7 determinism
a = P.Run(lw, N, L, rho, u, v, strict=False); a.run(0.5, 0.25); st = a.state(); a.run(1.0, 0.25); end = a.state()
b = P.Run(lw, N, L, rho, u, v, strict=False); b.load(st); b.run(1.0, 0.25); e2 = b.state()
same = all(np.array_equal(end[k], e2[k]) if isinstance(end[k], np.ndarray) else end[k] == e2[k] for k in end)
note("re-run from a stored state is bit for bit", same)

# 8 four hollow vortices in an ideal medium: where the edge sits, and the floor
flo = []
for N in G:
    lw = Law(press="K", test="never", broken="K", mu=0.0); uw = wall_speed("K", 0.5); a0 = 1.0; L = 16 * a0
    x = (np.arange(N) + 0.5) * L / N; X, Y = np.meshgrid(x, x, indexing="ij"); U = np.zeros((N, N)); V = np.zeros((N, N))
    for cx, cy, sg in ((L / 4, L / 4, 1), (3 * L / 4, L / 4, -1), (L / 4, 3 * L / 4, -1), (3 * L / 4, 3 * L / 4, 1)):
        dx_, dy_ = X - cx, Y - cy; r2 = np.maximum(dx_ ** 2 + dy_ ** 2, 1e-12)
        f = sg * a0 * uw / r2 * np.exp(-r2 / (L / 4) ** 2)                               # each swirl fades before the next: a periodic box holds no net circulation
        U += -dy_ * f; V += dx_ * f
    sp = np.hypot(U, V); rho = np.maximum(equilibrium("K", 0.5, sp), 1e-6)
    r = P.Run(lw, N, L, rho, U, V, strict=False); T = 2 * math.pi * a0 / uw; S0 = P.structures(r); rows = []
    r.run(5 * T, T, lambda r: rows.append(P.structures(r)))
    R0 = np.mean([q["R"] for q in S0]) if S0 else float("nan"); G0 = np.mean([abs(q["Gamma"]) for q in S0]) if S0 else float("nan")
    R5 = np.mean([q["R"] for q in rows[-1]]) if rows[-1] else 0.0; G5 = np.mean([abs(q["Gamma"]) for q in rows[-1]]) if rows[-1] else 0.0
    flo.append(dict(N=N, voids0=len(S0), R0_over_a0=R0 / a0, voids_end=len(rows[-1]), R5_over_R0=R5 / R0 if R0 == R0 else 0.0, Gamma5_over_Gamma0=G5 / G0 if G0 == G0 else 0.0))
note("four hollow vortices, ideal medium: edge where Bernoulli puts it; floor per grid", FULL and abs(flo[-1]["R0_over_a0"] - 1) < 0.1 and flo[-1]["voids_end"] == 4, floors=json.dumps(flo))

# 9 Rayleigh in his medium (P_c = 1/2), against the 1D compressible code. The void is counted as true vacuum, cells below 1 % of the
#   cut-off density. (Changed 2026-12-12 after the first full run: counting cells below half the cut-off density gave 8 % without
#   converging, because medium that has let go at zero pressure spills into the void as debris between 0.3 and 0.607 and was counted
#   differently from the 1D code's Lagrangian wall. Recorded in SHATTER-LEDGER.md, SA-1.)
lw = Law(press="K", pc=0.5, test="never", broken="K", mu=0.0); a0 = 1.0; rc = math.exp(-0.5)
s1 = Run1(lw, a0, N=400, n0=40, rout=8.0, start="still", mu_zero=True, strict=False)
while s1.r[0] > 0.5 * a0 and s1.t < 100:
    s1.step()
t_half1 = s1.t
res = []
for N in (G + (512,) if FULL else G):                                                    # a collapse is short: one more grid is cheap
    L = 16 * a0; x = (np.arange(N) + 0.5) * L / N; X, Y = np.meshgrid(x, x, indexing="ij"); r2 = (X - L / 2) ** 2 + (Y - L / 2) ** 2
    rho = np.where(r2 < a0 ** 2, 1e-6, 1.0)
    r = P.Run(lw, N, L, rho, np.zeros((N, N)), np.zeros((N, N)), strict=False); hit = []
    def on(r):
        A = float((r.prim()[0] < 0.01 * rc).sum()) * r.dx ** 2
        if A < math.pi * (0.5 * a0) ** 2:
            hit.append(r.t); return False
    r.run(3 * t_half1, t_half1 / 50, on); res.append(hit[0] if hit else float("nan"))
d = abs(res[-1] / t_half1 - 1)
note("Rayleigh, empty cylinder to half its radius, against the 1D code", d < (0.05 if FULL else 0.5), t_2D=res, t_1D=t_half1, relative=d)

if FULL:
    (HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "check2d.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("all pass" if all(v["ok"] for v in out.values()) else "SOME FAIL")
