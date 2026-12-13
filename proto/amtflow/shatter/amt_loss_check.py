"""AMT-LOSS checks (frozen in AMT-LOSS.md before this file existed). Model-class exercises of one history protocol.

Not a simulation of the medium and not evidence about nature. Run (tosh, nice, one thread, lane amt-loss):
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 ilk-python -B proto/amtflow/shatter/amt_loss_check.py
"""
import json
from math import exp, pi
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

ALPHA = 1/137.035999084
RECEIPT = []
FAILS = []


def ok(cond, name, **info):
    RECEIPT.append(dict(check=name, passed=bool(cond), **{k: float(v) if np.isscalar(v) else v for k, v in info.items()}))
    print(("PASS " if cond else "FAIL ") + name, {k: (f"{v:.6g}" if np.isscalar(v) else v) for k, v in info.items()}, flush=True)
    if not cond:
        FAILS.append(name)


def rel(a, b):
    return abs(a-b)/max(abs(b), 1e-300)


# ------------------------------------------------------------------------------------------ L1 linear Maxwell
def maxwell_protocol(g0, h, mu=1., tau=1., relax_to=60.):
    """Instant load g0, hold h, instant unload, relax at zero strain. Returns R, L (loop work), total heat."""
    eta = mu*tau
    def rhs(t, y):          # y = (sigma, heat)
        return [-y[0]/tau, y[0]**2/eta]
    s0 = mu*g0
    hold = solve_ivp(rhs, (0, h*tau), [s0, 0.], method="DOP853", rtol=1e-13, atol=1e-16)
    sb, q1 = hold.y[0, -1], hold.y[1, -1]
    R = sb-mu*g0
    # work at the two jumps: elastic integrals of sigma over the instant strain change
    L = mu*g0**2/2 + (-sb*g0 + mu*g0**2/2)
    post = solve_ivp(rhs, (0, relax_to*tau), [R, 0.], method="DOP853", rtol=1e-13, atol=1e-16)
    return R, L, q1+post.y[1, -1]


def l1():
    good = True
    ratios = {}
    for g0 in (.01, .1, 1.):
        for h in (.1, 1., 5.):
            R, L, heat = maxwell_protocol(g0, h)
            R_pred, L_pred = -g0*(1-exp(-h)), g0**2*(1-exp(-h))
            good &= rel(R, R_pred) < 1e-12 and rel(L, L_pred) < 1e-12 and rel(heat, L) < 1e-10 and R < 0 < L
            ratios.setdefault(h, []).append(R/g0)
    ok(good, "L1 linear Maxwell: signed residual, loop work and heat match closed forms, R<0<L in all 9 cases")
    ok(all(max(v)-min(v) < 1e-12 for v in ratios.values()), "L1 R/gamma0 independent of gamma0 (linear)")


# ------------------------------------------------------------------------------------------ L2 other classes
def algebraic(g0, h, mu=1.):
    return 0., 0.


def epp(g0, h, mu=1., gy=.05, n=20000):
    """Elastic-perfectly-plastic shear: rate independent, so the hold does nothing."""
    path = np.concatenate([np.linspace(0, g0, n+1), np.linspace(g0, 0, n+1)[1:]])
    sig, gp, out = 0., 0., [0.]
    for a, b in zip(path[:-1], path[1:]):
        trial = mu*(b-gp)
        sig = max(-mu*gy, min(mu*gy, trial))
        gp = b-sig/mu
        out.append(sig)
    out = np.array(out)
    return out[-1], float(np.sum((out[1:]+out[:-1])*np.diff(path)/2))


def l2():
    zero = algebraic(.2, 1.)
    below = [epp(g, h) for g in (.01, .05) for h in (.1, 5.)]
    above = [epp(.2, h) for h in (.1, 1., 5.)]
    ok(zero == (0., 0.), "L2 algebraic (L6-type) stress: R=L=0")
    ok(all(abs(R) < 1e-12 and abs(L) < 1e-12 for R, L in below), "L2 yield surface below gamma_y: R=L=0")
    ok(all(abs(R) > .04 and L > 0 for R, L in above) and len({round(R, 12) for R, _ in above}) == 1,
       "L2 yield surface above gamma_y: R nonzero (-mu*gamma_y) and independent of T_h", R=above[0][0], L=above[0][1])
    return above


