"""Seven float64 tensor coordinates in a known comoving frame (PP §3)."""
from numbers import Integral
from typing import NamedTuple

import numpy as np


# Signed channel indices for U_ij. Diagonals handled separately.
_SKEW = ((0, 1, 2, 3), (-1, 0, 6, -5), (-2, -6, 0, 4), (-3, 5, -4, 0))


class Packed(NamedTuple):
    data: np.ndarray
    layout: str

    def _channel(self, k):
        return self.data[k] if self.layout == "soa" else self.data[..., k]

    @property
    def q(self):
        return self._channel(0)

    def component(self, i, j):
        """Read one covariant component across the sample grid; 0=t, 1..3=x,y,z."""
        if any(not isinstance(k, Integral) or isinstance(k, bool) or not 0 <= k < 4
               for k in (i, j)):
            raise ValueError("matrix indices must be integers in 0..3")
        if i == j:
            return -self.q if i == 0 else np.reciprocal(self.q)
        k = _SKEW[i][j]
        value = self._channel(abs(k))
        return -value if k < 0 else value


def _real(value):
    if np.iscomplexobj(value):
        raise ValueError("real samples required")
    a = np.asarray(value, dtype=np.float64)
    if not np.isfinite(a).all():
        raise ValueError("nonfinite tensor input")
    return a


def pack(q, u01, u02, u03, u23, u31, u12, *, layout="soa"):
    """Pack q = -U00 and six signed covariant entries on broadcastable grids.

    C-order output is (7, *grid) for soa or (*grid, 7) for aos.
    The caller supplies the rest frame; there is no frame inference.
    """
    if layout not in ("soa", "aos"):
        raise ValueError("layout must be soa or aos")
    q = _real(q)
    bad = (q <= 0) | (q > 1)
    if np.any(bad):
        index = np.unravel_index(np.argmax(bad), q.shape)
        raise ValueError(f"outside subcritical domain: q={q[index]} at {index}")
    with np.errstate(over="raise"):
        try:
            np.reciprocal(q)
        except FloatingPointError as exc:
            raise ValueError(f"unrepresentable reciprocal for q={q.min()}") from exc
    samples = np.broadcast_arrays(q, *map(_real, (u01, u02, u03, u23, u31, u12)))
    data = np.empty((7, *samples[0].shape) if layout == "soa" else (*samples[0].shape, 7))
    np.stack(samples, axis=0 if layout == "soa" else -1, out=data)
    data.flags.writeable = False
    return Packed(data, layout)


def pack_matrix(u, layout="soa"):
    """Require exact skew and reciprocal identities after float64 conversion.

    For independently rounded diagonals, supply the seven coordinates explicitly.
    """
    u = _real(u)
    if u.shape[-2:] != (4, 4):
        raise ValueError("expected (..., 4, 4) rest matrices")
    pairs = ((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2))
    for i, j in pairs:
        if not np.array_equal(u[..., i, j], -u[..., j, i]):
            raise ValueError(f"non-skew pair {i},{j}")
    view = pack(-u[..., 0, 0], *(u[..., i, j] for i, j in pairs), layout=layout)
    spatial = view.component(1, 1)
    for i in range(1, 4):
        if not np.array_equal(u[..., i, i], spatial):
            raise ValueError(f"non-reciprocal diagonal {i}")
    return view
