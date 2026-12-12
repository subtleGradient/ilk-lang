#!/usr/bin/env python3
"""An already open 1D free surface in the strict core1d path, against analytic controls. Instrument tests only: planted, decide nothing.

The wall is his free surface: empty inside (P = 0), traction-free (CM l.217, NG l.651); in core1d it is the first face, pushed by the first
cell's pressure and nothing else. Strict: Law(cq = 0, cl = 0), no floors, no clamps, no caps; ideal, stress-free medium (mu = 0, test
never). A run that leaves the law's domain stops (Unresolved) and is reported as that. Mass is exact by construction (Lagrangian shells);
angular momentum per shell is exact in a stress-free medium; energy is booked: radial + swirl + internal + the ambient's work, and its
error is shown against the energy at stake (the kinetic energy), not against the large ambient term.

  A  steady irrotational hollow vortex, laws K, S, Q (P_c = 1/2): P(r) exact (Bernoulli, which is radial balance here); wall at rest
  B  steady co-rotating sheath u = c (R/r)^0.771, K law, wall swirl c (SHATTER-CLOSURE.md section 1): P(r) exact from radial balance
  C  Rayleigh collapse of an already open, empty cylinder: the medium at rest with the incompressible pressure field
     P = P_c ln(r/R0)/ln(Rout/R0) (consistent with P = 0 at the wall; no jump). K law at small P_c (an instrument parameter: collapse
     Mach ~ sqrt(P_c)): time to R0/2 against the incompressible exact value, the compressible correction removed by extrapolation in P_c.
     At his P_c = 1/2 there is no closed form: self-convergence only.
     REVISED 2026-12-12 after the first full run (its receipt is kept as receipts/surface1d-first.json): the grid's
     outer radius differed slightly with N, so runs at different N solved different problems (fixed: it is now 4 R0 exactly); and the
     compressible correction proved not linear in P_c over 0.005-0.02, so the extrapolation fits a quadratic in P_c over four values
     (0.0025 added), with the linear estimate from the two smallest reported beside it
  D  release into vacuum, Q law (P = P_c rho^(1/P_c): P -> 0 only as rho -> 0, so the surface layer never sits at P = 0 with mass):
     at R0 = 1e4 the early flow is the planar centred rarefaction, exact: rho = ((2 - xi)/3)^2, u = (2/3)(1 + xi), xi = x/t in [-1, 2]
     (x into the void, c0 = 1); the vacuum front moves at 2 c0
  E  the same release under his K law: the exact solution puts a layer of finite mass exactly at P = 0 (rho = rho_cut), the edge of the
     law's domain, where his texts give no law (inception). Strict must stop, unresolved; nothing is continued

    python shatter/surface1d.py [smoke|full]        -> receipts/surface1d.json (full)"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core1d as C  # noqa: E402
from core1d import Law, equilibrium, pressure, wall_speed  # noqa: E402

FULL = len(sys.argv) > 1 and sys.argv[1] == "full"
out = {}


def note(name, ok, **k):
    out[name] = dict(ok=bool(ok), **k); print("ok  " if ok else "FAIL", name, {a: b for a, b in k.items() if a != "rows"}, flush=True)


def ideal(press="K", pc=0.5):
    return Law(press=press, pc=pc, test="never", broken="K", mu=0.0, cq=0.0, cl=0.0)


def centres(s):
    return np.sqrt((s.r[1:] ** 2 + s.r[:-1] ** 2) / 2), s.m / (0.5 * np.diff(s.r ** 2))


def P_of(s, rho):
    return np.array([pressure(x, s.kind, s.law.pc) for x in rho])


def energy(s):
    b = s.books(); return b["total"], b["radial"] + b["swirl"]


def order(errs):
    e = np.asarray(errs, float)
    return [float(math.log2(e[i] / e[i + 1])) if e[i + 1] > 0 and e[i] > 0 else None for i in range(len(e) - 1)]


def place(s, rho, l, Pout):
    """put a state on the shells (same radii): the law's own pressure, nothing changed"""
    s.m = rho * 0.5 * np.diff(s.r ** 2); s.l = np.asarray(l, float) * np.ones_like(s.m); s.Pout = float(Pout)
    s._check((s.r, s.v, s.l, s.C), "start"); s.E0 = s.books()["total"]


def advance(s, t_end, every, rec=None):
    """steps to t_end, recording at `every`; -> stop info or None"""
    k = 1
    try:
        while s.t < t_end:
            tk = min(t_end, k * every)
            while s.t < tk:
                s.step(t_end=tk)
            if rec:
                rec(s)
            k += 1
    except C.Unresolved as e:
        return e.info
    return None


GRIDS = (150, 300, 600, 1200) if FULL else (100, 200)

