"""Controls for causal_material.py: known spectra, planted errors, -O safety.

    python -O causal_material_check.py
"""
import numpy as np

import causal_material as cm
from causal_material import ALPHA, I3, Law, Fail, need


def hooke():
    """Any K, mu at rest: (mu, mu, K + 4 mu/3), for both deviatoric forms and any beta."""
    out = {}
    for K, mu, beta in ((.37, .11, 0.), (2., .5, .3), (cm.K_NG, cm.MU_CM, 2*ALPHA)):
        for dev in ("quad", "neo"):
            law = Law(("log", K), (dev, mu), beta)
            c2 = cm.speeds(law, I3[None])[0]
            want = np.array([mu, mu, K+4*mu/3])-beta*cm.PC
            need(np.abs(c2-want).max() <= 1e-13, f"Hooke {K} {mu} {beta} {dev}")
    out["hooke"] = "ok"
    # CM 154 writes c^2 = K/rho; its own CM 149 operator gives K + 4 mu/3
    law = Law(("log", cm.K_CM), ("quad", cm.MU_CM))
    gap = float(cm.speeds(law, I3[None])[0][..., 2].max()-cm.K_CM)
    need(abs(gap-4*ALPHA/3) <= 1e-13, "CM 154 omission not seen")
    out["cm154_omission"] = gap
    return out


def fluid():
    """mu = 0, log volume law: c^2 = K J in every current direction, any anisotropic F."""
    rng = np.random.default_rng(3)
    q1, _ = np.linalg.qr(rng.normal(size=(24, 3, 3)))
    q2, _ = np.linalg.qr(rng.normal(size=(24, 3, 3)))
    F = q1*rng.uniform(.6, 1.6, (24, 1, 3))@np.swapaxes(q2, 1, 2)
    F *= np.sign(np.linalg.det(F))[:, None, None]
    law = Law(("log", .9), ("quad", 0.))
    need(cm.stress_check(law, F) <= 1e-13, "fluid stress")
    c2 = cm.speeds(law, F, cm.hemisphere(100))
    J = np.linalg.det(F)
    need(np.abs(c2[..., 2]-.9*J[:, None]).max() <= 1e-12, "fluid c^2 != K J")
    need(np.abs(c2[..., :2]).max() <= 1e-12, "fluid transverse stiffness")
    return dict(states=24, J=[float(J.min()), float(J.max())])


def planted():
    """A wrong stress must fail the energy check; a wrong reading must move the spectrum."""
    caught = {}
    F = np.diag([1.1, .95, 1.02])[None]
    law = Law(("pow", 2.), ("quad", ALPHA), scale=True, m=np.diag([.01, -.02, .01]))
    need(cm.stress_check(law, F) <= 1e-13, "scaled law stress")
    honest = law.P
    law.P = lambda G: honest(G)-_dmu_term(law, G)
    err = cm.stress_check(law, F)
    need(err > 1e-6, f"dropping the mu'(J) term was not caught ({err:.2e})")
    caught["mu'(J) term dropped"] = err
    law.P = honest
    c_beta = cm.speeds(Law(("log", cm.K_NG), ("quad", cm.MU_CM), 1.), I3[None])[0]
    need(c_beta[..., 0].min() < 0, "2nd-PK prestress reading should lose hyperbolicity")
    caught["2nd-PK prestress transverse c^2"] = float(c_beta[..., 0].min())
    try:
        need(False, "probe")
    except Fail:
        pass
    else:
        raise AssertionError("need() did not raise")
    return caught


def _dmu_term(law, F):
    Fe = F@law.Fmi
    J = np.linalg.det(Fe)
    C = np.swapaxes(Fe, -1, -2)@Fe
    E = (C-I3)/2
    G = E-np.trace(E, axis1=-2, axis2=-1)[..., None, None]*I3/3-law.m
    _, dmu = law.shear(J)
    Fit = np.swapaxes(np.linalg.inv(Fe), -1, -2)
    return ((dmu*J*np.sum(G*G, axis=(-1, -2)))[..., None, None]*Fit)@np.swapaxes(law.Fmi, -1, -2)


def check():
    out = dict(hooke=hooke(), fluid=fluid(), planted=planted(), pins=cm.pins())
    print(out)
    print("PASS: Hooke spectra, CM 154 omission, fluid c^2 = K J, planted stress and prestress errors, source pins")


if __name__ == "__main__":
    check()
