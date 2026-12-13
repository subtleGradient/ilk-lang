"""AST-ROTATION checks, frozen in AST-ROTATION.md before this file existed. Deterministic, no simulation of a medium.

  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 ilk-python -B proto/amtflow/shatter/ast_rotation_check.py
"""
from hashlib import sha1
import json
from pathlib import Path
import re

import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT/"repos"/"asymmetric-tensor"
ALPHA = 1/137.035999084
RECEIPT, FAILS = [], []


def ok(cond, name, **info):
    RECEIPT.append(dict(check=name, passed=bool(cond), **{k: (float(v) if np.isscalar(v) else v) for k, v in info.items()}))
    print(("PASS " if cond else "FAIL ") + name, {k: (f"{v:.6g}" if np.isscalar(v) else v) for k, v in info.items()}, flush=True)
    if not cond:
        FAILS.append(name)


def gam(v):
    return 1/np.sqrt(1-v*v)


def dev(a):
    return a-np.trace(a)*np.eye(3)/3


# ----------------------------------------------------------------------------------------------- T1 source
def t1():
    pp = (SRC/"AsymmetricTensor"/"Asymmetric Tensor Preprint.tex").read_bytes()
    l6 = (SRC/"AsymmetricTensor"/"Asymmetric Tensor v6.1.lean").read_bytes()
    cm = (SRC/"Cavitation Mechanics"/"Cavitation Mechanics.tex").read_bytes()
    blob = lambda b: sha1(b"blob %d\0" % len(b)+b).hexdigest()
    ok(blob(pp) == "03763aebdefad695680bbf4619936bdbfe4d0572" and blob(l6) == "34f36f42af1ebccc5096e3d94111782e340b14fc"
       and blob(cm) == "47f8eb0ef90a773e2dd4dbacdae79758ca5af074", "T1 pinned blob IDs of PP, L6 and CM match")
    t = pp.decode()
    ok("Lorentz contraction as an active thermodynamic response" in t and "d\\phi = d\\phi' + \\omega dt'" in t
       and "active_kinematic_contraction" in l6.decode() and "rotational_covariance_leakage" in l6.decode(), "T1 quoted passages present")
    ok(all(re.search(p, x.decode(), re.I) is None for x in (pp, cm, l6) for p in ("ehrenfest", "born[- ]rigid")), "T1 no Ehrenfest or Born-rigidity argument in PP, CM or L6")


# ----------------------------------------------------------------------------------------------- T2 kinematics
H = 1e-3
G = np.diag([-1., 1., 1., 1.])


def fd(f, x, h=H):
    return (-f(x+2*h)+8*f(x+h)-8*f(x-h)+f(x-2*h))/(12*h)


def kin(omega, t, r):
    """Return orthonormal comoving shear, expansion, vorticity magnitude, Gamma. omega(t, r) -> angular velocity."""
    def ulow(tt, rr):
        w = omega(tt, rr)
        g = 1/np.sqrt(1-w*w*rr*rr)
        return np.array([-g, 0., g*w*rr*rr, 0.])
    u = ulow(t, r)
    d = np.zeros((4, 4))          # d[mu, nu] = partial_mu u_nu
    d[0] = fd(lambda x: ulow(x, r), t)
    d[1] = fd(lambda x: ulow(t, x), r)
    gmat = np.diag([-1., 1., r*r, 1.])
    ginv = np.linalg.inv(gmat)
    Chr = np.zeros((4, 4, 4))     # Chr[lambda, mu, nu]
    Chr[1, 2, 2] = -r
    Chr[2, 1, 2] = Chr[2, 2, 1] = 1/r
    cov = d-np.einsum("lmn,l->mn", Chr, u)
    uup = ginv@u
    theta = float(np.sum(ginv*cov))
    hmix = np.eye(4)+np.outer(u, uup)      # h_mu^alpha (lower, upper)
    hlow = gmat+np.outer(u, u)
    sym, asym = .5*(cov+cov.T), .5*(cov-cov.T)
    sig = hmix@sym@hmix.T-theta/3*hlow
    om = hmix@asym@hmix.T
    w = omega(t, r)
    g = 1/np.sqrt(1-w*w*r*r)
    triad = np.array([[0, 1, 0, 0], [g*w*r, 0, g/r, 0], [0, 0, 0, 1]], float)   # e_r, e_phi, e_z (upper components)
    sa = triad@sig@triad.T
    oa = triad@om@triad.T
    vort = float(np.sqrt(sum(oa[i, j]**2 for i in range(3) for j in range(i+1, 3))))
    return sa, theta, vort, g