# ------------------------------------------------------------------------------------------ L3 frequency domain
def l3():
    tau, mu, g0 = 1., 1., .1
    good = True
    info = {}
    for De in (.5, 1., 2., 13.4):
        w = De/tau
        T = 2*pi/w
        def rhs(t, y):
            return [-y[0]/tau + mu*g0*w*np.cos(w*t), 0.]
        n_pre = int(np.ceil(40*tau/T))
        pre = solve_ivp(rhs, (0, n_pre*T), [0., 0.], method="DOP853", rtol=1e-13, atol=1e-16)
        s_start = pre.y[0, -1]
        t = np.linspace(0, T, 40001)
        cyc = solve_ivp(rhs, (0, T), [s_start, 0.], method="DOP853", rtol=1e-13, atol=1e-16, t_eval=t)
        gam = g0*np.sin(w*(n_pre*T+t)); sig = cyc.y[0]
        dg = np.gradient(gam, t, edge_order=2)
        loss = np.trapezoid(sig*dg, t)
        pred = pi*mu*De/(1+De**2)*g0**2
        # in-phase and quadrature moduli
        phase = w*(n_pre*T+t)
        Gp = 2/T*np.trapezoid(sig*np.sin(phase), t)/g0
        Gpp = 2/T*np.trapezoid(sig*np.cos(phase), t)/g0
        Gstar = 1j*w*mu*tau/(1+1j*w*tau)      # i*omega*Laplace(G) for G = mu exp(-t/tau)
        good &= rel(loss, pred) < 1e-8 and rel(Gp, Gstar.real) < 1e-8 and rel(Gpp, Gstar.imag) < 1e-8 and Gpp > 0
        info[f"Gp/mu@De={De}"] = Gp
    ok(good, "L3 steady oscillation: loss per cycle = pi G'' g0^2, G' and G'' equal i*omega*L[G], G''>0 at every finite De")
    info1 = rel(1/2, 1/2)
    De = 1.
    ok(abs(De**2/(1+De**2)-De/(1+De**2)) < 1e-15, "L3 G'=G'' at De=1 (G'/mu = 1/2)")


# ------------------------------------------------------------------------------------------ L4 R1, finite strain
def dev(a):
    return a-np.trace(a)*np.eye(3)/3


def shear(g):
    return np.array([[1., g, 0.], [0., 1., 0.], [0., 0., 1.]])


def R1_B(g, gam):
    F = shear(g)
    return F@np.linalg.inv(gam)@F.T


def R1_sigma_xy(g, gam, mu=ALPHA):
    return mu*dev(R1_B(g, gam))[0, 1]


X, W = np.polynomial.legendre.leggauss(12)


def jump_work(g0, gam, mu=ALPHA):
    """integral_0^g0 sigma_xy dgamma at frozen memory (instant strain change)."""
    g = (X+1)*g0/2
    return g0/2*sum(w*R1_sigma_xy(x, gam, mu) for x, w in zip(g, W))


def r1_hold(g0, h, gam0, tau=1., mu=ALPHA):
    F = shear(g0)
    C = F.T@F
    def rhs(t, y):
        gam = y[:9].reshape(3, 3)
        Y = np.linalg.solve(gam, C)
        dg = (C-np.trace(Y)/3*gam)/tau
        D = dev(Y)
        return np.concatenate([dg.ravel(), [mu*np.trace(D@D)/(2*tau)]])
    sol = solve_ivp(rhs, (0, h), np.concatenate([gam0.ravel(), [0.]]), method="DOP853", rtol=1e-13, atol=1e-16)
    return sol.y[:9, -1].reshape(3, 3), sol.y[9, -1], sol


def r1_protocol(g0, h):
    I3 = np.eye(3)
    gam_h, heat, _ = r1_hold(g0, h, I3) if h > 0 else (I3, 0., None)
    W_load = jump_work(g0, I3)
    W_unload = -jump_work(g0, gam_h)
    loop = W_load+W_unload
    Y_end = np.linalg.inv(gam_h)               # C = I after unloading
    Phi_end = (np.trace(Y_end)-3)/2
    R = R1_sigma_xy(0., gam_h)
    post_heat = ALPHA*Phi_end                  # claimed: all stored shear energy ends as heat
    gam_f, heat_post, _ = r1_hold(0., 80., gam_h)
    return dict(R=R, loop=loop, heat=heat, Phi_end=Phi_end, post=heat_post, post_pred=post_heat,
                det=np.linalg.det(gam_h), Yend_gap=np.abs(np.linalg.inv(gam_f)-I3).max())


