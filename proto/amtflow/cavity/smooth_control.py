#!/usr/bin/env python3
"""The control of CAVITY-PREREG.md section 4 that rung 0b's runner left out: a smooth core of radius r_t at v_s, no cavity, his medium (law
K), against the exact shear-wave solution. The prereg says kinetic energy within 1 %; a 1/r tail has unbounded energy, so the velocity within 2 fm is compared, to 1 % of v_s."""
import json, math
from pathlib import Path
import numpy as np
from scipy.special import j1
from radial import *  # noqa
import sys
NC = int(sys.argv[1]) if len(sys.argv) > 1 else 32
s0, tr = RT, R_E
G = VS * RT / (1 - math.exp(-1))                                               # u = G (1 - exp(-r^2/s0^2))/r peaks near v_s
s = Line(0.0, lambda r: G * -np.expm1(-(r / s0) ** 2), hold="fixed", rout=20.0, N=1600, n0=NC, law="K"); out = []
k = np.linspace(1e-7, 40 / s0, 40001)
def exact_u(r, t):
    a = 1 / (2 * tr); d = np.sqrt((a * a - VS ** 2 * k * k).astype(complex)); f = (np.exp(-a * t) * (np.cosh(d * t) + a * t * np.sinc(d * t / (1j * np.pi)))).real
    return G * np.trapezoid(np.exp(-(k * s0) ** 2 / 4) * f * j1(np.outer(r, k)), k, axis=1)     # u = int A f J1(kr) k dk, A = G exp(-k^2 s0^2/4)/k
def look(s):
    p = s.profile(800); m = p[0] < 2.0
    out.append((s.t / TAU0, float(np.abs(p[1][m] - exact_u(p[0][m], s.t)).max() / VS), float(np.abs(p[1][m]).max() / VS)))
s.run(10 * TAU0, TAU0, look)
e = max(q[1] for q in out); print("control: smooth core at v_s, his medium, worst error in u within 2 fm over 10 tau0:", f"{e:.1e} v_s", " (the prereg asks 1 %)", " peak u/v_s at 0, 2, 6, 10 tau0:", [round(out[i][2], 4) for i in (0, 2, 6, 10)])
(Path(__file__).parent / "receipts" / "smooth-control.json").write_text(json.dumps(dict(worst_over_vs=e, series=out, note="judged on u within 2 fm: the energy of a 1/r tail is unbounded")) + "\n")
