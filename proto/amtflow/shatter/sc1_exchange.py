"""Audit of L_int = -/+ q R on the AC-W2 plane sector (SC1-EXCHANGE-PREREG.md).

R (here `R`, the SC-1 reserve e_q) is distinct from the channel rotation
lambda grad beta. Exact Fractions in the AMT test units c=3, rho=2,
alpha=1/137, t_p=2 (P_c=9), except the capacity scan (SC-1 units, floats).
Explicit raises, safe under `python -O`. No time integration.

Plane sector: lambda(t,x), beta = pol.x, V = t_p lambda_t, B = ell lambda_x,
loads (V^2 + lambda^2)/(alpha c^2). L = a lambda_t^2 - g lambda_x^2 + mu lambda^2 + const,
omega^2(k) = (g k^2 - mu)/a for exp(i(kx - omega t)).

    python sc1_exchange.py [out.json]      # default: sc1_exchange.json here
"""
import inspect
import json
import os
import platform
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

import amt_channels as ac
import amt_wave_current as aw
from sc1_tangent import need

HERE = Path(__file__).resolve().parent
M = ac.Medium(Q(3), Q(2), Q(1, 137), Q(2))
C, AL, TP, PC = M.c, M.alpha, M.tp, M.pc
ELL = C*TP
A0 = PC*AL*TP**2/(2*C**2)            # AC-W2 kinetic coefficient of lambda_t^2
G = PC*AL*TP**2/2                     # AC-W2 gradient coefficient of lambda_x^2


def coeffs(R, sign, count=1):
    """L = L_ch + sign*count*q*R. Returns (a, g, mu)."""
    R = count*R
    return A0-sign*R*TP**2/(AL*C**2), G, -sign*R/(AL*C**2)


def omega2(R, sign, k, count=1):
    a, g, mu = coeffs(R, sign, count)
    return (g*k*k-mu)/a


# -------------------------------------------------------------------- X1
def x1_x6(R_values):
    """Legendre energy of L_ch against AC-W2's J_w^00 on plane jets; X6 ledger comparison."""
    rows, x6 = [], []
    jets = [((Q(1, 400), Q(1, 50), Q(-1, 9)), (Q(-1, 500), Q(1, 70), Q(1, 7))),
            ((Q(0), Q(1, 30), Q(0)), (Q(0), Q(0), Q(0))),
            ((Q(1, 300), Q(-1, 40), Q(2, 5)), (Q(1, 250), Q(1, 60), Q(-1, 3)))]
    for right, left in jets:
        z, dz = aw.plane(M, (1, 0, 0), (0, 1, 0), right, left)
        A, dA = aw.jets(M, z, dz)
        uw = aw.energy(aw.wave(M, A))
        lam = right[0]+left[0]
        V, B = left[1]-right[1], right[1]+left[1]
        lt, lx = V/TP, B/ELL
        H = A0*lt*lt+G*lx*lx
        need(H == uw, f"X1 Legendre energy {H} != u_w {uw}")
        q = 1-(V*V+lam*lam)/(AL*C*C)
        need(q == z.q, f"plane load reading {q} != channel q {z.q}")
        rows.append(dict(lam=str(lam), V=str(V), B=str(B), q=str(q), u_w=str(uw)))
        for R in R_values:
            a, g, mu = coeffs(R, -1)
            H_minus = a*lt*lt+g*lx*lx-mu*lam*lam+R
            ledger = q*R+PC*(1-q)+uw
            lv, lr = V*V/(AL*C*C), lam*lam/(AL*C*C)
            need(H_minus-ledger == 2*R*lv-PC*(lv+lr), "X6 closed form")
            x6.append(dict(R=str(R), H_minus_ledger=str(H_minus-ledger), lam=str(lam)))
    need(any(Q(r["H_minus_ledger"]) != 0 for r in x6), "X6: action energy equals ledger everywhere")
    return rows, x6


# ---------------------------------------------------------------- X2-X5, X7
def dispersion(R_values):
    out = {}
    ks = [Q(0), Q(1, 100), Q(1, 6), Q(1), Q(10), Q(1000)]
    for k in ks:
        need(omega2(Q(0), -1, k) == C*C*k*k and omega2(Q(0), 1, k) == C*C*k*k, "X2 AC-W2 limit")
    thr = PC*AL**2/2
    for R in R_values:
        a, g, mu = coeffs(R, -1)
        hi = g/a
        need(hi == C*C/(1+2*R/(PC*AL**2)), "X3 high-k speed")
        kstar2 = mu/g
        need(kstar2 == (2*R/PC)/(AL*ELL)**2, "X3 tachyonic band")
        grow2 = -omega2(R, -1, Q(0))
        need(grow2 == R/(TP**2*(PC*AL**2/2+R)), "X3 growth rate")
        if R > 0:
            need(omega2(R, -1, Q(0)) < 0 and (g*kstar2/4-mu) < 0 and (g*kstar2*4-mu) > 0, "X3 tachyonic band")
        ap, gp, mup = coeffs(R, 1)
        neg = ap < 0
        need(neg == (R > thr), "X4 ghost threshold")
        if neg:
            need(all(omega2(R, 1, k) < 0 for k in ks), "X4 all k unstable")
            ratio = omega2(R, 1, Q(10**6))/Q(10**12)
            need(ratio == gp/ap+(-mup/ap)/Q(10**12), "X4 |omega| ~ k")
        healthy = {s: (coeffs(R, s)[0] > 0 and -coeffs(R, s)[2] >= 0) for s in (-1, 1)}
        if R > thr:
            need(not any(healthy.values()), "X5 some sign healthy above threshold")
        a2 = coeffs(R, -1, 2)[0]
        need(g/a2 == C*C/(1+4*R/(PC*AL**2)), "X7 double count")
        out[str(R)] = dict(
            R_over_Pc=float(R/PC),
            A_minus=dict(inertia_ratio=float(a/A0), high_k_speed_over_c=float(np.sqrt(float(hi/(C*C)))),
                         tachyon_k_star_ell=float(np.sqrt(float(kstar2))*float(ELL)),
                         growth_rate_t_p=float(np.sqrt(float(grow2))*float(TP))),
            A_plus=dict(kinetic_coeff_sign=int(np.sign(float(ap))),
                        large_k_omega2_over_c2k2=float(gp/ap/(C*C)) if ap else None,
                        degenerate=ap == 0),
            healthy_sign={str(s): bool(h) for s, h in healthy.items()},
            double_count_high_k_speed_over_c=float(np.sqrt(float(g/a2/(C*C)))))
    return dict(ghost_threshold_R_over_Pc=float(thr/PC), states=out)


