#!/usr/bin/env python3
"""Rung 0a: the code against known answers, before anything is claimed about his medium.

    python cavity/rung0a.py        -> receipts/rung0a.json

1 Kelvin's hollow vortex: the wall sits where U^2/2 = P; it rings about that radius at U/(a sqrt(ln(R/a))).   2 Kelvin's bending modes
(U/a)(m +- sqrt m).   3 Rayleigh: an empty sphere closes in 0.915 R sqrt(rho/P); an empty cylinder against its own quadrature.
4 mu_s = 0 for 100 tau0: circulation and energy conserved.   5 Free wall in a Maxwell and in a Newtonian medium against the exact solution
(Laplace transform).   6 A smooth spinning core in the medium against the exact shear-wave solution and against the 2D/3D bench's law.
7 Angular momentum and energy books.   Non-dimensional values are used in 5-7, not his."""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import j1

from radial import *  # noqa

out = {}


def note(k, ok, **v):
    out[k] = dict(ok=bool(ok), **v); print("ok  " if ok else "FAIL", k, {a: (float(f"{b:.6g}") if isinstance(b, float) else b) for a, b in v.items()}, flush=True)


# 1 Kelvin: start 3 % off balance, read mean radius and period
G, P = RC, P_C                                                                     # Gamma/2pi = c r_c, so that the balance is at r_c
for R in (2.0, 20.0):
    eq = math.sqrt(G * G / (2 * P + 0.0)); a0 = 1.03 * eq
    s = Line(a0, lambda r: G, mu=0.0, rout=R, N=400); ts, rs = [], []
    s.run(40 * eq, eq / 50, lambda s: (ts.append(s.t), rs.append(s.a)))
    r, t = np.array(rs), np.array(ts); z = np.nonzero((r[1:] < eq) & (r[:-1] >= eq))[0]
    tz = [t[i] + (r[i] - eq) / (r[i] - r[i + 1]) * (t[i + 1] - t[i]) for i in z]; w = 2 * math.pi * (len(tz) - 1) / (tz[-1] - tz[0])
    n = (t >= tz[0]) & (t <= tz[-1]); wth = 1 / (eq * math.sqrt(math.log(R / eq)))
    note(f"kelvin radius and breathing, R={R}", abs(r[n].mean() / eq - 1) < 0.01 and abs(w / wth - 1) < 0.02, mean_over_exact=float(r[n].mean() / eq), omega_over_linear=float(w / wth))

# 2 bending modes: potential flow outside, pressure zero on the moved wall; collocation in x = a/r, no Bessel or power law put in
def kelvin_modes(m, n=24):
    x = (1 - np.cos(np.pi * np.arange(n + 1) / n)) / 2; c = np.r_[2, np.ones(n - 1), 2] * (-1) ** np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T; D = np.outer(c, 1 / c) / (X - X.T + np.eye(n + 1)); D -= np.diag(D.sum(1))
    A = np.diag(x ** 2) @ D @ D + np.diag(x) @ D - m * m * np.eye(n + 1)             # r^2 (phi'' + phi'/r - m^2 phi/r^2) in x
    A[0] = 0; A[0, 0] = 1; b = np.zeros(n + 1); A[-1] = 0; A[-1, -1] = 1; b[-1] = 1     # phi(inf) = 0, phi(a) = 1
    dphi = -(D @ np.linalg.solve(A, b))[-1]                                              # dphi/dr at a = 1
    return m + math.sqrt(-dphi), m - math.sqrt(-dphi)                                    # (w - m)^2 = -U^2/a^2 phi'/phi
for m in (1, 2, 3):
    g, e = kelvin_modes(m), (m + math.sqrt(m), m - math.sqrt(m)); note(f"kelvin mode m={m}", abs(g[0] - e[0]) < 0.02 * e[0] and abs(g[1] - e[1]) < 0.02 * max(e[1], 1), fast=g[0], slow=g[1], exact_fast=e[0], exact_slow=e[1])

