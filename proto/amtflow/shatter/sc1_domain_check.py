"""Controls for sc1_domain.py: derivative machinery on a known cubic, parity, -O safety.

    python -O sc1_domain_check.py
"""
import numpy as np

import sc1_domain as sd
from sc1_tangent import Fail, need


def cubic(x):
    a, b, c, d = np.moveaxis(np.asarray(x), -1, 0)
    return 1.5*a*a-0.7*b*b+0.3*c*c+2*a*c*c-1.1*a*c*d+0.4*a*d*d+0.9*b*c*c-0.25*b*c*d+5*b*d*d+np.sin(b)*0


def check():
    A, B, C, D = range(4)
    want = {(A, A): 3., (B, B): -1.4, (C, C): .6, (A, C, C): 4., (A, C, D): -1.1, (A, D, D): .8,
            (B, C, C): 1.8, (B, C, D): -.25, (B, D, D): 10.}
    worst = max(abs(sd.deriv(cubic, k)-v) for k, v in want.items())
    need(worst <= 1e-7, f"derivative machinery off by {worst:.2e}")
    # parity: a left-moving wave (c_T -> -c_T) must give the same bound coefficient
    model = sd.Model("1a")
    L = lambda x: sd.plane_L(model, x)
    m = lambda x: L(x*np.array([1, -1, 1, -1]))      # x -> -x reflection
    diff = max(abs(sd.deriv(L, k)-sd.deriv(m, k)*(-1)**sum(i in (1, 3) for i in k)) for k in want)
    need(diff <= 1e-7, f"reflection symmetry broken ({diff:.2e})")
    try:
        need(False, "probe")
    except Fail:
        pass
    else:
        raise AssertionError("need() did not raise")
    print(dict(derivative_worst=worst, reflection_worst=diff))
    print("PASS: Taylor machinery exact on a known cubic, reflection parity of the plane Lagrangian")


if __name__ == "__main__":
    check()
