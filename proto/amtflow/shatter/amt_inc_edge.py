"""Collocated weak Inc at a spatial edge (PP 371–380, 516–518).

This is a local diagnostic on smooth samples, not an update or a yield law.
"""
from itertools import combinations

import numpy as np

from amt_inc import _EPS, _ETA


def inc_edge(u, spacing, axis, *, start=1):
    """Return 4×4 upper Inc at the midpoint of edge start → start+1.

    Float64 lower u[γ,δ,ct,x,y,z], spacing in (ct,x,y,z) order. Supply
    four nodes along axis (1=x, 2=y, 3=z), three along each other axis.
    Default edge offsets are -1,0,1,2; for start=0 or 2 use the first or
    last interval of the four nodes without extending the box. Transverse
    offsets (including time) are -1,0,1. Only the axial line needs the
    two outer nodes. Each endpoint plane uses its center, six face and
    twelve two-axis neighbors: 40 sites total. No boundary extension.
    """
    if axis not in (1, 2, 3):
        raise ValueError("expected spatial axis 1, 2 or 3")
    if start not in (0, 1, 2):
        raise ValueError("edge must lie within the four samples")
    shape = (4, 4) + tuple(4 if a == axis else 3 for a in range(4))
    u = np.asarray(u)
    if u.shape != shape or u.dtype != np.float64:
        raise ValueError(f"expected float64 lower U of shape {shape}")
    h = np.asarray(spacing, dtype=np.float64)
    if h.shape != (4,) or not np.isfinite(h).all() or not (h > 0).all():
        raise ValueError("expected four finite positive spacings (ct,x,y,z)")
    if not np.isfinite(u).all():
        raise ValueError("nonfinite tensor sample")

    transverse = [a for a in range(4) if a != axis]
    planes = np.moveaxis(u, axis + 2, -1)

    def endpoints(*offsets):
        index = [1]*3
        for a, step in offsets:
            index[transverse.index(a)] += step
        return planes[(..., *index, slice(start, start+2))]

    def midpoint(values):
        return (values[..., 0] + values[..., 1]) / 2

    with np.errstate(all="raise"):
        d2 = np.empty((4,)*4)
        # Linearly interpolate (or extrapolate for a face interval) the
        # two centered curvatures to the target half step. Exact on cubics.
        v = planes[..., 1, 1, 1, :]
        mid = v[..., 2] - v[..., 1]
        left = mid - (v[..., 1] - v[..., 0])
        right = (v[..., 3] - v[..., 2]) - mid
        curvature = (1.5-start)*left + (start-.5)*right
        d2[axis, axis] = curvature / h[axis] / h[axis]
        v = endpoints()
        for a in transverse:
            plus, minus = endpoints((a, 1)), endpoints((a, -1))
            d2[a, a] = midpoint((plus - v) - (v - minus)) / h[a] / h[a]
            # Difference endpoint slopes directly: averaging node-centered
            # edge derivatives here would annihilate the alternating mode.
            slope = (plus - minus) / 2 / h[a]
            mixed = (slope[..., 1] - slope[..., 0]) / h[axis]
            d2[a, axis] = d2[axis, a] = mixed
        for a, b in combinations(transverse, 2):
            plus = endpoints((a, 1), (b, 1)) - endpoints((a, 1), (b, -1))
            minus = endpoints((a, -1), (b, 1)) - endpoints((a, -1), (b, -1))
            d2[a, b] = d2[b, a] = midpoint(plus - minus) / 4 / h[a] / h[b]

        result = np.einsum("magr,nbdr,r,abgd->mn", _EPS, _EPS, _ETA, d2) / 4
        if not np.isfinite(result).all():
            raise FloatingPointError("nonfinite edge incompatibility")
        return result
