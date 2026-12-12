"""Signed support audit for an empty cavity; derivations, predictions and pass marks in COLLAPSE-SUPPORT.md.

Quadrature, root finding and small ODEs only; no field solver, no time stepping of a medium.
Every quantity is computed at two tolerances and the spread is reported. Nothing is floored,
clipped or offset (AGENTS.md); a root that is not bracketed is reported as unresolved.

Units: rho_0 = c = 1, so P_c = 1/2, and G = mu_s = alpha*K = alpha as in COLLAPSE-LOCK.md.
Tensile-positive Cauchy stress sigma; compressive-positive momentum flux Pi = rho u u - sigma.
Sections (keys of the JSON written to stdout):
  A identities  exact shape-general radial-impulse and virial identities on two static fields
  B hold        neo-Hookean static hold of a remembered cavity, 2D and 3D
  C creep       Maxwell (finite-strain renewal) creep of that hold, 3D
  D bounds      channel capacities, inertia needed by a speed limit, compliance amplification
  E normal      sign of shear-induced and breathing-rectified deviatoric support
  F breathing   ring-down of the breathing mode for a wall-localized support stiffness k
  G shape       quadrupole stability of a field-supported (equipotential) empty cavity
"""
import cmath
import json
import math

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import hankel1

ALPHA = 1/137.035999084
PC = 0.5
G = ALPHA
VS = math.sqrt(ALPHA)
TOLS = (1e-9, 1e-12)


def spread(a, b):
    return abs(a - b)


# ============================================================ A. identities
# dJ/dt = S(B) - <Pi_rr>(B) - Sigma_gamma, J = int_0^B <g_r> dr, fields extended by zero in the cavity,
# S(B) = int_0^B <tr_t Pi - (d-1) Pi_rr> dr/r, Sigma_gamma = (gamma/omega_d) oint kappa (n.e_r) r^(1-d) dA.
# Static fields: every term but dJ/dt is evaluated independently; the residual must vanish for any B.

def lame_offcenter(delta, gam, B, tol, a=1.0, P=PC):
    """2D: traction-free (plus surface tension) circular hole, centre of averaging displaced by delta."""
    bc = a*a*(P + gam/a)                      # sigma = -P I + (bc/rho^2)(e_rho e_rho - e_th e_th)

    def phi_range(r):
        if r <= a - delta:
            return None
        if r >= a + delta:
            return (0.0, math.pi)
        cstar = (a*a - r*r - delta*delta)/(2*r*delta)
        return (0.0, math.acos(cstar))       # |X|^2 = r^2 + 2 r delta cos(phi) + delta^2 > a^2

    def cos2psi(r, ph):
        x, y = delta + r*math.cos(ph), r*math.sin(ph)
        rho2 = x*x + y*y
        cpsi = (x*math.cos(ph) + y*math.sin(ph))/math.sqrt(rho2)
        return 2*cpsi*cpsi - 1, rho2

    def shell(r, f):
        lim = phi_range(r)
        if lim is None:
            return 0.0
        v, _ = quad(lambda ph: f(r, ph), *lim, epsabs=tol, epsrel=tol, limit=200)
        return 2*v/(2*math.pi)                # symmetric in phi

    def aniso(r, ph):                         # Pi_tt - Pi_rr = sigma_rr - sigma_tt
        c2, rho2 = cos2psi(r, ph)
        return 2*bc/rho2*c2

    def pirr(r, ph):
        c2, rho2 = cos2psi(r, ph)
        return P - bc/rho2*c2

    pts = [a - delta, a + delta]
    S = 0.0
    edges = [a - delta] + [p for p in pts[1:] if p < B] + [B]
    for lo, hi in zip(edges[:-1], edges[1:]):
        v, _ = quad(lambda r: shell(r, aniso)/r, lo, hi, epsabs=tol, epsrel=tol, limit=200)
        S += v
    load = shell(B, pirr)
    # surface term over the part of the wall inside the ball r < B: |X - O|^2 < B^2
    cw = (a*a + delta*delta - B*B)/(2*a*delta)
    thmax = math.pi if cw <= -1 else (0.0 if cw >= 1 else math.acos(cw))
    sig, _ = quad(lambda th: (a - delta*math.cos(th))/(a*a - 2*a*delta*math.cos(th) + delta*delta),
                  0, thmax, epsabs=tol, epsrel=tol, limit=200)
    sig *= 2*gam/(2*math.pi)
    out = {"S": S, "load": load, "Sigma_gamma": sig, "impulse_residual": S - load - sig}
    if B > a + delta:
        # virial about the averaging centre (outer circle wholly in medium):
        # 0 = int tr(Pi - P I) dV - d P V_cav - (d-1) gamma A - M_B, and tr(Pi - P I) = 0 here
        mom, _ = quad(lambda ph: (pirr(B, ph) - P)*B*B, 0, 2*math.pi, epsabs=tol, epsrel=tol, limit=200)
        out["outer_moment"] = mom
        out["virial_residual"] = 0.0 - 2*P*math.pi*a*a - gam*2*math.pi*a - mom
    return out