# -------------------------------------------------------------------- X8
def potential_class():
    """Bateman p(mu), mu = -h_t - |grad h|^2/2: coefficient of |grad h|^2 in L is -p'(mu0)/2."""
    n0, chi = Q(5, 3), Q(7, 11)
    p = lambda mu: PC+n0*mu+chi*mu*mu/2        # any smooth p with p'(0) = n0 > 0
    d = Q(1, 10**9)
    coeff = (p(-d/2)-p(Q(0)))/d                 # d L / d(|grad h|^2) at h_t = 0, exact to O(d)
    need(abs(coeff+n0/2) <= d, "Bateman sign")
    R = PC
    a_minus = R/C**2                            # A-: -q R contains +R |L|^2/c^2
    symbol = (Q(0), a_minus, a_minus, a_minus)  # h sector with A- alone: no h_tt term
    need(symbol[0] == 0 and all(x > 0 for x in symbol[1:]), "constraint symbol")
    return dict(bateman_coeff=float(coeff), A_minus_coeff=float(a_minus),
                h_symbol="(0, R/c^2, R/c^2, R/c^2): elliptic constraint, no time derivative")


# -------------------------------------------------------------------- X9
def off_reference():
    rows = []
    for s in (Q(1, 2), Q(9, 10), Q(99, 100), Q(999, 1000), Q(9999, 10000)):
        Phi = (1/(s*s)-1)/(2*AL)
        eq = PC*s*s*(1+2*AL*Phi)
        need(eq == PC, "X9 e_q = P_c on the surface")
        rows.append(dict(s=str(s), Phi=float(Phi), e_q=str(eq),
                         A_minus_growth_rate_t_p=float(np.sqrt(float(-omega2(eq, -1, Q(0))))*float(TP))))
    sig = list(inspect.signature(aw.wave).parameters)
    need("R" not in sig and sig[:2] == ["m", "x"], "AC-W2 wave current takes no material input")
    return rows


def capacity_scan():
    """SC-1 units. Largest Phi_N reachable within the shear stress cap alpha P_c and |log X^| <= 2."""
    import sc1_tangent as st
    model = st.Model("1a", "N")
    ALPHA, PCs = st.ALPHA, st.PC

    def phi_max(s):
        best = 0.
        for th in st.THETA:
            r, _ = st.cap_r(model, s, th, ALPHA*PCs)
            D = np.diag(st.lode(th))
            best = max(best, .5*(np.exp(-2*r*D).sum()-3))
        return best

    surf = lambda s: (1/s**2-1)/(2*ALPHA)
    lo, hi = .99, 1.
    need(phi_max(lo) < surf(lo) and phi_max(hi) > surf(hi), "bracket")
    for _ in range(30):
        mid = (lo+hi)/2
        lo, hi = (lo, mid) if phi_max(mid) >= surf(mid) else (mid, hi)
    pts = [dict(s=s, surface_Phi=surf(s), max_Phi_in_capacity=phi_max(s)) for s in (hi, (hi+1)/2, .9995, 1.)]
    return dict(s_min=hi, points=pts)


def main(out):
    R_values = [PC, Q(1), Q(1, 100), PC*AL**2/2, PC*AL**2/4, 2*PC]
    report = dict(prereg="SC1-EXCHANGE-PREREG.md @ 68b955f", units="c=3, rho=2, alpha=1/137, t_p=2, P_c=9",
                  host=platform.node(), numpy=np.__version__, threads=os.environ.get("OPENBLAS_NUM_THREADS"))
    report["X1_jets"], report["X6_energy"] = x1_x6([PC, Q(1)])
    report["X2_X5_X7"] = dispersion(R_values)
    report["X8"] = potential_class()
    report["X9_surface"] = off_reference()
    report["X9_capacity"] = capacity_scan()
    Path(out).write_text(json.dumps(report, indent=1, allow_nan=False)+"\n")
    print(json.dumps({k: report[k] for k in ("X2_X5_X7", "X9_surface", "X9_capacity")}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE/"sc1_exchange.json")
