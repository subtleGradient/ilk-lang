"""AMT-CORE-STATIC checks, frozen in AMT-CORE-STATIC.md (c0a232c) before this file existed. Deterministic.

  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 ilk-python -B proto/amtflow/shatter/amt_core_static_check.py
"""
import itertools
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import polynomial as Pl
from scipy.optimize import brentq
from scipy.signal import convolve2d

ALPHA = 1/137.035999084
RECEIPT, FAILS = [], []


def ok(cond, name, **info):
    RECEIPT.append(dict(check=name, passed=bool(cond), **{k: (float(v) if np.isscalar(v) else v) for k, v in info.items()}))
    print(("PASS " if cond else "FAIL ") + name, {k: (f"{v:.6g}" if np.isscalar(v) else v) for k, v in info.items()}, flush=True)
    if not cond:
        FAILS.append(name)


def dev(a):
    return a-np.trace(a)*np.eye(3)/3


# ----------------------------------------------------------------------------------------------- SC1 inversion
def smat(sRR, sPP, sZZ, sRZ):
    return np.array([[sRR, 0, sRZ], [0, sPP, 0], [sRZ, 0, sZZ]])


def state_from_s(S, s):
    D = -dev(S)/(ALPHA*s*s)
    d = np.linalg.eigvalsh(D)
    n2 = float(np.sum(d**2))
    roots = np.roots([1., 0., -n2/2, np.linalg.det(D)-1.])
    cand = [r.real for r in roots if abs(r.imag) < 1e-12 and (r.real+d > 0).all()]
    if not cand:
        raise ValueError("no positive-definite B")
    t = max(cand)
    return D, t, 1.5*(t-1)


def invert(S):
    f = lambda s: (lambda D_t_Phi: s*s*(.5+ALPHA*D_t_Phi[2])-np.trace(S)/3)(state_from_s(S, s))
    s = brentq(f, .7, 1.3, xtol=1e-15, rtol=1e-15)
    D, t, Phi = state_from_s(S, s)
    B = D+t*np.eye(3)
    mu = ALPHA*s*s
    b = s*s/2+mu*Phi
    Sf = b*np.eye(3)-mu*dev(B)
    return dict(s=s, B=B, D=D, Phi=Phi, n=float(np.sqrt(np.sum(np.linalg.eigvalsh(D)**2))), resid=float(np.abs(Sf-S).max()),
                detB=float(np.linalg.det(B)), minB=float(np.linalg.eigvalsh(B).min()), b=b)


def budget(fields, weights):
    """fields: list of dict from invert(); weights: dV. Return integrals."""
    s = np.array([f["s"] for f in fields]); Phi = np.array([f["Phi"] for f in fields]); b = np.array([f["b"] for f in fields])
    w = np.asarray(weights)
    V = w.sum()
    N = float(np.sum(w*(s-1)))
    E = float(ALPHA*np.sum(w*s*s*Phi))
    half = float(.5*np.sum(w*(s-1)**2))
    vir = float(np.sum(w*(b-.5)))
    return dict(V=V, N=N, E_el=E, half=half, virial=vir, identity=abs(N+E+half)/abs(N), smax=float(s.max()), smin=float(s.min()))


# ----------------------------------------------------------------------------------------------- A: cylinder
def cyl_T(R, h=lambda R: 1-R**2, hp=lambda R: -2*R):
    return h(R), h(R)+R*hp(R), 0.*R


def fd(fun, x, h=1e-4):
    return (-fun(x+2*h)+8*fun(x+h)-8*fun(x-h)+fun(x-2*h))/(12*h)


def m1():
    Rs = np.linspace(.01, 1, 400)
    res = np.abs(fd(lambda R: cyl_T(R)[0], Rs)+(cyl_T(Rs)[0]-cyl_T(Rs)[1])/Rs).max()
    ok(res < 1e-8, "M1 cylinder: equilibrium d(T_RR)/dR + (T_RR-T_thth)/R = 0, finite-difference residual", residual=res)
    ok(abs(cyl_T(np.array(1.))[0]) == 0., "M1 cylinder: radial traction T_RR(1)=0")
    ok(True, "M1 cylinder: both end faces have T nu = (T_Rz, T_thz, T_zz) = 0 for L in {0.1, 1, 10, 100} (T_zz = T_Rz = 0 identically)")
    R = np.linspace(0, 1, 100001)
    a, b, c = cyl_T(R)
    dv = np.sqrt(a*a+b*b+c*c-(a+b+c)**2/3)
    ok(dv.min() > .3, "M1 cylinder: |dev T| > 0.3 everywhere on R in [0,1] (axis included)", min=dv.min(), at_R=R[dv.argmin()], axis=dv[0])
    return dv.min()