def tube_offaxis(delta, B, tol, a=1.0):
    """3D spherical shells about a point inside a straight hollow irrotational vortex tube.

    Tube axis parallel to z through (-delta, 0); wall swirl u_w = c so p(wall) = 0 (incompressible, rho=1).
    """
    uw2 = 2*PC

    def s2(r, th, ph):
        st = math.sin(th)
        return r*r*st*st + 2*r*delta*st*math.cos(ph) + delta*delta

    def phmax(r, th):
        st = math.sin(th)
        if st == 0.0:
            return None
        cstar = (a*a - delta*delta - r*r*st*st)/(2*r*delta*st)
        if cstar >= 1:
            return None
        if cstar <= -1:
            return math.pi
        return math.acos(cstar)

    def fields(r, th, ph):
        q = s2(r, th, ph)
        u2 = uw2*a*a/q
        ur = math.sqrt(uw2)*a*delta*math.sin(th)*math.sin(ph)/q
        p = PC - 0.5*u2
        return u2, ur, p

    def shell_avg(r, f):
        def th_int(th):
            pm = phmax(r, th)
            if pm is None:
                return 0.0
            v, _ = quad(lambda ph: f(*fields(r, th, ph)), 0, pm, epsabs=tol, epsrel=tol, limit=200)
            return 2*v*math.sin(th)
        brk = [math.asin(x/r) for x in (a - delta, a + delta) if x < r]
        edges = [0.0] + brk + [math.pi/2]
        tot = 0.0
        for lo, hi in zip(edges[:-1], edges[1:]):
            v, _ = quad(th_int, lo, hi, epsabs=tol, epsrel=tol, limit=200)
            tot += v
        return 2*tot/(4*math.pi)               # theta symmetric about pi/2

    supp = lambda u2, ur, p: u2 - 3*ur*ur     # tr_t Pi - 2 Pi_rr; pressure cancels exactly
    edges = [a - delta] + [x for x in (a + delta,) if x < B] + [B]
    S = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        v, _ = quad(lambda r: shell_avg(r, supp)/r, lo, hi, epsabs=tol, epsrel=tol, limit=100)
        S += v
    load = shell_avg(B, lambda u2, ur, p: ur*ur + p)
    return {"S": S, "load": load, "impulse_residual": S - load}


def tube_centered_closed_form():
    """Centered straight tube on spheres: S(inf) = rho u_w^2 int_1^inf arccosh(x)/x^3 dx = rho u_w^2/2 = P_c."""
    rows = []
    for t in TOLS:
        v, _ = quad(lambda x: math.acosh(x)/x**3, 1, math.inf, epsabs=t, epsrel=t, limit=400)
        rows.append(v)
    return {"integral": rows, "expected": 0.5, "spread": spread(*rows)}


