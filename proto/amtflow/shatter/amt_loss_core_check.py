"""AMT-LOSS-CORE checks, frozen in AMT-LOSS-CORE.md (d486498) before this file existed. Seeded, no simulation.

  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 ilk-python -B proto/amtflow/shatter/amt_loss_core_check.py
"""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ALPHA = 1/137.035999084
RECEIPT, FAILS = [], []
RNG = np.random.default_rng(20261212)


def ok(cond, name, **info):
    RECEIPT.append(dict(check=name, passed=bool(cond), **{k: (float(v) if np.isscalar(v) else v) for k, v in info.items()}))
    print(("PASS " if cond else "FAIL ") + name, {k: (f"{v:.6g}" if np.isscalar(v) else v) for k, v in info.items()}, flush=True)
    if not cond:
        FAILS.append(name)


def dev(a):
    return a-np.trace(a)*np.eye(3)/3


def n_of(Y):
    d = dev(Y)
    return float(np.sqrt(max(np.trace(d@d), 0.)))


def spd_unit(rng, scale=1.):
    A = np.eye(3)+scale*rng.normal(size=(3, 3))
    M = A@A.T+.1*np.eye(3)
    return M/np.linalg.det(M)**(1/3)


# ----------------------------------------------------------------------------------------------- K1
def k1():
    worst, minn, ok_real = 0., 1e9, True
    for i in range(20000):
        g, C = spd_unit(RNG, RNG.choice([.05, .3, 1.])), spd_unit(RNG, RNG.choice([.05, .3, 1.]))
        Y = np.linalg.solve(g, C)
        lam = np.linalg.eigvals(Y)
        ok_real &= np.abs(lam.imag).max() < 1e-8 and (lam.real > 0).all()
        lam = lam.real
        ref = float(np.sum((lam-lam.mean())**2))
        worst = max(worst, abs(n_of(Y)**2-ref)/max(ref, 1e-300))
        minn = min(minn, n_of(Y))
    near = [n_of(np.linalg.solve(g, g@(np.eye(3)+1e-6*(s+s.T)))) for g, s in ((spd_unit(RNG), RNG.normal(size=(3, 3))) for _ in range(500))]
    ok(ok_real and worst < 1e-9, "K1 Y has real positive eigenvalues and tr[(dev Y)^2] = sum (lambda_i - mean)^2", worst_rel=worst)
    ok(minn > 0 and min(near) > 0 and np.median(near) < 1e-4, "K1 n>0 for every Y != I drawn, and n ~ perturbation size near I", min_n=minn, median_near=float(np.median(near)))
    g = spd_unit(RNG)
    ok(n_of(np.linalg.solve(g, g)) < 1e-12 and n_of(np.eye(3)) == 0., "K1 Y=I gives n=0")
    C = spd_unit(RNG)
    ok(n_of(np.linalg.solve(C/2, C)) < 1e-12, "K1 negative control: non-unimodular memory gives n=0 at Y=2I != I (determinant one is part of the closure)")


# ----------------------------------------------------------------------------------------------- K2
def seg_cost(x0, x1, a, b, y):
    """integral of n^2 over the part of the linear segment with 0 < n < y (n>=0)."""
    L = x1-x0
    if L <= 0:
        return 0.
    lo, hi = min(a, b), max(a, b)
    if hi <= 0 or lo >= y:
        return 0.
    if hi == lo:
        return L*a*a if 0 < a < y else 0.
    s0, s1 = (max(lo, 0.)-a)/(b-a), (min(hi, y)-a)/(b-a)
    t0, t1 = sorted((s0, s1))
    n0, n1 = a+(b-a)*t0, a+(b-a)*t1
    return L*(t1-t0)*(n0*n0+n0*n1+n1*n1)/3


def profile_cost(xs, ns, y):
    c = sum(seg_cost(xs[i], xs[i+1], ns[i], ns[i+1], y) for i in range(len(xs)-1))
    G = max(abs(ns[i+1]-ns[i])/(xs[i+1]-xs[i]) for i in range(len(xs)-1))
    return c, G