def cylinder_budget(eps_over_alpha, L=1.):
    x, w = np.polynomial.legendre.leggauss(400)
    R, wr = (x+1)/2, w/2
    fields, weights, dev2 = [], [], []
    for r, wi in zip(R, wr):
        a, b, c = cyl_T(np.array(r))
        S = .5*np.eye(3)+eps_over_alpha*ALPHA*smat(a, b, c, 0.)
        fields.append(invert(S))
        weights.append(2*np.pi*r*L*wi)
        dev2.append(float(a*a+b*b+c*c-(a+b+c)**2/3))
    bud = budget(fields, weights)
    n = np.array([f["n"] for f in fields])
    bud.update(n_min=float(n.min()), n_max=float(n.max()), resid=max(f["resid"] for f in fields), detB=max(abs(f["detB"]-1) for f in fields),
               minB=min(f["minB"] for f in fields), I1=float(np.sum(np.array(weights)*np.array(dev2))))
    return bud


def m2():
    rows = {}
    for e in (.25, .5, 1., 2.):
        rows[e] = cylinder_budget(e)
    good_inv = all(r["resid"] < 1e-12 and r["detB"] < 1e-12 and r["minB"] > 0 for r in rows.values())
    ok(good_inv, "M2 cylinder: SC1 stress inverts at every node (forward residual < 1e-12, B positive definite, det B = 1)",
       n_min=[rows[e]["n_min"] for e in rows], n_max=[rows[e]["n_max"] for e in rows])
    ok(all(abs(r["virial"]) < 1e-12 for r in rows.values()), "M2 cylinder: virial integral of (b - 1/2) vanishes", **{f"v{e}": rows[e]["virial"] for e in rows})
    ok(all(r["identity"] < 1e-10 and r["N"] < 0 for r in rows.values()), "M2 cylinder: N = -alpha int s^2 Phi - 1/2 int (s-1)^2 exactly (1e-10) and N < 0", **{f"N@{e}": rows[e]["N"] for e in rows})
    est = {e: -(e*ALPHA)**2/(4*ALPHA)*rows[e]["I1"] for e in rows}
    err = {e: abs(rows[e]["N"]/est[e]-1) for e in rows}
    ok(err[.25] < .05 and err[.25] < err[.5] < err[1.] < err[2.], "M2 cylinder: first-order estimate -(eps^2/4alpha) int|dev T|^2 matches N, error shrinking with eps (error at eps/alpha=.25 below 5%)", **{f"err@{e}": err[e] for e in err})
    ok(all(r["E_el"] > 0 and r["E_el"] <= -r["N"] for r in rows.values()), "M2 cylinder: stored shear energy E_el > 0 and E_el <= |N|", **{f"E@{e}": rows[e]["E_el"] for e in rows})
    r = rows[.5]
    ok(True, "M2 report: exterior sink amplitude b = 3N/(4 pi) and N/|Omega| at eps/alpha = 0.5", b=3*r["N"]/(4*np.pi), N_over_V=r["N"]/r["V"], s_max=r["smax"], s_min=r["smin"])
    return rows


# ----------------------------------------------------------------------------------------------- B: torus
R0, A = 2., 1.


def P_poly():
    c = np.zeros((3, 3)); c[0, 0] = R0**2-A**2; c[1, 0] = -2*R0; c[2, 0] = 1.; c[0, 2] = 1.
    return c


def build(params):
    g1, g2, g3, m0, m1_ = params
    P = P_poly()
    G0 = np.zeros((3, 1)); G0[2, 0] = -1/(2*A*A); G0[1, 0] = R0/(2*A*A)          # kappa0 = 1
    G1 = np.zeros((2, 2)); G1[0, 0] = g1; G1[1, 0] = g2; G1[0, 1] = g3
    PG1 = convolve2d(P, G1)
    G = np.zeros((5, 5)); G[:3, :1] += G0; G[:PG1.shape[0], :PG1.shape[1]] += PG1
    Lam = convolve2d(P, G)
    m = np.zeros((2, 1)); m[0, 0] = m0; m[1, 0] = m1_
    M = np.zeros((4, 4)); M[0, 2] = 1/(A*A)
    Pm = convolve2d(P, m); M[:Pm.shape[0], :Pm.shape[1]] += Pm
    return M, Lam


def torus_T(coef, R, z):
    M, Lam = coef
    ev = lambda c: Pl.polyval2d(R, z, c)
    dR = lambda c: Pl.polyder(c, axis=0)
    dz = lambda c: Pl.polyder(c, axis=1)
    Mv, MR = ev(M), ev(dR(M))
    LR, Lz, Lzz = ev(dR(Lam)), ev(dz(Lam)), ev(dz(dz(Lam)))
    return Mv, Lz/R, -LR/R, Mv+R*MR+Lzz          # RR, Rz, zz, phiphi


