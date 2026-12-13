"""Fixed-contour velocity diagnostic (CM 182–187), not displacement (141–151)."""
import math
from numbers import Integral, Real

import numpy as np


def loop(v, dx, x0, x1, y, z0, z1):
    """Signed trapezoidal integral on inclusive XZ nodes, normal +y.

    v[x, y, z, component] is nodal velocity. Only tangential boundary
    samples enter this fixed contour; it does not track a material path.
    """
    v = np.asarray(v)
    if v.ndim != 4 or v.shape[-1] != 3 or v.dtype.kind not in "iuf":
        raise ValueError("expected real velocity with shape (nx, ny, nz, 3)")
    if not isinstance(dx, Real) or isinstance(dx, bool) or not math.isfinite(dx) or dx <= 0:
        raise ValueError("dx must be positive and finite")
    nodes = (x0, x1, y, z0, z1)
    if any(not isinstance(i, Integral) or isinstance(i, bool) for i in nodes):
        raise ValueError("node indices must be integers")
    x0, x1, y, z0, z1 = map(int, nodes)
    nx, ny, nz, _ = v.shape
    if not (0 <= x0 < x1 < nx and 0 <= y < ny and 0 <= z0 < z1 < nz):
        raise ValueError(f"invalid rectangle {nodes} for grid {v.shape[:3]}")

    # +z, +x, -z, -x gives d_z v_x - d_x v_z by Stokes.
    edges = ((1, v[x0, y, z0:z1+1, 2]), (1, v[x0:x1+1, y, z1, 0]),
             (-1, v[x1, y, z0:z1+1, 2]), (-1, v[x0:x1+1, y, z0, 0]))
    if any(not np.isfinite(edge).all() for _, edge in edges):
        raise ValueError(f"nonfinite tangential velocity on rectangle {nodes}")
    total = math.fsum(sign * float(value) * (.5 if i in (0, len(edge)-1) else 1.)
                      for sign, edge in edges for i, value in enumerate(edge))
    result = float(dx) * total
    if not math.isfinite(result):
        raise ArithmeticError(f"nonfinite integral on rectangle {nodes}")
    return result