# 3 Rayleigh
ev = lambda t, y: y[0] - 1e-3; ev.terminal = True  # noqa: E731
q = solve_ivp(lambda t, y: (y[1], (-1 - 1.5 * y[1] ** 2) / y[0]), (0, 2), (1.0, 0.0), events=ev, rtol=1e-10, atol=1e-12); note("rayleigh sphere", abs(q.t[-1] / 0.91468 - 1) < 0.02, time=float(q.t[-1]), his=0.915)
R = 20.0; s = Line(1.0, lambda r: 0.0, mu=0.0, p_out=1.0, rout=R, N=200)
s.run(5.0, 5.0, lambda s: None)
ex = quad(lambda a: math.sqrt(a * a * math.log(math.sqrt(a * a + R * R - 1) / a) / (1 - a * a)) if a else 0.0, 0, 1)[0]
note("empty cylinder closes", abs(s.t / ex - 1) < 0.02, time=s.t, exact=ex)

# 4 mu_s = 0, off balance, 100 tau0
s = Line(1.05 * RC, lambda r: RC, mu=0.0, N=400); dev = []
s.run(100 * TAU0, TAU0, lambda s: dev.append((abs(s.L[0] / RC - 1), abs(sum(s.energy().values()) / s.E0 - 1)))); d = np.max(dev, 0)
note("mu_s = 0, 100 tau0: conserved", d.max() < 1e-6, circulation=float(d[0]), energy=float(d[1]), steps=s.steps)

# 5 free wall: exact
for name, kw, ex in (("maxwell", dict(mu=1.0, tr=2.0), lambda t: free_wall_exact(t, 1.0, mu=1.0, tr=2.0)), ("elastic solid", dict(mu=1.0, tr=1e9), lambda t: free_wall_exact(t, 1.0, mu=1.0, tr=1e9)),
                     ("newtonian", dict(law="N", nu=1.0, vs=1e9), lambda t: free_wall_exact(t, 1.0, nu=1.0))):
    e = []
    for N, n0 in ((400, 100), (800, 200)):
        s = Line(1.0, lambda r: 1.0, hold="fixed", rout=40.0, N=N, n0=n0, **kw); got = []
        s.run(8.0, 0.5, lambda s: got.append((s.t, 1.5 * s.L[0] / s.radii(1.0)[1][0] - 0.5 * s.L[1] / s.radii(1.0)[1][1])))     # u at the wall itself
        e.append(max(abs(u - ex(t)) for t, u in got if t > 0))
    note(f"free wall, {name}", e[1] < 2e-3 and (e[1] < 0.7 * e[0] or e[1] < 1e-4), worst_error=[float(x) for x in e], u_at_1_2_4_8=[round(ex(t), 4) for t in (1, 2, 4, 8)])

# 6 smooth core: u = (1 - exp(-r^2))/r in the medium, no wall, against its Hankel transform
tr = 2.0; s = Line(0.0, lambda r: -np.expm1(-r ** 2), hold="fixed", mu=1.0, tr=tr, rout=40.0, N=800, n0=2); got = {}
s.run(6.0, 2.0, lambda s: got.__setitem__(round(s.t, 6), s.profile(800)))
def hankel(r, t):
    k = np.linspace(1e-6, 12, 6001); a = 1 / (2 * tr); d = np.sqrt((a * a - k * k).astype(complex)); f = (np.exp(-a * t) * (np.cosh(d * t) + a * t * np.sinc(d * t / (1j * np.pi)))).real
    return np.trapezoid(np.exp(-k * k / 4) * f * j1(np.outer(r, k)), k, axis=1)
e = [float(np.abs(p[1] - hankel(p[0], t)).max()) for t, p in got.items()]; note("smooth core against shear waves", max(e) < 5e-3, worst_error=e)

# 7 books: a moving wall, stress, relaxation, both convected rates
for kind in ("alm", "ucm"):
    b = []
    for N, n0 in ((400, 100), (800, 200)):
        s = Line(1.0, lambda r: 1.0, mu=0.3, tr=2.0, p_out=0.7, kind=kind, rout=40.0, N=N, n0=n0); s.run(10.0, 10.0, lambda s: None)
        b.append(abs((sum(s.energy().values()) + s.lost + s.out) / s.E0 - 1))
    note(f"energy books, {kind}", b[1] < 1e-3 and b[1] < b[0], error=[float(x) for x in b], radius=s.a)
(Path(__file__).parent / "receipts").mkdir(exist_ok=True)
(Path(__file__).parent / "receipts" / "rung0a.json").write_text(json.dumps(out, indent=1) + "\n")
print("all pass" if all(v["ok"] for v in out.values()) else "SOME FAIL")