# ============================================================ B. neo-Hookean hold
def stretches(t, lam, d):
    """Radial and hoop stretch at t = ln(r/R); reference r_ref^d = r^d - R^d + a^d, lam = a/R.

    With z = (lam^d - 1) e^(-d t): hoop = (1+z)^(-1/d), radial = (1+z)^((d-1)/d). Exact; no overflow.
    """
    z = (lam**d - 1)*math.exp(-d*t)
    l1 = math.log1p(z)
    return math.exp((d - 1)/d*l1), math.exp(-l1/d)


def anisotropy(t, lam, d):
    """(sigma_rr - sigma_tt)/G = radial^2 - hoop^2 = (1+z)^(-2/d) expm1(2 log1p z); > 0 is hoop compression."""
    z = (lam**d - 1)*math.exp(-d*t)
    l1 = math.log1p(z)
    return math.exp(-2*l1/d)*math.expm1(2*l1)


def support(lam, d, tol):
    """Static support per G: (d-1) int (sigma_rr - sigma_tt) dr/r with sigma_rr(R) = 0."""
    v, e = quad(lambda t: anisotropy(t, lam, d), 0.0, math.inf,
                epsabs=tol, epsrel=tol, limit=400)
    return (d - 1)*v, (d - 1)*e


def hold(d, tol):
    f = lambda lam: G*support(lam, d, tol)[0] - PC
    hi = 2.0
    while f(hi) < 0:
        hi *= 2
        if hi > 1e4:
            return None
    return brentq(f, 1.0, hi, xtol=1e-14, rtol=8.9e-16)


def log_stiffness(lam, d, tol, h=1e-4):
    """k = -dln S/dln R at fixed reference a (instantaneous elastic)."""
    up = G*support(lam*math.exp(-h), d, tol)[0]     # R larger
    dn = G*support(lam*math.exp(h), d, tol)[0]      # R smaller
    return -(up - dn)/(2*h)/(G*support(lam, d, tol)[0])


def radial_stress(x, lam, d, tol):
    v, _ = quad(lambda t: -anisotropy(t, lam, d), 0.0, math.log(x),
                epsabs=tol, epsrel=tol, limit=400)
    return (d - 1)*v


def outer_moment(lam, d, tol, cuts=(8.0, 32.0, 128.0)):
    """(sigma_rr(B)+P_c) B^d / P_c per solid-angle measure (R=1): the outer-moment fraction f_M."""
    rows = [{"B_over_R": b, "f_M": (G*radial_stress(b, lam, d, tol) + PC)*b**d/PC} for b in cuts]
    pred = 2*(d - 1)*G*(lam**d - 1)/d/PC
    return {"rows": rows, "predicted_limit": pred}


def section_b():
    out = {}
    lam3 = None
    for d in (2, 3):
        lams = [hold(d, t) for t in TOLS]
        if any(l is None for l in lams):
            out[f"{d}d"] = "unresolved: no root below lam=1e4"
            continue
        lam = lams[-1]
        rad, hoop = stretches(0.0, lam, d)
        dev = G*anisotropy(0.0, lam, d)
        out[f"{d}d"] = {
            "lam_a_over_R": lams, "R_over_a": [1/l for l in lams], "spread_R_over_a": spread(1/lams[0], 1/lams[1]),
            "wall_radial_stretch": rad, "wall_hoop_stretch": hoop,
            "wall_principal_difference_over_Pc": dev/PC,
            "wall_principal_difference_over_tresca_capacity_2alphaPc": dev/(2*ALPHA*PC),
            "k_instantaneous": [log_stiffness(lam, d, t) for t in TOLS],
            "outer_moment": outer_moment(lam, d, TOLS[-1]),
        }
        if d == 3:
            lam3 = lam
            out["3d"]["closed_form_check"] = {
                "closed": (lam**4 + 4*lam - 5)/2, "quad": [support(lam, 3, t)[0] for t in TOLS]}
            out["3d"]["k_closed"] = 2*G*(lam**4 + lam)/PC
    return out, lam3