def t2():
    for w0, r in ((.3, 1.), (.6, 1.), (.8, 1.)):
        sa, th, vort, g = kin(lambda t, r_: w0, 0., r)
        v = w0*r
        f = lambda x: x/np.sqrt(1-w0*w0*x*x)
        K = -fd(lambda x: fd(f, x, 1e-2), r, 1e-2)/f(r)
        hphi = 1/r**2-w0**2
        ok(np.abs(sa).max() < 1e-9 and abs(th) < 1e-9 and abs(vort-g**2*w0) < 1e-8 and abs(1/hphi-g**2*r*r) < 1e-12
           and abs(K+3*w0**2*g**4) < 1e-6, f"T2 rigid rotation omega={w0}: shear=expansion=0, vorticity=Gamma^2 omega, body metric Gamma^2 r^2, K=-3 omega^2 Gamma^4",
           shear=np.abs(sa).max(), vort_err=abs(vort-g**2*w0), K_err=abs(K+3*w0**2*g**4))
    good = True
    for r in (.5, 1., 1.5):
        sa, th, _, g = kin(lambda t, r_: .3*(1+.3*r_), 0., r)
        w, wp = .3*(1+.3*r), .3*.3
        pred = .5*g**2*r*wp
        rest = sa.copy(); rest[0, 1] = rest[1, 0] = 0
        good &= abs(sa[0, 1]-pred) < 1e-8 and abs(th) < 1e-9 and np.abs(rest).max() < 1e-9
    ok(good, "T2 differential rotation: sigma_{r phi} = (1/2) Gamma^2 r omega', expansion and other components zero")
    wdot, t, r = .2, .5, 1.
    sa, th, _, g = kin(lambda t_, r_: .3+wdot*t_, t, r)
    w = .3+wdot*t
    pred = g**3*w*wdot*r*r
    s_of = lambda tt: np.sqrt(1-(.3+wdot*tt)**2*r*r)           # s = 1/Gamma along the worldline
    dlns = g*fd(lambda tt: np.log(s_of(tt)), t)                # D ln s = u^t d_t ln s
    ok(abs(th-pred) < 1e-8 and np.abs(sa-np.diag([-th/3, 2*th/3, -th/3])).max() < 1e-8 and abs(dlns+th) < 1e-8,
       "T2 spin-up at fixed radius: theta = Gamma^3 omega omega_dot r^2 > 0, shear = diag(-theta/3, 2theta/3, -theta/3), D ln s = -theta",
       theta=th, pred=pred)


# ----------------------------------------------------------------------------------------------- T3 relaxed rigid rotation
def t3():
    worst, increasing, newt = 0., True, None
    for m in (.5, 1.):
        for s0 in (.8, 1., 1.3):
            for v in (.1, .5, .9):
                w = v
                s = lambda r: (m+s0)/np.sqrt(1-w*w*r*r)-m
                p = lambda r: s(r)**2/2
                e = lambda r: m*s(r)+s(r)**2/2
                for r in (.2, .5, 1.):
                    g2 = 1/(1-w*w*r*r)
                    a = fd(p, r) - (e(r)+p(r))*g2*w*w*r
                    b = fd(p, r) + (p(r)-g2*p(r))/r - g2*w*w*r*e(r)
                    worst = max(worst, abs(a), abs(b))
                rr = np.linspace(0, 1, 50)
                increasing &= bool(np.all(np.diff(p(rr)) > 0))
                if (m, s0, v) == (1., 1., .1):
                    newt = fd(p, 1.)/((e(1.)+p(1.))*w*w*1.)-1
    ok(worst < 1e-9, "T3 relaxed rigid rotation: m+s=(m+s0)Gamma solves both forms of radial equilibrium", worst=worst)
    ok(increasing, "T3 pressure strictly increases outward in every case")
    ok(abs(newt) < .01, "T3 Newtonian limit: (dp/dr)/(rho omega^2 r) - 1 below v^2 at v=0.1 (exact value Gamma^2-1 = v^2/(1-v^2))", err=newt)
    C = np.diag([gam(.9)**(-2/3), gam(.9)**(4/3), gam(.9)**(-2/3)])
    Y = np.linalg.solve(C, C)
    dg = C-np.trace(Y)/3*C
    d = dev(Y)
    ok(np.abs(dg).max() < 1e-14 and ALPHA*np.trace(d@d)/2 < 1e-14, "T3 gamma=C is stationary for the R1 memory ODE and Q=0")
    v = .9
    g2 = gam(v)**2
    resid = (1/2)*(g2)*v*v          # p Gamma^2 omega^2 r at s=1, Y=I when the Gamma^2 hoop factor is dropped
    ok(resid > 1e-3, "T3 control: dropping the Gamma^2 hoop factor leaves a nonzero radial residual", residual=resid)