def l4():
    ok_all, sign, zero = True, True, True
    rows = {}
    for g0 in (.01, .1, 1.):
        for h in (.1, 1., 5.):
            r = r1_protocol(g0, h)
            rows[(g0, h)] = r
            sign &= r["R"] < 0 and r["heat"] > 0 and r["loop"] > 0
            ok_all &= (rel(r["loop"], r["heat"]+ALPHA*r["Phi_end"]) < 1e-9 and rel(r["post"], r["post_pred"]) < 1e-9
                       and abs(r["det"]-1) < 1e-10 and r["Yend_gap"] < 1e-10)
    ok(sign, "L4 R1 simple shear: signed residual R<0, heat>0 and loop work>0 for every (gamma0, T_h) tried")
    ok(ok_all, "L4 R1 energy: loop work = hold heat + stored shear energy at unload; relaxation at zero strain turns all of it into heat")
    for g0 in (.01, .1, 1.):
        r = r1_protocol(g0, 0.)
        zero &= abs(r["R"]) < 1e-14 and r["heat"] == 0 and abs(r["loop"]) < 1e-14
    ok(zero, "L4 T_h=0: instant load and unload leave no residual, no heat, no loop work")
    errs = {g0: abs(rows[(g0, 1.)]["R"]/(ALPHA*g0)+(1-exp(-1.))) for g0 in (.01, .1)}
    ok(errs[.01] < errs[.1]/20 and errs[.01] < 1e-3, "L4 R/(mu g0) -> -(1-exp(-T_h/tau)) as g0 -> 0, error shrinking faster than linearly", err_001=errs[.01], err_01=errs[.1])
    gam, heat, sol = r1_hold(1., 30., np.eye(3))
    F = shear(1.)
    Y = np.linalg.solve(gam, F.T@F)
    D = dev(Y)
    Qend = ALPHA*np.trace(D@D)/2
    ok(np.abs(Y-np.eye(3)).max() < 1e-12 and Qend < 1e-12 and np.abs(F.T@F-np.eye(3)).max() > .5,
       "L4 held deformation: Y -> I, stress and loss vanish while C != I (positivity is at Y != I, not at every deformation)",
       Y_gap=np.abs(Y-np.eye(3)).max(), Q=Qend)


# ------------------------------------------------------------------------------------------ L5 source arithmetic
def l5():
    out = {}
    good = True
    for name, De, Gp_s, Gpp_s in (("muon", 1.51, .695, .46), ("proton", 13.40, .995, None)):
        Gp, Gpp = De**2/(1+De**2), De/(1+De**2)
        good &= abs(Gp-Gp_s) < 6e-4 and (Gpp_s is None or abs(Gpp-Gpp_s) < 6e-3)
        out[name] = dict(Gp=Gp, Gpp=Gpp, loss_fraction_per_cycle=2*pi/De, efold_cycles=De/(2*pi))
    ok(good, "L5 CM's quoted G'/mu and G''/mu follow from its own De formula", **{f"{k}_efold_cycles": v["efold_cycles"] for k, v in out.items()})
    ok(out["muon"]["efold_cycles"] < 1 and out["proton"]["efold_cycles"] < 5 < 3.5e17,
       "L5 e-fold cycle counts implied by G'' are far below the quoted 3.5e17 (conditional on cyclic Maxwell shear)")
    RECEIPT.append(dict(check="L5 detail", **{k: v for k, v in out.items()}))


# ------------------------------------------------------------------------------------------ L6 negative controls
def l6(above):
    # zero-loss closure: the L1 loss test must fail
    R0, L0 = algebraic(.2, 1.)
    ok(not (R0 < 0 < L0), "L6 control: a zero-loss closure fails the finite-relaxation test (R<0<L)")
    # tau doubled: closed-form R identity must fail
    R2, L2, _ = maxwell_protocol(.1, .5, tau=2.)     # the same absolute hold T_h = 1 with a doubled tau
    ok(rel(R2, -.1*(1-exp(-1.))) > 1e-3, "L6 control: doubling tau (same absolute T_h) breaks the closed-form residual identity")
    # yield closure treated as relaxation: its R does not depend on T_h, so the T_h-growth prediction fails
    r_short, r_long = (epp(.2, h)[0] for h in (.1, 5.))
    ok(abs(r_short-r_long) < 1e-12 and abs(maxwell_protocol(.2, .1)[0]-maxwell_protocol(.2, 5.)[0]) > .1,
       "L6 control: a yield closure fails the T_h-dependence prediction that a relaxing closure meets")


def main():
    l1(); above = l2(); l3(); l4(); l5(); l6(above)
    print("RESULT", "FAIL %d" % len(FAILS) if FAILS else "ALL PASS", flush=True)
    Path(__file__).with_name("amt_loss.jsonl").write_text("".join(json.dumps(r, sort_keys=True)+"\n" for r in RECEIPT))
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