def k2():
    y, bad, worst_ratio = 1., 0, 1e9
    for _ in range(2000):
        m = int(RNG.integers(4, 40))
        xs = np.concatenate([[0.], np.cumsum(RNG.uniform(.05, 1., m))])
        ns = np.abs(np.cumsum(RNG.normal(size=m+1)))*RNG.uniform(.1, 2.)
        ns[0] = 0.
        ns[-1] = y*RNG.uniform(1., 1.5)
        if ns.max() < y:
            continue
        cost, G = profile_cost(xs, ns, y)
        bound = y**3/(3*G)
        worst_ratio = min(worst_ratio, cost/bound)
        bad += cost < bound*(1-1e-9)
    ok(bad == 0, "K2 crossing cost >= c y^3/(3G) for 2000 random profiles", min_cost_over_bound=worst_ratio)
    ramp = lambda w: profile_cost([0., w, 2*w], [0., y, y], y)
    c1, G1 = ramp(1.)
    ok(abs(c1-y**3/(3*G1)) < 1e-9, "K2 linear ramp attains the bound", cost=c1)
    c10, G10 = ramp(10.)
    ok(abs(c10/c1-10) < 1e-9 and abs(ramp(1e-3)[0]*1e3-c1) < 1e-9, "K2 cost scales as 1/G: 10x wider ramp costs 10x, 1000x sharper costs 1/1000")
    ok(not (c1 >= y**3/(3*(G1/2))), "K2 negative control: the bound computed with G/2 fails")


# ----------------------------------------------------------------------------------------------- K3
def slab(f, g, tau=1.):
    s = 1/f
    F = np.diag([f, 1., 1.])
    gam = np.diag([g**-2, g, g])
    C = s**(2/3)*F.T@F
    B = s**(2/3)*F@np.linalg.inv(gam)@F.T
    Y = np.linalg.solve(gam, C)
    mu = ALPHA*s**2
    Phi = (np.trace(Y)-3)/2
    S = (s**2/2+mu*Phi)*np.eye(3)-mu*dev(B)
    return dict(S=S, Y=Y, s=s, mu=mu, det_gam=np.linalg.det(gam), det_C=np.linalg.det(C), Q=mu*n_of(Y)**2/(2*tau))


def k3():
    found, rows = {}, []
    for g in (1.1, 1.3, 1.6, 2.0):
        func = lambda f: slab(f, g)["S"][0, 0]-.5
        try:
            f = brentq(func, .9, 1.1, xtol=1e-15, rtol=1e-15)
        except ValueError:
            found[g] = None
            continue
        r = slab(f, g)
        found[g] = dict(f=f, resid=abs(r["S"][0, 0]-.5), shear_traction=abs(r["S"][0, 1:]).max(),
                        n=n_of(r["Y"]), Q=r["Q"], det=abs(r["det_gam"]-1)+abs(r["det_C"]-1))
    good = [v for v in found.values() if v]
    ok(len(good) == 4 and all(abs(v["f"]-1) > 1e-6 for v in good), "K3 a nontrivial core f != 1 solves normal-traction balance for all four g", fs=[v["f"] for v in good])
    ok(all(v["resid"] < 1e-12 and v["shear_traction"] < 1e-15 and v["det"] < 1e-12 for v in good), "K3 traction continuity to 1e-12, no shear traction, unit determinants")
    ok(all(v["n"] > .2 and v["Q"] > 0 for v in good), "K3 core strain n>0 and R1's own loss Q>0 there (stationary only under a closure with lambda=0 at this n)", n=[v["n"] for v in good], Q=[v["Q"] for v in good])
    v = good[0]
    mism = abs(slab(v["f"], 1.1)["S"][0, 0]-.6)
    ok(mism > .05, "K3 negative control: a mismatched outside pressure (0.6) breaks traction continuity", mismatch=mism)


# ----------------------------------------------------------------------------------------------- K4
def radial_n(x, p):
    r2 = float(x@x)
    a = 1+p[0]*r2+p[1]*r2**2
    b = p[2]+p[3]*r2
    M = a*np.eye(3)+b*np.outer(x, x)
    gam = M/np.linalg.det(M)**(1/3)
    fm = 1+p[4]*r2+p[5]*r2**2
    fp = p[4]+2*p[5]*r2
    F = fm*np.eye(3)+2*fp*np.outer(x, x)
    C = np.linalg.det(F)**(-2/3)*F.T@F
    return n_of(np.linalg.solve(gam, C))