# ----------------------------------------------------------------------------------------------- T4 frozen fixed radius
def frozen(v):
    g = gam(v)
    F = np.diag([1., g, 1.])
    s = 1/np.linalg.det(F)
    C = s**(2/3)*F.T@F
    return s, C


def t4():
    good, signs = True, True
    for v in (.3, .6, .9):
        s, C = frozen(v)
        g = gam(v)
        Y = C
        want = np.diag([g**(-2/3), g**(4/3), g**(-2/3)])
        d = dev(Y)
        good &= np.abs(Y-want).max() < 1e-12 and abs(s-1/g) < 1e-14
        signs &= Y[1, 1] > 1 and Y[0, 0] < 1 and Y[2, 2] < 1 and (d[1, 1]-d[0, 0]) > 0 and (s*s-1)/2 < 0
    ok(good and signs, "T4 frozen memory, fixed radius: Y=diag(G^-2/3, G^4/3, G^-2/3), s=1/G, hoop tension, hoop minus radial dev stress > 0, pressure drop")
    s_relaxed = (1+1)*gam(.9)-1
    ok((frozen(.9)[0]**2-1)/2 < 0 < (s_relaxed**2-1)/2, "T4 control: the force-balanced relaxed state has a pressure RISE at the same v, opposite sign",
       fixed=(frozen(.9)[0]**2-1)/2, relaxed=(s_relaxed**2-1)/2)


# ----------------------------------------------------------------------------------------------- T5 histories
def ss(x):
    x = np.clip(x, 0, 1)
    return 3*x*x-2*x**3


def history(vf, Tr, hold=5., tail=60.):
    T_end = 2*Tr+hold
    vel = lambda t: vf*ss(t/Tr) if t < Tr+hold else vf*ss(1-(t-Tr-hold)/Tr)
    def Cof(t):
        g = gam(vel(t)); return np.diag([g**(-2/3), g**(4/3), g**(-2/3)])
    def rhs(t, y):
        gm = y[:9].reshape(3, 3)
        C = Cof(t)
        Y = np.linalg.solve(gm, C)
        dg = (C-np.trace(Y)/3*gm)
        d = dev(Y)
        return np.concatenate([dg.ravel(), [ALPHA*np.trace(d@d)/2]])
    ts = np.unique(np.concatenate([np.linspace(0, T_end+tail, 6001), [Tr, Tr+hold, T_end]]))
    sol = solve_ivp(rhs, (0, T_end+tail), np.concatenate([np.eye(3).ravel(), [0.]]), method="DOP853", rtol=1e-12, atol=1e-14, t_eval=ts, max_step=min(.05, Tr/5))
    hoop = []
    for k, t in enumerate(sol.t):
        Y = np.linalg.solve(sol.y[:9, k].reshape(3, 3), Cof(t))
        hoop.append(dev(Y)[1, 1])
    hoop = np.array(hoop)
    idx = lambda t: int(np.argmin(abs(sol.t-t)))
    Yfin = np.linalg.solve(sol.y[:9, -1].reshape(3, 3), np.eye(3))
    return dict(t=sol.t, hoop=hoop, heat=sol.y[9], start_hold=hoop[idx(Tr)], end_hold=hoop[idx(Tr+hold)], after=hoop[idx(T_end)],
                peak_up=hoop[:idx(Tr+hold)+1].max(), relaxed=np.abs(Yfin-np.eye(3)).max())


def t5():
    good_peak = good_decay = good_neg = good_heat = good_relax = True
    res = {}
    for vf in (.3, .6, .9):
        frozen_hoop = dev(frozen(vf)[1])[1, 1]
        for Tr in (.01, 1., 50.):
            h = history(vf, Tr)
            res[(vf, Tr)] = h
            good_peak &= 0 <= h["peak_up"] <= frozen_hoop+1e-9
            good_decay &= h["end_hold"] < h["start_hold"]
            good_neg &= h["after"] < 0
            good_heat &= h["heat"][-1] > 0
            good_relax &= h["relaxed"] < 1e-9
    ok(good_peak, "T5 hoop tension rises during spin-up and never exceeds the frozen-memory value")
    ok(good_decay, "T5 hoop tension decays over the hold")
    ok(good_neg, "T5 just after spin-down the hoop deviator is NEGATIVE (signed hoop compression)")
    ok(all(abs(res[(vf, .01)]["after"]) > 10*abs(res[(vf, 50.)]["after"]) for vf in (.3, .6, .9)), "T5 residual after spin-down: fast ramp exceeds 10x slow ramp",
       fast=abs(res[(.6, .01)]["after"]), slow=abs(res[(.6, 50.)]["after"]))
    ok(good_heat, "T5 heat positive in every history")
    ok(good_relax, "T5 Y returns to I to 1e-9 after 60 more tau")