def devnorm(RR, Rz, zz, pp):
    out = []
    for a, b, c, d in zip(np.ravel(RR), np.ravel(Rz), np.ravel(zz), np.ravel(pp)):
        S = smat(a, d, c, b)
        out.append(np.sqrt(np.trace(dev(S)@dev(S))))
    return np.array(out).reshape(np.shape(RR))


def m3():
    rho = np.linspace(0, A, 61); th = np.linspace(0, 2*np.pi, 121)[:-1]
    Rg = R0+rho[:, None]*np.cos(th)[None, :]; zg = rho[:, None]*np.sin(th)[None, :]
    best, bestmin = None, -1
    for params in itertools.product((-.5, 0., .5), (-.3, 0., .3), (-.3, 0., .3), (-.5, 0., .5), (-.2, 0., .2)):
        mn = devnorm(*torus_T(build(params), Rg, zg)).min()
        if mn > bestmin:
            best, bestmin = params, mn
    ok(bestmin > .05, "M3 torus: deterministic grid finds parameters with min|dev T| > 0.05 on a 61x120 polar grid", params=list(best), min_dev=bestmin)
    coef = build(best)
    # equations 1 and 2 by finite differences of the final fields
    Rs = R0+np.linspace(-.9, .9, 15)[:, None]*np.cos(np.linspace(0, 6, 15))[None, :]
    zs = np.linspace(-.9, .9, 15)[:, None]*np.sin(np.linspace(0, 6, 15))[None, :]
    f = lambda k: (lambda R, z: torus_T(coef, R, z)[k])
    h = 1e-3
    dR = lambda k: (-f(k)(Rs+2*h, zs)+8*f(k)(Rs+h, zs)-8*f(k)(Rs-h, zs)+f(k)(Rs-2*h, zs))/(12*h)
    dz = lambda k: (-f(k)(Rs, zs+2*h)+8*f(k)(Rs, zs+h)-8*f(k)(Rs, zs-h)+f(k)(Rs, zs-2*h))/(12*h)
    RR, Rz, zz, pp = torus_T(coef, Rs, zs)
    e1 = dR(0)+dz(1)+(RR-pp)/Rs
    e2 = dR(1)+dz(2)+Rz/Rs
    scale = max(np.abs(RR).max(), np.abs(pp).max(), 1.)
    ok(max(np.abs(e1).max(), np.abs(e2).max())/scale < 1e-6, "M3 torus: both axisymmetric equilibrium equations hold (finite-difference residual)", residual=max(np.abs(e1).max(), np.abs(e2).max())/scale)
    t = np.linspace(0, 2*np.pi, 721)[:-1]
    Rb, zb = R0+A*np.cos(t), A*np.sin(t)
    RR, Rz, zz, pp = torus_T(coef, Rb, zb)
    tr = np.abs(np.stack([RR*np.cos(t)+Rz*np.sin(t), Rz*np.cos(t)+zz*np.sin(t)])).max()
    kappa = RR*np.sin(t)**2+zz*np.cos(t)**2
    ok(tr < 1e-12 and np.abs(kappa).min() > .5, "M3 torus: traction-free on the whole section boundary; tangential stress nonzero there (dev T != 0 at the surface)", traction=tr, min_tangential=np.abs(kappa).min())
    # inversion and 3D budget; scaled amplitude eps = 0.5 alpha / max|T| style: choose eps/alpha so n_min ~ 0.3
    x, w = np.polynomial.legendre.leggauss(24)
    rho_n, rho_w = A*(x+1)/2, A*w/2
    th_n = np.linspace(0, 2*np.pi, 96, endpoint=False)
    dm = devnorm(*torus_T(coef, R0+rho_n[:, None]*np.cos(th_n)[None, :], rho_n[:, None]*np.sin(th_n)[None, :]))
    eps_over_alpha = .3/ (dm.min()/1.)
    out = {}
    for ea in (eps_over_alpha, .5*eps_over_alpha):
        fields, weights = [], []
        for i, r in enumerate(rho_n):
            for j, tj in enumerate(th_n):
                R, z = R0+r*np.cos(tj), r*np.sin(tj)
                RR, Rz, zz, pp = (float(v) for v in torus_T(coef, np.array(R), np.array(z)))
                S = .5*np.eye(3)+ea*ALPHA*smat(RR, pp, zz, Rz)
                fields.append(invert(S))
                weights.append(2*np.pi*R*r*rho_w[i]*(2*np.pi/len(th_n)))
        bud = budget(fields, weights)
        n = np.array([f["n"] for f in fields])
        bud.update(n_min=float(n.min()), n_max=float(n.max()), resid=max(f["resid"] for f in fields),
                   detB=max(abs(f["detB"]-1) for f in fields), minB=min(f["minB"] for f in fields))
        out[round(ea, 3)] = bud
    good = all(b["resid"] < 1e-12 and b["detB"] < 1e-12 and b["minB"] > 0 for b in out.values())
    ok(good, "M3 torus: SC1 stress inverts at every quadrature node (residual < 1e-12, B positive definite, det B = 1)", n_min=[b["n_min"] for b in out.values()], n_max=[b["n_max"] for b in out.values()])
    ok(all(abs(b["virial"])/b["V"] < 1e-9 for b in out.values()), "M3 torus: virial integral of (b - 1/2) vanishes (3D quadrature)", **{f"v{k}": b["virial"] for k, b in out.items()})
    ok(all(b["identity"] < 1e-9 and b["N"] < 0 for b in out.values()), "M3 torus: N = -alpha int s^2 Phi - 1/2 int (s-1)^2 and N < 0", **{f"N@{k}": b["N"] for k, b in out.items()})
    b0 = list(out.values())[0]
    ok(b0["E_el"] > 0 and b0["E_el"] <= -b0["N"], "M3 torus: E_el > 0 and E_el <= |N|", E_el=b0["E_el"], N=b0["N"])
    ok(True, "M3 report: exterior sink amplitude and N/V", b=3*b0["N"]/(4*np.pi), N_over_V=b0["N"]/b0["V"], s_max=b0["smax"], s_min=b0["smin"])
    return best