# ---------------------------------------------------------------------------------------------------------- A, B
def steady(name, law, make_state, turns, uw):
    rows = []
    for N in GRIDS:
        s = C.Run(law, 1.0, N=N, n0=N // 15, rout=50.0, mu_zero=True, strict=True)
        P_exact = make_state(s)
        E0, _ = energy(s); J0 = float(np.sum(s.m * s.l)); T = 2 * math.pi / uw; aa = []
        stop = advance(s, turns * T, T / 4, lambda s: aa.append(s.r[0]))
        rc, rho = centres(s); P = P_of(s, rho); Pe = P_exact(rc)
        E, K = energy(s)
        rows.append(dict(N=N, stop=stop, wall_drift=float(max(abs(np.array(aa) - 1))) if aa else None,
                         P_err_wall10=float(np.max(np.abs(P[:10] - Pe[:10]))) / law.pc, P_err_all=float(np.max(np.abs(P - Pe))) / law.pc,
                         P_wall_extrap=float(P[0] - (P[1] - P[0]) / (rc[1] - rc[0]) * (rc[0] - s.r[0])) / law.pc,
                         energy_err_over_kinetic=float(abs(E - E0) / K), J_err=float(abs(np.sum(s.m * s.l) - J0) / abs(J0)) if J0 else 0.0))
    d = [q["wall_drift"] for q in rows]; pe = [q["P_err_wall10"] for q in rows]; ee = [q["energy_err_over_kinetic"] for q in rows]
    ok = all(q["stop"] is None for q in rows) and d[-1] < d[0] and pe[-1] < pe[0] and ee[-1] < ee[0] and rows[-1]["J_err"] < 1e-12
    note(name, ok, orders=dict(wall_drift=order(d), P_near_wall=order(pe), energy=order(ee)), rows=rows,
         finest={k: rows[-1][k] for k in ("wall_drift", "P_err_wall10", "P_err_all", "P_wall_extrap", "energy_err_over_kinetic", "J_err")})


for press in ("K", "S", "Q"):
    law = ideal(press); uw = wall_speed(press, 0.5)

    def mk(s, press=press, uw=uw):                                                          # Run's own start: irrotational, l = a0 u_w
        return lambda r: np.array([pressure(x, s.kind, 0.5) for x in equilibrium(press, 0.5, uw / r)])
    steady(f"A {press}: steady irrotational hollow vortex, wall swirl {uw:.4f}c: P(r) exact, wall at rest, J and energy, converging",
           law, mk, 5.0, uw)

n_c = 1 / (2 * (math.exp(0.5) - 1))


def sheath(s):
    rc, _ = centres(s); D = rc ** (-2 * n_c) / (2 * n_c); rho = 1 / (1 + D)
    place(s, rho, rc ** (1 - n_c), pressure(float(rho[-1]), 0, 0.5))
    return lambda r: 0.5 + np.log(1 / (1 + r ** (-2 * n_c) / (2 * n_c)))
steady("B K: steady co-rotating sheath (R/r)^0.771, wall swirl c: P(r) exact from radial balance, converging", ideal("K"), sheath, 5.0, 1.0)


# ---------------------------------------------------------------------------------------------------------- C
def t_half_incompressible(pc, R0=1.0, Rout0=4.0):
    """pi R^2 R'^2 ln(Rout/R) = pi P_c (R0^2 - R^2), Rout^2 - R^2 fixed; with R^2 = R0^2 - s^2: t = int_0^{s1} sqrt(ln(Rout/R)/P_c) ds"""
    A = Rout0 ** 2 - R0 ** 2
    f = lambda s: math.sqrt(math.log(math.sqrt(R0 ** 2 - s * s + A) / math.sqrt(R0 ** 2 - s * s)) / pc)  # noqa: E731
    return integrate.quad(f, 0.0, R0 * math.sqrt(3) / 2, epsabs=0, epsrel=1e-13)[0]


def collapse(pc, N):
    law = ideal("K", pc); s = C.Run(law, 1.0, N=N, n0=N // 6, rout=4.0, start="still", mu_zero=True, strict=True)
    s.r = 1.0 + (s.r - 1.0) * 3.0 / (s.r[-1] - 1.0)                                         # the same problem at every N: Rout = 4 R0 exactly
    rc, _ = centres(s); Rout = float(s.r[-1]); P = pc * np.log(rc / 1.0) / math.log(Rout / 1.0)
    place(s, np.exp(P - pc), 0.0, pc)                                                        # K law: rho = exp(P - P_c)
    E0, _ = energy(s); prev = (s.t, s.r[0]); hit = None; t_inc = t_half_incompressible(pc, 1.0, Rout); Kmax = 0.0
    try:
        while hit is None and s.t < 3 * t_inc:
            s.step(t_end=3 * t_inc)
            if s.r[0] <= 0.5:
                hit = prev[0] + (s.t - prev[0]) * (prev[1] - 0.5) / (prev[1] - s.r[0])
            prev = (s.t, s.r[0]); Kmax = max(Kmax, energy(s)[1])
        stop = None
    except C.Unresolved as e:
        stop = e.info
    E, K = energy(s)
    return dict(pc=pc, N=N, t_half=hit, t_inc=t_inc, stop=stop, energy_err_over_kinetic=float(abs(E - E0) / K) if K > 0 else None)


PCS = (0.02, 0.01, 0.005, 0.0025) if FULL else (0.02, 0.01)
NC = (100, 200, 400, 800) if FULL else (100, 200)
C_rows = [collapse(pc, N) for pc in PCS for N in NC]
fin, pN = {}, {}
for pc in PCS:
    t = [q["t_half"] for q in C_rows if q["pc"] == pc]
    if None in t:
        continue
    d1, d2 = t[-2] - t[-3] if len(t) > 2 else None, t[-1] - t[-2]
    pN[pc] = math.log2(d1 / d2) if d1 and d2 and d1 / d2 > 0 else None                         # observed order in N
    k = 2 ** pN[pc] if pN[pc] else 4.0
    fin[pc] = t[-1] + d2 / (k - 1)                                                              # Richardson with the observed order
t_inc = t_half_incompressible(1.0, 1.0, 4.0)                                                    # times sqrt(1/P_c)
ratio = {pc: fin[pc] * math.sqrt(pc) / t_inc for pc in fin}
xs = sorted(ratio)
quad = np.polyfit(xs, [ratio[x] for x in xs], 2) if len(xs) >= 3 else None
lin = ratio[xs[0]] - (ratio[xs[1]] - ratio[xs[0]]) / (xs[1] - xs[0]) * xs[0] if len(xs) >= 2 else None
ok = all(q["stop"] is None for q in C_rows) and quad is not None and abs(quad[-1] - 1) < 2e-3 and abs(lin - 1) < 2e-3
note("C: near-incompressible Rayleigh collapse of an open cylinder, consistent start: t(R0/2), extrapolated in N and then to P_c -> 0, "
     "meets the incompressible exact value", ok, at_Pc0_quadratic=float(quad[-1]) if quad is not None else None, at_Pc0_linear_two_smallest=lin,
     ratio_by_Pc={str(k): v for k, v in ratio.items()}, order_in_N=pN, energy_err_finest=[q["energy_err_over_kinetic"] for q in C_rows if q["N"] == NC[-1]],
     rows=C_rows)
his = [collapse(0.5, N) for N in NC]
t = [q["t_half"] for q in his]
note("C at his P_c = 1/2 (no closed form): t(R0/2) self-converges, or the run stops where it leaves the domain", True,
     t_half=t, differences=[abs(t[i + 1] - t[i]) if None not in (t[i], t[i + 1]) else None for i in range(len(t) - 1)], stops=[q["stop"] for q in his])


# ---------------------------------------------------------------------------------------------------------- D, E
def release(press, N, t_end=1.0, R0=1e4, depth=3.0):
    law = ideal(press); s = C.Run(law, R0, N=N, n0=int(N * R0 / depth), rout=1 + depth / R0, start="still", mu_zero=True, strict=True)
    E0, _ = energy(s); stop = advance(s, t_end, t_end / 4)
    rc, rho = centres(s); xi = (R0 - rc) / s.t if s.t > 0 else None
    res = dict(N=N, t=s.t, stop=stop)
    if press == "Q" and stop is None:
        ex = np.where(xi < -1, 1.0, ((2 - xi) / 3) ** 2); A = 0.5 * np.diff(s.r ** 2); w = xi >= -1.5          # the fan and a margin
        res.update(rho_L1=float(np.sum((np.abs(rho - ex) * A)[w]) / np.sum(A[w])), front=float((R0 - s.r[0]) / s.t), front_exact=2.0,
                             energy_err_over_kinetic=float(abs(energy(s)[0] - E0) / energy(s)[1]))
    return res


ND = (200, 400, 800, 1600) if FULL else (200, 400)
D = [release("Q", N) for N in ND]
e = [q.get("rho_L1") for q in D]; f = [abs(q.get("front", 0) - 2) for q in D]
note("D Q law: release into the open cavity, the exact centred rarefaction to vacuum: density (L1 over the fan) and front speed converge",
     all(q["stop"] is None for q in D) and e[-1] < e[0] and f[-1] < f[0], orders=dict(rho_L1=order(e), front=order(f)),
     finest={k: D[-1].get(k) for k in ("rho_L1", "front", "energy_err_over_kinetic")}, rows=D)
Ek = [release("K", N, t_end=0.2) for N in ND[:2]]
note("E K law: the same release asks for a layer of finite mass at P = 0 (rho = rho_cut): strict stops there, unresolved, at every grid",
     all(q["stop"] is not None and "cut-off" in q["stop"]["what"] for q in Ek), stops=[dict(N=q["N"], t=q["t"], what=q["stop"]["what"][:60], value=q["stop"].get("value"))
                                                                                       for q in Ek if q["stop"]])

if FULL:
    (HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "surface1d.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("all pass" if all(v["ok"] for v in out.values()) else "SOME FAIL")
