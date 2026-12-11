#!/usr/bin/env python3
"""Size or shape? The wave equation alone (telegraph.py), on the 2 x 2 of shape (pitch b_u of n or p) and size (R_max of n or p).
Tube radius and Gamma stay the row's own species' (they differ by 0.14 %). Also: the same at fixed arc length, and a larger box."""
import math, sys
from pathlib import Path
import torch
from telegraph import *  # noqa
import telegraph as TG
ts = [2 * i * TAU0 for i in range(6)]
rows = []
for name, what in (("n", "shape n, size n"), ("n:X_b_R", "shape p, size n"), ("p:X_b_R", "shape n, size p"), ("p", "shape p, size p"), ("n:X_b", "shape p, arc length of n"), ("n:X_scale", "shape n, scale of p")):
    ic = NU.build(name, amp="A2"); p = ic["params"]["ic_params"]
    for L, N in ((4.0, 96), (6.0, 144)):
        c = curve(name, ts, N=N, L=L); rows.append(dict(ic=name, what=what, box=L, b_u=p["b_u"], R_max_fm=p["scale_fm"], L_fm=p["scale_fm"] * NU.length(NU.trefoil(p["b_u"])), K_over_K0=[k / c[0][0] for k, _ in c], K0=c[0][0] * L ** 3))
        r = rows[-1]; print(f"{what:26s} box {L}  b_u {r['b_u']:.4f}  R_max {r['R_max_fm']:.4f}  arc {r['L_fm']:.3f}  K0 {r['K0']:.5f}  K/K0 at 2..10 tau0", [round(x, 4) for x in r["K_over_K0"][1:]], flush=True)
save("sizeshape", rows)