# ============================================================ C. Maxwell creep (3D)
def section_c(lam):
    """Renewal model of COLLAPSE-LOCK at constant load: P_el = G(M4 + 4 M1 - 5)/2 held at P_c.

    dM_j/dt = (1 - M_j)/tau - j v M_j, v = dlnR/dt. Holding P_el = P_c fixes v = -K/(4 tau (M4 + M1)),
    K = 2 P_c/G. Steady creep u = v tau solves 1/(1+4u) + 4/(1+u) - 5 = K.
    """
    K = 2*PC/G
    f = lambda u: 1/(1 + 4*u) + 4/(1 + u) - 5 - K
    u_star = brentq(f, -0.25 + 1e-15, 0.0, xtol=1e-16, rtol=8.9e-16)

    def rhs(t, y):
        m1, m4, _ = y
        v = -K/(4*(m4 + m1))
        return [(1 - m1) - v*m1, (1 - m4) - 4*v*m4, v]

    runs = []
    for rtol in (1e-9, 1e-12):
        sol = solve_ivp(rhs, (0, 20), [lam, lam**4, 0.0], method="DOP853", rtol=rtol, atol=rtol*1e-2,
                        dense_output=True)
        rows = []
        for t in (0, 0.5, 1, 3, 10, 20):
            m1, m4, lnr = sol.sol(t)
            rows.append({"t_over_tau": t, "v_tau": -K/(4*(m4 + m1)), "lnR_minus_lnR0": lnr,
                         "constraint_drift": m4 + 4*m1 - 5 - K, "jensen_M4_minus_M1^4": m4 - m1**4,
                         "k_instantaneous": 2*G*(m4 + m1)/PC})
        runs.append(rows)
    return {"K_2Pc_over_G": K, "steady_v_tau": u_star, "steady_M4": 1/(1 + 4*u_star),
            "steady_M1": 1/(1 + u_star), "steady_k_instantaneous": 2*G*(1/(1 + 4*u_star) + 1/(1 + u_star))/PC,
            "trajectory_rtol_1e-9": runs[0], "trajectory_rtol_1e-12": runs[1],
            "max_spread_lnR": max(spread(a["lnR_minus_lnR0"], b["lnR_minus_lnR0"]) for a, b in zip(*runs))}


# ============================================================ D. bounds
def section_d():
    out = {}
    L = {"B/r_in=e": 1.0, "B/r_in=10": math.log(10), "B/r_in=100": math.log(100)}
    # convective (coherent + fluctuating tangential) support with momentum g = Gamma rho_0 u, |u| <= v
    out["convective_fraction_le_2Gamma(v/c)^2 ln(B/r_in)"] = {
        k: {"v=v_s,Gamma=1": 2*ALPHA*l, "v=c,Gamma=1": 2*l} for k, l in L.items()}
    out["Gamma_needed_at_v_s"] = {k: 1/(2*ALPHA*l) for k, l in L.items()}
    out["ln_B_over_r_in_for_full_at_v_s_Gamma1"] = 1/(2*ALPHA)
    # deviatoric support <= (d-1) max|sigma_1 - sigma_3| ln(B/r_in); Tresca |.| <= 2 kY alpha P_c
    out["deviatoric_ln_B_over_r_in_for_full"] = {
        f"{d}d,kY={ky}": 1/(2*(d - 1)*ky*ALPHA) for d in (2, 3) for ky in (1, 2)}
    # kinetic virial: Gamma rho_0 v^2 V_sheath >= d P_c V_cav when pressure only depletes and M_B -> 0
    out["kinetic_virial_Vsheath_over_Vcav_at_v_s"] = {f"{d}d": d/(2*ALPHA) for d in (2, 3)}
    # inertia-only persistence: |J| <= Gamma rho_0 v (B - r_in); dJ/dt <= S_max - P_c
    out["inertial_hold_time_over_r_in/c"] = {
        f"B/r_in={b}": 2*VS*(b - 1)/(PC - 2*ALPHA*math.log(b)*PC) for b in (10, 100)}
    # CM compliance: depletion rho u^2/(2 alpha) vs ordinary radial balance rho u^2/2 (irrotational)
    out["compliance_amplification"] = 1/ALPHA
    out["compliance_needed_hoop_compressive_difference_at_wall_over_Pc"] = (1/ALPHA - 1)*VS**2/PC
    out["same_over_tresca_capacity_2alphaPc"] = (1/ALPHA - 1)*VS**2/(2*ALPHA*PC)
    # conserved-circulation hollow vortex (2D, incompressible): rho Gamma^2/(8 pi^2 R^2) = P_c at u_w = c
    out["centrifugal_arrest_wall_swirl_over_c"] = math.sqrt(2*PC)
    out["centrifugal_arrest_wall_swirl_over_v_s"] = math.sqrt(2*PC)/VS
    return out


