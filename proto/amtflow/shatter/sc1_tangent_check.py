"""Planted-error controls for sc1_tangent.py (prereg control 7) and -O safety.

    python -O sc1_tangent_check.py
"""
import numpy as np

import sc1_tangent as st
from sc1_tangent import ALPHA, PC, Fail, Model, need, rest_psi, rest_speeds


def iso_formula(variant, s, mu_scale=1.):
    p, e = PC*s*s, st.VOLUME[variant](s)
    w, mu = e+p, ALPHA*s*s
    return np.array([mu, mu, 2*p+4*mu/3])/w


def check():
    out = {}
    # the stiff fluid at s = 1 has M00 = 2 dE/dh = w I = I exactly
    M, _ = Model("stiff").hessian(rest_psi(1.))
    need(np.abs(M[:, 0, :, 0]-np.eye(3)).max() <= 1e-9, "stiff M00 != I")
    # 7a: inertia e instead of e + T (drop the pressure inertia)
    M, _ = Model("1a").hessian(rest_psi(1.))
    Q = -np.einsum("AiCj,i,j->AC", M[:, 1:, :, 1:], *(np.array([0, 0, 1.]),)*2)
    e = st.VOLUME["1a"](1.)
    wrong = np.linalg.eigvalsh(Q/e)
    good = iso_formula("1a", 1.)
    err = float(np.abs(wrong-good).max())
    need(err > 1e-2, f"inertia without pressure was not caught ({err:.2e})")
    out["inertia without stress"] = dict(c_L2=float(wrong[2]), expected=float(good[2]))
    # 7a at a sheared state: e I + T is anisotropic, e I is not
    psi = rest_psi(.5, .8, .9)
    model = Model("1a")
    M, _ = model.hessian(psi)
    P = psi[:, 1:]
    ee = model.energy(P@P.T)
    M00_wrong = np.linalg.inv(P.T)@(ee*np.eye(3))@np.linalg.inv(P)
    w1, _ = rest_speeds(M)
    M2 = M.copy()
    M2[:, 0, :, 0] = M00_wrong
    w2, _ = rest_speeds(M2)
    err = float(np.abs(w1-w2).max())
    need(err > 1e-6, f"sheared inertia error not caught ({err:.2e})")
    out["sheared inertia error"] = err
    # 7b: shear modulus off by 2
    M, _ = Model("1a", mu_scale=2.).hessian(rest_psi(1.))
    w, _ = rest_speeds(M, st.DIRS[:20])
    err = float(np.abs(w-iso_formula("1a", 1.)).max())
    need(err > 1e-3, f"doubled shear modulus not caught ({err:.2e})")
    out["doubled mu"] = err
    try:
        need(False, "probe")
    except Fail:
        pass
    else:
        raise AssertionError("need() did not raise")
    print(out)
    print("PASS: stiff M00, inertia without pressure, sheared inertia, doubled mu caught")


if __name__ == "__main__":
    check()