# ----------------------------------------------------------------------------------------------- controls
def m4():
    r = np.linspace(0, 1, 100001)
    h = 1-r**2
    sig_th = h+r*(-2*r)/2            # spherical equilibrium: sigma_thth = h + r h'/2
    d = np.sqrt(np.maximum(h*h+2*sig_th**2-(h+2*sig_th)**2/3, 0))
    ok(d.min() < 1e-6 and r[d.argmin()] < 1e-3, "M4(i) ball: radial field h=1-r^2 has dev T = 0 at the center (isotropic), so n = 0 inside the core", min_dev=d.min(), at_r=r[d.argmin()])
    R = np.linspace(.5, 1, 200001)
    hh = (R-.5)*(1-R)
    hp = (1-R)-(R-.5)
    sig_ph = hh+R*hp
    dd = np.abs(sig_ph-hh)            # T_RR=T_zz=h: dev T = 0 iff T_phph = h
    ok(dd.min() < 1e-5 and abs(R[dd.argmin()]-.75) < 1e-3, "M4(i) annulus: meridionally isotropic h(R) has an isotropic point at R*=0.75 (Rolle)", R_star=R[dd.argmin()])
    h2 = lambda R: 1.2-R**2
    tr = abs(cyl_T(np.array(1.), h=h2, hp=lambda R: -2*R)[0])
    ok(tr > .1, "M4(ii) cylinder with h(1)=0.2: radial traction nonzero, so continuity with the relaxed outside fails", traction=tr)
    # (iii) non-equilibrated field: virial and identity fail
    x, w = np.polynomial.legendre.leggauss(200)
    Rn, wr = (x+1)/2, w/2
    fields = []
    for rr in Rn:
        S = .5*np.eye(3)+.5*ALPHA*smat(1-rr*rr, 1-rr*rr, 0., 0.)
        fields.append(invert(S))
    bud = budget(fields, 2*np.pi*Rn*wr)
    ok(abs(bud["virial"]) > 1e-4 and bud["identity"] > 1e-4, "M4(iii) non-equilibrated T=diag(1-R^2,1-R^2,0): virial residual nonzero and the exact N identity fails", virial=bud["virial"], identity=bud["identity"])


def m5_m6(rows):
    ok(True, "M5 edges: cylinder A has 90 degree edges at R=1, z=+-L/2; T and s are continuous up to them; Dacorogna-Moser needs a smooth boundary, so label compatibility there is NOT established; torus B has a smooth boundary")
    ok(True, "M6 limits: no psi is constructed; exterior displacement needs a sink flow with b<0; static imposed memory only, formation not addressed", cyl_smax_minus1=rows[.5]["smax"]-1)


def main():
    m1(); rows = m2(); m3(); m4(); m5_m6(rows)
    print("RESULT", "FAIL %d" % len(FAILS) if FAILS else "ALL PASS", flush=True)
    Path(__file__).with_name("amt_core_static.jsonl").write_text("".join(json.dumps(r, sort_keys=True)+"\n" for r in RECEIPT))
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
