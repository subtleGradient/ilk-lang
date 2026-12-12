"""Controls for meet_causal.py: known speeds, planted errors, -O safety.

Each control runs the unmodified response() with ALPHA temporarily replaced,
so the instrument is tested on the same code path it judges. A planted error
must be caught, or this check fails.

    python -O meet_causal_check.py
"""
import numpy as np

import material_sample as ms
import meet_causal as mc
from meet_causal import Fail, need


def with_alpha(alpha, fn):
    old = ms.ALPHA
    ms.ALPHA = alpha
    try:
        return fn()
    finally:
        ms.ALPHA = old


def fluid():
    """alpha=0: barotropic fluid, p=.5-ln J. Current c^2 = dp/drho = J in every
    direction, transverse 0, although p != 0 and reference speeds are anisotropic."""
    x, ref, m = mc.random_states(32, 7)
    N = mc.hemisphere(300)
    F, J, p, G = mc.state(x, ref, m)
    A = mc.tangent(x, ref, m)
    U2, c2, c2s = mc.speeds_from_tangent(A, F, J, N)
    need(np.abs(c2[..., 2]-J[:, None]).max() <= 1e-12, "fluid fast speed is not sqrt(J)")
    need(np.abs(c2[..., :2]).max() <= 1e-12, "fluid has transverse stiffness")
    need(np.abs(c2s-c2).max() <= 1e-12, "fluid spatial route differs")
    a = np.einsum("eJi,dJ->edi", np.linalg.inv(F), N)
    need(np.abs(U2[..., 2]-J[:, None]*np.sum(a*a, axis=-1)).max() <= 1e-12,
         "fluid reference speed is not J|F^-T N|^2")
    spread = float((U2[..., 2].max(axis=1)/U2[..., 2].min(axis=1)).max())
    need(spread > 2, "control states are not anisotropic enough")
    need(np.abs(p).max() > .3 and (np.abs(p) > 1e-2).mean() > .8, "control lacks prestress")
    need(np.abs(mc.closed_form(F, J, p, G, 0.)-A).max() <= 1e-12, "fluid closed form")
    return dict(states=len(x), reference_anisotropy=spread,
                pressure_range=[float(p.min()), float(p.max())])


def linear():
    """alpha=.3 at rest: c_L^2 = 1+4a/3, c_T^2 = a (small-strain Hooke check)."""
    x = mc.UNIT[None].copy()
    F, J, p, G = mc.state(x, x, np.zeros((1, 3, 3)))
    A = mc.tangent(x, x, np.zeros((1, 3, 3)))
    _, c2, _ = mc.speeds_from_tangent(A, F, J, mc.hemisphere(100))
    need(np.abs(c2[0]-[.3, .3, 1.4]).max() <= 1e-12, "alpha=.3 rest spectrum")
    return dict(spectrum=[.3, .3, 1.4])


def compressed():
    """J < 1, so sqrt(J) < c, yet the full tangent is superluminal: pressure alone
    does not bound anisotropic states. m = 0, actual ALPHA."""
    F = np.diag([1.5, 1/1.5, .99])
    ref = mc.UNIT[None].copy()
    x = ref@F.T
    m = np.zeros((1, 3, 3))
    errors, c2, _ = mc.compare(x, ref, m, mc.hemisphere(400))
    mc.check_errors(errors, "compressed")
    J = float(np.linalg.det(F))
    fast = float(np.sqrt(c2[0, :, 2].max()))
    need(J < 1 and fast > 1.02, f"expected a superluminal compressed state, got c={fast}")
    return dict(J=J, sqrt_J=np.sqrt(J), fast_c=fast)


def planted():
    """Wrong tangents and a wrong current-speed map must be detected."""
    x, ref, m = mc.random_states(16, 11)
    F, J, p, G = mc.state(x, ref, m)
    A = mc.tangent(x, ref, m)
    scale = np.abs(A).max()
    a = ms.ALPHA
    e = np.einsum
    caught = {}
    wrong = {
        "no frozen-memory term": mc.closed_form(F, J, p, G, a)-2*a*e("ik,eLJ->eiJkL", mc.I3, G),
        "no initial-pressure term": mc.closed_form(F, J, p, G, a)
        - (p*J)[:, None, None, None, None]*e("eJk,eLi->eiJkL", *(np.linalg.inv(F),)*2),
        "memory taken as zero": mc.closed_form(F, J, p, G+m, a),
    }
    for name, B in wrong.items():
        err = float(np.abs(B-A).max()/scale)
        need(err > 1e3*mc.TOL["closed_vs_complex"], f"planted {name} not caught ({err:.2e})")
        caught[name] = err
    N = mc.hemisphere(100)
    U2, c2, _ = mc.speeds_from_tangent(A, F, J, N)
    err = float(np.abs(U2-c2).max())
    need(err > 1e-3, "reference speed mistaken for current speed would go unnoticed")
    caught["reference speed used as current"] = err
    try:
        need(False, "probe")
    except Fail:
        pass
    else:
        raise AssertionError("need() did not raise")
    return caught


def check():
    out = dict(fluid=with_alpha(0., fluid), linear=with_alpha(.3, linear),
               compressed=compressed(), planted=planted())
    need(ms.ALPHA == 1/137.035999084, "ALPHA was not restored")
    print(out)
    print("PASS: fluid sqrt(J) with prestress, Hooke rest spectrum, compressed superluminal state,"
          " planted tangent and frame errors caught")


if __name__ == "__main__":
    check()