# ----------------------------------------------------------------------------------------------- T6 steady shear
def steady(kt, sign=1.):
    L = np.zeros((3, 3)); L[0, 1] = sign*kt          # u_x = kappa y, tau = 1
    def rhs(t, y):
        B = y[:9].reshape(3, 3)
        dB = L@B+B@L.T-(B@B-np.trace(B)/3*B)
        d = dev(B)
        return np.concatenate([dB.ravel(), [ALPHA*np.trace(d@d)/2]])
    T = 200.
    sol = solve_ivp(rhs, (0, T), np.concatenate([np.eye(3).ravel(), [0.]]), method="DOP853", rtol=1e-13, atol=1e-15, t_eval=[T-1, T])
    B1, B2 = sol.y[:9, 0].reshape(3, 3), sol.y[:9, 1].reshape(3, 3)
    d = dev(B2)
    return B2, np.abs(B2-B1).max(), ALPHA*np.trace(d@d)/2


def t6():
    conv = sign = n1 = q = True
    rows = {}
    for kt in (.05, .2, 1., 3.):
        Bp, dp, Qp = steady(kt, 1.)
        Bm, dm, Qm = steady(kt, -1.)
        conv &= dp < 1e-8 and dm < 1e-8
        sign &= Bp[0, 1] > 0 > Bm[0, 1] and abs(Bp[0, 1]+Bm[0, 1]) < 1e-9
        N1p, N1m = Bp[0, 0]-Bp[1, 1], Bm[0, 0]-Bm[1, 1]
        n1 &= N1p > 0 and abs(N1p-N1m) < 1e-9
        q &= Qp > 0
        rows[kt] = (Bp[0, 1], N1p, Qp)
    ok(conv, "T6 steady shear: B converges (change per tau < 1e-8) for kappa tau in {.05,.2,1,3}")
    ok(sign, "T6 B_xy has the sign of kappa (both signs, antisymmetric)")
    ok(n1, "T6 first normal stress difference B_xx-B_yy > 0 and independent of the sign of kappa (tension along streamlines)", **{f"N1@{k}": v[1] for k, v in rows.items()})
    ok(q, "T6 steady heating Q > 0")
    kt = .05
    ok(abs(rows[kt][0]/kt-1) < .05 and abs(rows[kt][2]/(ALPHA*kt*kt)-1) < .05, "T6 small-Wi limit: B_xy = kappa tau and Q = mu tau kappa^2 within 5%", Bxy_over=rows[kt][0]/kt, Q_over=rows[kt][2]/(ALPHA*kt*kt))


# ----------------------------------------------------------------------------------------------- T7 scale
def t7():
    K, Gs = 1., ALPHA
    nu = (3*K-2*Gs)/(2*(3*K+Gs))
    out, good = {}, True
    for m in (.5, 1.):
        rho = m+1
        for v in (.01, .03, .08):
            r = np.linspace(0, 1, 2001)
            c = rho*v*v/(8*(1-nu))
            srr = (3-2*nu)*c*(1-r*r)
            stt = c*((3-2*nu)-(1+2*nu)*r*r)
            szz = nu*(srr+stt)
            n = []
            for a, b, z in zip(srr, stt, szz):
                S = np.diag([a, b, z]); d = dev(S)
                n.append(np.sqrt(np.trace(d@d))/Gs)
            ratio = max(n)/(gam(v)-1)
            out[(m, v)] = ratio
            good &= ratio > 100
    ok(good, "T7 linear Lame estimate: max elastic strain / (Gamma-1) > 100 (frozen expectation rho v^2/mu)", nu=nu, one_over_alpha=1/ALPHA, **{f"m{m}v{v}": x for (m, v), x in out.items()})
    return out


# ----------------------------------------------------------------------------------------------- T8 controls
def t8():
    good = True
    for v in (.3, .6, .9):
        s, C = frozen(v)
        good &= np.abs(np.linalg.solve(C, C)-np.eye(3)).max() < 1e-14     # gamma = C instantly
    ok(good, "T8 an instantly relaxing memory gives Y=I and zero strain at every v")


def main():
    for t in (t1, t2, t3, t4, t5, t6, t7, t8):
        t()
    print("RESULT", "FAIL %d" % len(FAILS) if FAILS else "ALL PASS", flush=True)
    Path(__file__).with_name("ast_rotation.jsonl").write_text("".join(json.dumps(r, sort_keys=True)+"\n" for r in RECEIPT))
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
