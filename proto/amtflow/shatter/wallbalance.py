#!/usr/bin/env python3
"""Radial balance at a void's wall for a general swirl profile u(r) (SHATTER-CLOSURE.md section 1). Planted checks; decides nothing.

Steady, circular, stress-free, barotropic: dP/dr = rho u^2/r, so dh/dr = u^2/r with h = int dP/rho. With ambient P_c at infinity and P = 0
at the wall r = R:

    h_c = int_0^{P_c} dP/rho = int_R^inf u^2 dr/r = u_w^2 I,      I = int_R^inf (u/u_w)^2 dr/r.

Bernoulli across streamlines (h + u^2/2 the same on every circle) holds only where d(h + u^2/2)/dr = u omega = 0: the irrotational exterior
u = u_w R/r, I = 1/2. Swirl decaying faster than 1/r (counter-rotating vorticity outside) has I < 1/2; slower (co-rotating vorticity, a
rotational sheath) has I > 1/2. u_w > c exactly when I < h_c/c^2.

    A  u_w for profiles under laws K, S, Q (quadrature)
    B  the code's starts: the 1D vortex (irrotational, l = const per shell) and the 2D planted quartet (tapered 1/r swirl with density from
       pointwise Bernoulli, which is radial balance only if the swirl is irrotational)
    C  the 1D code itself (core1d strict: no artificial viscosity, no floors; ideal medium): a co-rotating sheath u = c (R/r)^n with n = c^2/(2 h_c), in radial balance, keeps its wall
       at R with the wall at c; an irrotational exterior with its wall forced to c (in radial balance, so P > 0 at R) does not

    python shatter/wallbalance.py          -> receipts/wallbalance.json"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core1d as C  # noqa: E402
import planar2d as P  # noqa: E402
from core1d import Law, equilibrium, wall_speed  # noqa: E402

PC = 0.5
HC = {"K": math.exp(PC) - 1, "S": -math.log(1 - PC), "Q": PC / (1 - PC)}            # int_0^{P_c} dP/rho, c = rho_0 = 1
out = {}


def I_of(shape, R=1.0):
    f = lambda r: shape(r) ** 2 / r  # noqa: E731
    v, _ = integrate.quad(f, R, np.inf, limit=400)
    return v


# ---------------------------------------------------------------------------------------------------------- A
s = 4.0                                                                                       # the quartet's taper length L/4 at L = 16 a0
profiles = {
    "irrotational, u = u_w R/r": lambda r: 1 / r,
    "irrotational, ambient at 8 R (finite box)": None,
    "the 2D quartet's tapered swirl, (R/r) exp(-(r^2 - R^2)/s^2), s = 4R": lambda r: math.exp(-(r * r - 1) / s ** 2) / r,
    **{f"power law (R/r)^{n}": (lambda r, n=n: r ** -n) for n in (0.5, 0.7213, 0.7708, 1.5, 2.0)},
}
A = {}
for name, f in profiles.items():
    I = 0.5 * (1 - 1 / 64) if f is None else I_of(f)
    A[name] = dict(I=I, **{f"u_w_{k}": math.sqrt(h / I) for k, h in HC.items()})
out["A_wall_speed_by_profile"] = A
out["A_bernoulli_check"] = {k: dict(wall_speed=wall_speed(k, PC), from_I_half=math.sqrt(2 * h)) for k, h in HC.items()}
out["A_n_for_wall_at_c"] = {k: 1 / (2 * h) for k, h in HC.items()}
# a finite sheath: u = u_w (R/r)^n for R < r < r1, irrotational beyond. I = (1 - r1^-2n)/(2n) + r1^-2n/2 (n = 0: ln r1 + 1/2). Wall at c needs
# I = h_c: the sheath's outer radius r1, and the circulation far away over that at the wall, Gamma_inf/Gamma_wall = r1^(1-n)
from scipy.optimize import brentq  # noqa: E402
def I_sheath(n, r1):
    return (math.log(r1) if n == 0 else (1 - r1 ** (-2 * n)) / (2 * n)) + r1 ** (-2 * n) / 2
sh = {}
for k, h in HC.items():
    for n in (0.0, 0.25, 0.5):
        if I_sheath(n, 1e6) > h:
            r1 = brentq(lambda x: I_sheath(n, x) - h, 1.0 + 1e-12, 1e6); sh[f"{k}|n={n}"] = dict(r1_over_R=r1, Gamma_inf_over_Gamma_wall=r1 ** (1 - n))
out["A_finite_sheath_for_wall_at_c"] = sh
print(json.dumps(sh), flush=True)
print(json.dumps(out["A_n_for_wall_at_c"]), flush=True)
for k, v in A.items():
    print(f"{k:70s} I {v['I']:.4f}  u_w K {v['u_w_K']:.4f} S {v['u_w_S']:.4f} Q {v['u_w_Q']:.4f}", flush=True)

# ---------------------------------------------------------------------------------------------------------- B
ideal = Law(press="K", pc=PC, test="never", broken="K", mu=0.0, cq=0.0, cl=0.0)                 # strict: no artificial viscosity
r1 = C.Run(ideal, 1.0, N=600, n0=40, rout=1000.0, start="vortex", mu_zero=True, strict=True)
Af = 0.5 * np.diff(r1.r ** 2); rho = r1.m / Af; rc = np.sqrt((r1.r[1:] ** 2 + r1.r[:-1] ** 2) / 2); u = r1.l / rc
p = np.array([C.pressure(x, 0, PC) for x in rho])
dpdr = np.diff(p) / np.diff(rc); cent = 0.5 * (rho[1:] * u[1:] ** 2 / rc[1:] + rho[:-1] * u[:-1] ** 2 / rc[:-1])
out["B_1D_start"] = dict(profile="l = r u constant per shell (irrotational)", u_wall=float(r1.l[0] / r1.r[0]), bernoulli_wall=wall_speed("K", PC),
                         max_rel_residual_first_100_faces=float(np.max(np.abs(dpdr[:100] - cent[:100]) / np.abs(cent[:100]))))
# the 2D quartet: one isolated tapered vortex with the code's density (pointwise Bernoulli): mismatch of radial balance at the wall
uw = wall_speed("K", PC)
rr = np.linspace(1.0, 12.0, 200001); uu = uw * np.exp(-(rr ** 2 - 1) / s ** 2) / rr * math.exp(-1 / s ** 2)  # as floor2d: a0 uw/r exp(-r^2/s^2)
D_true = integrate.trapezoid(uu ** 2 / rr, rr) - integrate.cumulative_trapezoid(uu ** 2 / rr, rr, initial=0)  # int_r^12 u^2/r', ~ to infinity
h_wall_balance = HC["K"] - D_true[0]                                                                         # h above the cut-off at R
out["B_2D_quartet_start"] = dict(u_at_R_over_bernoulli=float(uu[0] / uw), density_at_R_code=float(equilibrium("K", PC, np.array([uu[0]]))[0]),
                                 h_above_cutoff_at_R_under_radial_balance_over_h_c=float(h_wall_balance / HC["K"]),
                                 note="the code's start puts P = 0 where pointwise Bernoulli does; radial balance of the same swirl puts P > 0 there")
# and on the grid at t = 0: azimuthal mean of (dP/dr - rho u_theta^2/r) around one vortex, N = 256
import floor2d as F  # noqa: E402
L, rho2, U2, V2, cs, _ = F.quartet(256); dx = L / 256; cx, cy, _ = cs[0]
x = (np.arange(256) + 0.5) * dx; X, Y = np.meshgrid(x, x, indexing="ij"); Rr = np.hypot(X - cx, Y - cy)
p2 = P._pressure_grid(rho2, 0, PC, np.ones(rho2.shape, bool))
gx, gy = np.gradient(p2, dx); ut = (-(Y - cy) * U2 + (X - cx) * V2) / np.maximum(Rr, 1e-12)
res = (gx * (X - cx) + gy * (Y - cy)) / np.maximum(Rr, 1e-12) - rho2 * ut ** 2 / np.maximum(Rr, 1e-12)
bins = np.arange(1.25, 3.01, 0.25); prof = []
for a_, b_ in zip(bins[:-1], bins[1:]):
    m = (Rr >= a_) & (Rr < b_)
    prof.append(dict(r=float((a_ + b_) / 2), mean_residual=float(res[m].mean()), mean_centripetal=float((rho2 * ut ** 2 / np.maximum(Rr, 1e-12))[m].mean())))
out["B_2D_quartet_grid_t0"] = prof
print(json.dumps(out["B_1D_start"]), json.dumps(out["B_2D_quartet_start"]), flush=True)


# ---------------------------------------------------------------------------------------------------------- C
def run1d(n, wall_u, turns=5.0):
    """ideal 1D medium (K law), u = wall_u (R/r)^n outside R = 1, density from radial balance with ambient rho_0 = 1 at infinity"""
    r = C.Run(ideal, 1.0, N=600, n0=40, rout=1000.0, start="vortex", mu_zero=True, strict=True)
    rc = np.sqrt((r.r[1:] ** 2 + r.r[:-1] ** 2) / 2)
    D = wall_u ** 2 / (2 * n) * rc ** (-2 * n)                                                # int_r^inf u^2/r'
    rho = 1 / (1 + D)                                                                         # K law: h - h_amb = 1 - 1/rho = -D
    r.m = rho * 0.5 * np.diff(r.r ** 2); r.l = wall_u * rc ** (1 - n)
    r.Pout = float(C.pressure(float(rho[-1]), 0, PC)); r.E0 = r.books()["total"]; r.Es0 = max(r.swirl(), 1e-300)
    T = 2 * math.pi / wall_u; rows = []
    stop = None
    try:
        for k in range(1, int(turns * 4) + 1):
            while r.t < k * T / 4:
                r.step(t_end=k * T / 4)
            q = r.look(); rows.append(dict(turns=round(r.t / T, 3), a=q["a"], u_wall=q["u_wall"], rho_wall=q["rho_wall"]))
    except C.Unresolved as e:                                                                  # strict: stopped; never read as a collapse
        stop = e.info
    return dict(n=n, wall_u=wall_u, rho_wall_start=float(rho[0]), P_wall_start=float(C.pressure(float(rho[0]), 0, PC)), rows=rows, unresolved=stop,
                a_range=[min(q["a"] for q in rows), max(q["a"] for q in rows)] if rows else None)


n_c = 1 / (2 * HC["K"])
cases = {"co-rotating sheath, n = c^2/(2 h_c), wall at c": run1d(n_c, 1.0),
         "irrotational, wall at the Bernoulli speed 1.139c (control)": run1d(1.0, uw),
         "irrotational, wall forced to c": run1d(1.0, 1.0)}
out["C_1D_dynamics"] = cases
for k, v in cases.items():
    print(k, "rho_wall0 %.4f P_wall0 %.4f" % (v["rho_wall_start"], v["P_wall_start"]), "a over 5 turns", v["a_range"], "unresolved:", v["unresolved"], flush=True)
(HERE / "receipts").mkdir(exist_ok=True)
(HERE / "receipts" / "wallbalance.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