# ============================================================ E. normal stresses
def gs_rhs(L, a, lam, G0):
    """Gordon-Schowalter Maxwell: tau + lam [tau' - L tau - tau L^T + (1-a)(D tau + tau D)] = 2 G0 lam D.

    a = 1 upper-convected, a = 0 corotational, a = -1 lower-convected.
    """
    D = 0.5*(L + L.T)

    def f(t, y):
        tau = y.reshape(3, 3)
        dt = -tau/lam + L @ tau + tau @ L.T - (1 - a)*(D @ tau + tau @ D) + 2*G0*D
        return dt.ravel()
    return f


def steady_shear(a, wi, rtol):
    lam, G0 = 1.0, 1.0
    L = np.zeros((3, 3))
    L[0, 1] = wi/lam                        # u_x = gdot y: x flow, y gradient, z vorticity
    f = gs_rhs(L, a, lam, G0)
    sol = solve_ivp(f, (0, 60*lam), np.zeros(9), method="DOP853", rtol=rtol, atol=rtol*1e-3)
    tau = sol.y[:, -1].reshape(3, 3)
    n1, n2 = tau[0, 0] - tau[1, 1], tau[1, 1] - tau[2, 2]
    n1c = 2*G0*wi**2/(1 + (1 - a*a)*wi**2)
    return {"N1": n1, "N2": n2, "N1_closed": n1c, "N2_closed": -(1 - a)/2*n1c,
            "support_2d_cyl=-N1": -n1, "support_3d_equator=-N1+N2": -n1 + n2}


def breathing_rectification(a, De, eps0, rtol):
    """Cycle-mean of 3 sigma'_rr = 2(tau_rr - tau_tt) under L = edot cos(wt) diag(1,-1/2,-1/2)."""
    lam, G0 = 1.0, 1.0
    w = De/lam
    e0 = eps0*w

    def f(t, y):
        txx, ttt = y
        ed = e0*math.cos(w*t)
        return [-txx/lam + 2*a*ed*txx + 2*G0*ed, -ttt/lam - a*ed*ttt - G0*ed]
    T = 2*math.pi/w
    n_trans = math.ceil(40*lam/T)
    t0, t1 = n_trans*T, (n_trans + 4)*T
    sol = solve_ivp(f, (0, t1), [0.0, 0.0], method="DOP853", rtol=rtol, atol=rtol*eps0**2*1e-3,
                    dense_output=True)
    # the integrand comes from dense ODE output (relative accuracy ~rtol); ask quad for no more than that
    m, _ = quad(lambda t: 2*(sol.sol(t)[0] - sol.sol(t)[1]), t0, t1, limit=400, epsabs=1e-12, epsrel=1e-8)
    m /= (t1 - t0)
    pred = 3*a*G0*De**2*eps0**2/(1 + De**2)
    return {"mean_support_density": m, "second_order_prediction": pred}