def k4():
    small, decay, generic = True, True, 0
    for _ in range(2000):
        p = RNG.uniform(-.5, .5, 6)
        d = RNG.normal(size=3); d /= np.linalg.norm(d)
        n4, n3 = radial_n(1e-4*d, p), radial_n(1e-3*d, p)
        small &= n4 < 1e-6
        decay &= n4 <= n3*1.001
        generic += radial_n(.5*d, p) > 1e-6
    ok(small and decay, "K4 smooth spherically symmetric fields have n(0)=0: n<1e-6 at r=1e-4 and decreasing to 0 as r->0 (2000 seeded fields)")
    ok(generic > 1900, "K4 the same fields have n>0 at r=0.5, so the vanishing is the center, not a trivial family", generic=generic)


# ----------------------------------------------------------------------------------------------- K5
def k5():
    # (i) R1 positivity over states
    worst = 1e9
    for _ in range(5000):
        s = 10**RNG.uniform(-2, 2)
        n = 10**RNG.uniform(-4, .5)
        Q = ALPHA*s*s*n*n/2
        worst = min(worst, Q/(n*n))
    ok(worst >= ALPHA*1e-4/2*(1-1e-12), "K5(i) R1: Q/n^2 >= alpha s_min^2/(2 tau) > 0 for every state tried (definitional, uniform in s and chi)", inf=worst)
    # (ii) cold glass, (iii) damage
    glass = lambda n, s, chi, d: ALPHA*s*s*n*n*(chi/(chi+.1))/2
    damage = lambda n, s, chi, d: ALPHA*s*s*n*n*(1-d)/2
    r1 = lambda n, s, chi, d: ALPHA*s*s*n*n/2
    xs = np.linspace(0, 1, 2001)
    path_n = .4*xs
    zero = lambda q, chi, d: sum(q(path_n[i], 1., chi, d) for i in range(len(xs))) == 0.
    ok(glass(.4, 1., 0., 0.) == 0. and zero(glass, 0., 0.), "K5(ii) cold-glass closure: Q=0 at chi=0 along a whole path n:0->0.4, so H4 fails")
    ok(damage(.4, 1., 1., 1.) == 0. and zero(damage, 1., 1.), "K5(iii) damage closure: Q=0 at d=1 along a whole path n:0->0.4, so H4 fails")
    # R1: random paths in (n,s,chi) from 0 to .4: integral of Q is bounded below by the K2 bound with c = alpha s_min^2/2
    bad = 0
    for _ in range(500):
        m = int(RNG.integers(4, 30))
        xs = np.concatenate([[0.], np.cumsum(RNG.uniform(.05, 1., m))])
        ns = np.abs(np.cumsum(RNG.normal(size=m+1)))*RNG.uniform(.1, 2.)
        ns[0], ns[-1] = 0., .4*RNG.uniform(1., 1.5)
        smin = .5
        ss = RNG.uniform(smin, 2., m+1)
        cost, G = profile_cost(xs, ns, .4)
        # exact integral of Q = alpha s^2 n^2/2 over 0<n<.4 on a fine grid, s interpolated
        grid = np.linspace(0, xs[-1], 400001)
        nn, sg = np.interp(grid, xs, ns), np.interp(grid, xs, ss)
        q = np.where((nn > 0) & (nn < .4), ALPHA*sg**2*nn**2/2, 0.)
        total = np.trapezoid(q, grid)
        bad += total < ALPHA*smin**2/2*(.4)**3/(3*G)*(1-1e-4)
    ok(bad == 0, "K5 R1: every random path from n=0 to n=0.4 dissipates at least alpha s_min^2 y^3/(6 G) (500 paths, grid integral)", violations=bad)


def main():
    k1(); k2(); k3(); k4(); k5()
    print("RESULT", "FAIL %d" % len(FAILS) if FAILS else "ALL PASS", flush=True)
    Path(__file__).with_name("amt_loss_core.jsonl").write_text("".join(json.dumps(r, sort_keys=True)+"\n" for r in RECEIPT))
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
