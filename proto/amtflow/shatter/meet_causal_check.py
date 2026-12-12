"""Controls for meet_causal.py: known speeds, planted errors, -O safety, no clipping.

Each control runs the unmodified response() with ALPHA temporarily replaced,
so the instrument is tested on the same code path it judges. A planted error
must be caught, or this check fails.

    python -O meet_causal_check.py
"""
import math

import numpy as np

import material_sample as ms
import meet_causal as mc
from meet_causal import Fail, Unresolved, need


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


def raises(fn, *a):
    try:
        fn(*a)
    except Unresolved as exc:
        return exc.where
    raise Fail(f"{fn.__name__} accepted a state it must reject")


def characteristics():
    """No clipping: a negative fastest or a nonfinite squared speed stops with time, element,
    direction and the signed value; a negative slowest is returned untouched; zero is exact."""
    N = mc.hemisphere(4)
    base = np.tile([.2, .5, 1.1], (3, len(N), 1))
    out = {}
    c2 = base.copy()
    c2[1, 2, 2] = -1e-3
    c2[2, 5, 2] = -2e-4
    w = raises(mc.characteristics, c2, N, .125, 100)
    need((w["time"], w["element"], w["direction"], w["mode"], w["value"], w["count"]) ==
         (.125, 1, 102, 2, -1e-3, 2) and w["normal"] == N[2].tolist(),
         f"negative fastest reported wrong: {w}")
    out["negative fastest"] = w
    for v, k in ((np.nan, 0), (np.inf, 2), (-np.inf, 1)):
        c2 = base.copy()
        c2[2, 3, k] = v
        w = raises(mc.characteristics, c2, N, -.5)
        same = math.isnan(w["value"]) if math.isnan(v) else w["value"] == v
        need(same and (w["element"], w["direction"], w["mode"], w["time"]) == (2, 3, k, -.5),
             f"nonfinite {v} reported wrong: {w}")
        out[f"nonfinite {v}"] = w
    c2 = base.copy()
    c2[0, 1, 0] = -3e-5
    c2[0, 0, 2] = 0.
    got = mc.characteristics(c2, N, 0.)
    need(got is c2 and got[0, 1, 0] == -3e-5 and got[0, 0, 2] == 0.,
         "negative slowest or an exact zero fastest was altered or refused")
    out["negative slowest kept"] = float(got[0, 1, 0])
    return out


def synthetic(memory, v=None, time=.0625):
    ref = mc.UNIT[None].copy()
    return dict(x=ref.copy(), reference=ref, memory=np.array([memory], float),
                v=np.zeros((1, 4, 3)) if v is None else v, time=np.float64(time),
                seams=np.zeros((0, 3), int))


def scan_path():
    """The same through scan() on single-element frames at F=I with frozen memory m, where
    Q(N) = (1+a/3) N N + a(1 - 2 m_NN) I: slowest a(1 - 2 m_NN), fastest 1 + a/3 + a(1 - 2 m_NN)."""
    a = ms.ALPHA
    out = {}
    rows, ver = mc.scan([synthetic(np.diag([1., -.5, -.5]))])
    r = rows[0]
    m = r["most_negative_slowest"]
    need(r["unstable_elements"] == 1 and r["min_slowest_c2"] < 0 and m["normal"] == [1., 0., 0.]
         and abs(m["value"]+a) <= 1e-15 and m["value"] == r["min_slowest_c2"],
         f"negative slowest not preserved as instability: {r}")
    need(r["max_lab_signal"] == r["max_fast_c"], "lab signal at rest differs from the fast speed")
    out["unstable (m_xx = 1)"] = dict(min_slowest_c2=r["min_slowest_c2"], expected=-a,
                                       unstable_pairs=r["unstable_pairs"], verified=ver["verified_elements"])
    k = 100.
    w = raises(mc.scan, [synthetic(np.diag([k, -k/2, -k/2]))])
    want = 1+a/3+a*(1-2*k)
    need(w["normal"] == [1., 0., 0.] and w["direction"] == mc.DIRECTIONS and w["element"] == 0
         and w["time"] == .0625 and w["mode"] == 2
         and w["value"] < 0 and abs(w["value"]-want) <= 1e-12,
         f"negative fastest through scan reported wrong: {w} (expected {want})")
    out["negative fastest (m_xx = 100)"] = dict(where=w, expected=want)
    v = np.zeros((1, 4, 3))
    v[0, 2, 1] = -np.inf
    w = raises(mc.scan, [synthetic(np.zeros((3, 3)), v)])
    need(w["element"] == 0 and w["value"] == -np.inf and w["time"] == .0625,
         f"nonfinite velocity reported wrong: {w}")
    out["nonfinite v"] = w
    return out


def receipt_drift():
    """Zero references are compared exactly: the old max(|b|, 1e-300) let a subnormal
    regenerated value against an exact 0 pass as a 1e-10 relative drift."""
    need(mc.drift({"t": [0., 2.], "s": "x"}, {"t": [0., 2.], "s": "x"}) == 0, "identical receipt drifts")
    need(mc.drift({"t": [-0., 2.]}, {"t": [0., 2.]}) == 0, "-0 and 0 differ")
    need(mc.drift({"t": [1., 2.+2e-9]}, {"t": [1., 2.]}) <= 1.1e-9, "relative drift misread")
    out = {}
    for got in (1e-310, 5e-307, 1e-300):
        try:
            mc.drift({"t": [got]}, {"t": [0.]})
        except Fail as exc:
            out[repr(got)] = str(exc)
        else:
            raise Fail(f"regenerated {got!r} against an exact 0 accepted")
    for bad in (np.nan, np.inf):
        try:
            mc.drift({"t": [float(bad)]}, {"t": [1.]})
        except Fail as exc:
            out[repr(bad)] = str(exc)
        else:
            raise Fail(f"nonfinite {bad} accepted")
    return out


def check():
    out = dict(fluid=with_alpha(0., fluid), linear=with_alpha(.3, linear),
               compressed=compressed(), planted=planted(), characteristics=characteristics(),
               scan_path=scan_path(), receipt_drift=receipt_drift())
    need(ms.ALPHA == 1/137.035999084, "ALPHA was not restored")
    print(out)
    print("PASS: fluid sqrt(J) with prestress, Hooke rest spectrum, compressed superluminal state,"
          " planted tangent and frame errors caught; negative fastest and nonfinite speeds stop with their"
          " location, negative slowest kept as instability, zero references exact")


if __name__ == "__main__":
    check()
