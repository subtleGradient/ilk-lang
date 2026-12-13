"""Local weak-field incompatibility (Asymmetric Tensor Preprint.tex:371–380).

PP 516–518 distinguishes compatible background from yield. This measures
the linearized operator; it neither imposes compatibility nor advances U.
"""
from itertools import combinations, permutations

import numpy as np


_EPS = np.zeros((4,)*4)
for p in permutations(range(4)):
    _EPS[p] = (-1)**sum(i > j for i, j in combinations(p, 2))
_ETA = np.array([-1., 1., 1., 1.])


def inc(u, spacing):
    """Return upper Inc^{μν} at the center, in inverse length squared.

    u[γ,δ,ct,x,y,z] is float64 lower U in one common frame on a regular
    3×3×3×3 neighborhood. Spacings follow the sample axes, with h₀ = c Δt.
    Centered second differences are second-order accurate for smooth U.
    """
    u = np.asarray(u)
    h = np.asarray(spacing, dtype=np.float64)
    if u.shape != (4, 4, 3, 3, 3, 3) or u.dtype != np.float64:
        raise ValueError("expected float64 lower U of shape (4,4,3,3,3,3)")
    if h.shape != (4,) or not np.isfinite(h).all() or not (h > 0).all():
        raise ValueError("expected four finite positive spacings (ct,x,y,z)")
    if not np.isfinite(u).all():
        raise ValueError("nonfinite tensor sample")

    def sample(*offsets):
        index = [1]*4
        for axis, step in offsets:
            index[axis] += step
        return u[(..., *index)]

    # Constant η cancels in every difference. Keep both derivative orders
    # because the two epsilon slots carry distinct ordered strain indices.
    with np.errstate(all="raise"):
        d2 = np.empty((4,)*4)
        center = sample()
        for a in range(4):
            plus = sample((a, 1)) - center
            minus = center - sample((a, -1))
            d2[a, a] = (plus - minus) / h[a] / h[a]
            for b in range(a):
                plus = sample((a, 1), (b, 1)) - sample((a, 1), (b, -1))
                minus = sample((a, -1), (b, 1)) - sample((a, -1), (b, -1))
                d2[a, b] = d2[b, a] = (plus - minus) / 4 / h[a] / h[b]

        result = np.einsum("magr,nbdr,r,abgd->mn", _EPS, _EPS, _ETA, d2) / 4
        if not np.isfinite(result).all():
            raise FloatingPointError("nonfinite center incompatibility")
        return result