def section_e():
    out = {"steady_shear": {}, "breathing": {}}
    for a in (1.0, 0.5, 0.0, -0.5, -1.0):
        for wi in (0.3, 1.0, 3.0):
            r = [steady_shear(a, wi, t) for t in (1e-8, 1e-11)]
            r[1]["spread_N1"] = spread(r[0]["N1"], r[1]["N1"])
            out["steady_shear"][f"a={a},Wi={wi}"] = r[1]
    # hyperelastic simple shear, amount k: sigma = -p I + 2 C1 B - 2 C2 B^-1 (p drops out of N1, N2);
    # universal relation N1 = k sigma_xy
    out["hyperelastic"] = {}
    for name, c1, c2 in (("neoHookean(2C1=1)", 0.5, 0.0), ("MooneyRivlin(2C1=1,2C2=0.5)", 0.5, 0.25)):
        for k in (0.3, 1.0, 3.0):
            F = np.array([[1, k, 0], [0, 1, 0], [0, 0, 1.0]])
            B = F @ F.T
            s = 2*c1*B - 2*c2*np.linalg.inv(B)
            n1, n2 = s[0, 0] - s[1, 1], s[1, 1] - s[2, 2]
            out["hyperelastic"][f"{name},k={k}"] = {
                "N1": n1, "N2": n2, "universal_N1_minus_k_sxy": n1 - k*s[0, 1],
                "support_2d=-N1": -n1, "support_3d=-N1+N2": -n1 + n2}
    for a in (1.0, 0.0, -1.0):
        for De in (0.3, 1.0, 3.0, 10.0):
            r = [breathing_rectification(a, De, 0.02, t) for t in (1e-9, 1e-12)]
            r[1]["spread"] = spread(r[0]["mean_support_density"], r[1]["mean_support_density"])
            out["breathing"][f"a={a},De={De}"] = r[1]
    out["breathing_shell_bound_S_rect_over_Pc_le"] = "a*alpha*eps_rr(R)^2*De^2/(1+De^2) <= 4 alpha (dR/R)^2"
    out["breathing_full_support_needs_dR_over_R"] = 1/(2*math.sqrt(ALPHA))
    return out


# ============================================================ F. breathing ring-down
def root3(kappa):
    z = (-1j*kappa + cmath.sqrt(4*kappa - kappa*kappa))/2
    return z


def root2(kappa, z0):
    z = complex(z0)
    for _ in range(100):
        h0, h1 = hankel1(0, z), hankel1(1, z)
        f = z*h0 - kappa*h1
        fp = h0 - z*h1 - kappa*(h0 - h1/z)
        dz = f/fp
        z -= dz
        if abs(dz) < 1e-15*abs(z):
            return z, abs(z*hankel1(0, z) - kappa*hankel1(1, z))
    return None, None


def section_f(k_list):
    out = {}
    for name, k in k_list.items():
        for cs in (1.0, 1.19):
            kappa = (k/2)/cs**2                 # K'/(rho c_s^2), K' = k P_c
            z3 = root3(kappa)
            row = {"k": k, "c_s_over_c": cs, "kappa": kappa,
                   "3d_z": [z3.real, z3.imag], "3d_zeta": -z3.imag/abs(z3), "3d_zeta_formula": math.sqrt(k/8)/cs,
                   "3d_amplitude_ratio_per_period": math.exp(-2*math.pi*(-z3.imag)/z3.real) if z3.real > 0 else 0.0}
            zs = []
            for guess in (z3, complex(z3.real*0.7, z3.imag*1.3)):
                z2, res = root2(kappa, guess)
                zs.append((z2, res))
            if zs[0][0] is None or zs[1][0] is None or abs(zs[0][0] - zs[1][0]) > 1e-10:
                row["2d"] = "unresolved: Newton roots disagree or failed"
            else:
                z2 = zs[0][0]
                row["2d_z"] = [z2.real, z2.imag]
                row["2d_zeta_eff"] = -z2.imag/abs(z2)
                row["2d_amplitude_ratio_per_period"] = math.exp(-2*math.pi*(-z2.imag)/z2.real)
                row["2d_residual"] = zs[0][1]
            out[f"{name},c_s={cs}c"] = row
    return out


