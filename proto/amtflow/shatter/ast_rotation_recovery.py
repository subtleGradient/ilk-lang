"""R2 supplementary controls; run beside the unchanged original checker."""
from itertools import product
import json
from math import exp, expm1, log, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from ast_rotation_check import ALPHA, dev, fd, frozen, gam, steady


def report(test, passed, **data):
    print(json.dumps(dict(test=test, passed=bool(passed), **data),
                     allow_nan=False, sort_keys=True), flush=True)


def derivatives():
    for h in (2e-4, 1e-4):
        errors = []
        for w in (.3, .6, .8):
            f = lambda r: r*gam(w*r)
            K = -fd(lambda r: fd(f, r, h), 1., h)/f(1.)
            errors.append(abs(K+3*w*w*gam(w)**4))
        report("T2 curvature", max(errors) < 1e-6, h=h, errors=errors)
    for h in (5e-5, 2.5e-5):
        worst = 0.
        for m, s0, w, r in product((.5, 1.), (.8, 1., 1.3), (.1, .5, .9), (.2, .5, 1.)):
            p = lambda x: ((m+s0)*gam(w*x)-m)**2/2
            s = (m+s0)*gam(w*r)-m
            g2 = gam(w*r)**2
            dp = fd(p, r, h)
            worst = max(worst, abs(dp-s*(m+s)*g2*w*w*r),
                        abs(dp+p(r)*(1-g2)/r-g2*w*w*r*(m*s+p(r))))
        report("T3 radial", worst < 1e-9, h=h, worst=worst)
    err = .01/.99
    report("T3 literal Newtonian", err < .01, error=err)
    for v in (.3, .6, .9):
        s, C = frozen(v)
        g = gam(v)
        rise = ((2*g-1)**2-1)/2
        drop = (s*s-1)/2
        report("T4 volume and pressure", abs(s*g-1) < 1e-12 and drop < 0 < rise,
               v=v, proper_volume=1/s, lab_volume=1/(s*g), rise=rise, drop=drop,
               n=float(np.linalg.norm(dev(C))))


def history(vf, ramp, lab):
    # log(gamma_phi) parametrizes a unit-determinant axisymmetric memory.
    def rates(v, ell):
        s = sqrt(1-v*v)
        x = -4*log(s)/3-ell
        diff = expm1(x)-expm1(-x/2)
        return 2*diff/3, ALPHA*s*diff**2/3

    state = [0., 0.]
    ends = []
    peak = 0.
    for stage, duration in enumerate((ramp, 5., ramp, 60.)):
        def drive(t):
            x = t/duration
            ramp_up = x*x*(3-2*x)
            return vf*(ramp_up, 1., 1-ramp_up, 0.)[stage]

        def rhs(t, y):
            v = drive(t)
            return np.array(rates(v, y[0]))*(sqrt(1-v*v) if lab else 1.)

        sol = solve_ivp(rhs, (0., duration), state, method="DOP853",
                        rtol=1e-12, atol=1e-14, max_step=duration/128,
                        t_eval=np.linspace(0., duration, 1001))
        if not sol.success or sol.t[-1] != duration:
            raise RuntimeError((vf, ramp, lab, stage, sol.t[-1], sol.y[:, -1], sol.message))
        state = sol.y[:, -1]
        ends.append(rates(drive(duration), state[0])[0])
        if stage == 0:
            peak = max(rates(drive(t), ell)[0] for t, ell in zip(sol.t, sol.y[0]))
    limit = dev(frozen(vf)[1])[1, 1]
    final = max(abs(expm1(-state[0])), abs(expm1(state[0]/2)))
    good = (0 < peak <= limit+1e-9 and 0 < ends[1] < ends[0] and
            ends[2] < 0 and state[1] > 0 and final < 1e-9)
    report("T5 history", good, lab=lab, v=vf, ramp=ramp, ends=ends,
           peak=peak, frozen=limit, heat=state[1], final=final)
    return abs(ends[2])


def shear():
    for k in (.05, .2, 1., 3.):
        a = brentq(lambda x: x**5-x*x-k*k, 1., 3., xtol=1e-14)
        for sign in (-1, 1):
            x = sign*k/a
            A = np.array([[1., -x, 0.], [-x, 1+2*x*x, 0.], [0., 0., 1.]])/a
            B, change, Q = steady(k, sign)
            err = np.max(abs(B-np.linalg.inv(A)))
            report("T6 steady", err < 1e-8 and change < 1e-8 and Q > 0,
                   k=sign*k, error=err, change=change, Q=Q)


def cylinder():
    G = ALPHA
    lam = 1-2*G/3
    A = lam+2*G
    nu = lam/(2*(lam+G))
    for m in (.5, 1.):
        rho = m+1
        # Omega^2 coefficient at unit reference radius.
        d = (rho+lam-G)/(8*A)
        C = ((3*A+lam)*d-lam/2)/(A+lam)
        strains = np.diag([C-3*d, C-d+.5, 0.])
        stress = -lam*np.trace(strains)*np.eye(3)-2*G*strains
        rr_prime = 2*((3*A+lam)*d-lam/2)
        residual = rr_prime+stress[0, 0]-stress[1, 1]-rho
        report("R2 relativistic coefficient", max(abs(stress[0, 0]), abs(residual)) < 1e-12,
               m=m, traction=stress[0, 0], residual=residual, C=C, d=d,
               density=-np.trace(strains), n_over_stretch=4*np.linalg.norm(dev(strains)))
        for v in (.01, .03, .08):
            hoop = rho*v*v*(2-4*nu)/(8*(1-nu))
            rim = np.diag([0., hoop, nu*hoop])
            ratio = np.linalg.norm(dev(rim))/G/(gam(v)-1)
            report("T7 literal rim", ratio > 100, m=m, v=v, ratio=ratio)


if __name__ == "__main__":
    derivatives()
    for lab, vf in product((False, True), (.3, .6, .9)):
        fast, mid, slow = [history(vf, ramp, lab) for ramp in (.01, 1., 50.)]
        report("T5 residual ratio", fast > 10*slow, lab=lab, v=vf, ratio=fast/slow)
    shear()
    cylinder()