# ============================================================ G. quadrupole stability of a field-supported cavity
def spheroid(q):
    """Fixed volume 4pi/3 (R=1); q = polar/equatorial semi-axis. Returns capacitance (HL units) and area."""
    a, b = q**(2/3), q**(-1/3)
    if q > 1:
        e = math.sqrt(1 - b*b/(a*a))
        C = 4*math.pi*math.sqrt(a*a - b*b)/math.acosh(a/b)
        A = 2*math.pi*b*b*(1 + a/(b*e)*math.asin(e))
    elif q < 1:
        e = math.sqrt(1 - a*a/(b*b))
        C = 4*math.pi*math.sqrt(b*b - a*a)/math.acos(a/b)
        A = 2*math.pi*b*b*(1 + (1 - e*e)/e*math.atanh(e))
    else:
        C, A = 4*math.pi, 4*math.pi
    return C, A


def section_g():
    out = {}
    for gr in (0.0, 0.5, 2.0):                     # gamma/(P_c R)
        gam = gr*PC
        Q2 = 32*math.pi**2*(PC + 2*gam)            # radial balance of the sphere, R = 1
        C0, A0 = spheroid(1.0)
        rows = []
        for q in (0.9, 0.97, 0.99, 1.01, 1.03, 1.1):
            C, A = spheroid(q)
            dE = Q2/2*(1/C - 1/C0) + gam*(A - A0)
            pred = -(16*math.pi/45)*PC*(q - 1)**2      # Rayleigh l=2 bracket at fixed volume, eps = 2(q-1)/3
            rows.append({"q": q, "dE": dE, "rayleigh_l2_prediction": pred, "ratio": dE/pred})
        out[f"gamma/(PcR)={gr}"] = rows
    return out


def main():
    rep = {"units": "rho_0=c=1, P_c=1/2, G=alpha", "alpha": ALPHA, "tolerances": TOLS}

    a = {}
    for delta, gam in ((0.4, 0.0), (0.4, 0.1), (0.8, 0.1)):
        rows = []
        for B in (1.5, 3.0, 10.0):
            r = [lame_offcenter(delta, gam, B, t) for t in TOLS]
            r[1]["spread_S"] = spread(r[0]["S"], r[1]["S"])
            rows.append({"B": B, **r[1]})
        a[f"lame2d,delta={delta},gamma={gam}"] = rows
    rows = []
    for B in (1.2, 2.0, 6.0):
        r = [tube_offaxis(0.3, B, t) for t in (1e-8, 1e-10)]
        r[1]["spread_S"] = spread(r[0]["S"], r[1]["S"])
        rows.append({"B": B, **r[1]})
    a["tube3d,delta=0.3"] = rows
    a["tube3d_centered_closed_form"] = tube_centered_closed_form()
    rep["A_identities"] = a

    b, lam3 = section_b()
    rep["B_hold"] = b
    c = section_c(lam3)
    rep["C_creep"] = c
    rep["D_bounds"] = section_d()
    rep["E_normal"] = section_e()
    k3 = b["3d"]["k_instantaneous"][-1]
    rep["F_breathing"] = section_f({"k=1": 1.0, "k=2": 2.0, "neoHookean3d": k3, "k=4": 4.0,
                                    "creep_steady": c["steady_k_instantaneous"]})
    rep["G_shape"] = section_g()
    print(json.dumps(rep, indent=1, default=lambda z: [z.real, z.imag] if isinstance(z, complex) else str(z)))


if __name__ == "__main__":
    main()
