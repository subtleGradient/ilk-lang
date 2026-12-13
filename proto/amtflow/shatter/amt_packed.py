"""Seven float64 values per supplied comoving sample (PP §§1–3).

This is a lower-tensor view, not an inverse for the primitive fields.
"""
from numbers import Integral
from typing import NamedTuple

import numpy as np


# Signed channel indices for U_ij. Diagonals handled separately.
_SKEW = ((0, -1, -2, -3), (1, 0, -6, 5), (2, 6, 0, -4), (3, -5, 4, 0))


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
        raise ValueError("nonfinite rest input")
    return a


def _norm2(v):
    return np.einsum("...i,...i->...", v, v)


def pack(m, f, layout="soa"):
    """Accept amt_channels Medium and Fields with broadcastable sample axes.

    Vectors end in xyz. C-order output is (7, *grid) for soa or (*grid, 7)
    for aos. Channels: q, α slip/c, α tp Ω in yz,zx,xy order.
    """
    if layout not in ("soa", "aos"):
        raise ValueError("layout must be soa or aos")
    c, alpha, tp = _real((m.c, m.alpha, m.tp))
    if min(c, alpha, tp) <= 0:
        raise ValueError("positive c, alpha and tp required")
    v0, lam = _real(f.v0), _real(f.lam)
    dh, slip, dl, db = map(_real, (f.longitudinal, f.slip, f.dl, f.db))
    vectors = (dh, slip, dl, db)
    if any(v.shape[-1:] != (3,) for v in vectors):
        raise ValueError("rest vectors must end in three components")
    shape = np.broadcast_shapes(v0.shape, lam.shape, *(v.shape[:-1] for v in vectors))
    with np.errstate(over="raise", invalid="raise", divide="raise", under="raise"):
        # PP 149–155: use |λ dβ| directly, even when dλ vanishes.
        bulk = v0**2 + _norm2(dh)
        shear = _norm2(slip) + _norm2(lam[..., None] * db)
        q = 1 - bulk/c**2 - shear/(alpha*c**2)
        bad = ~((q > 0) & (q <= 1))
        if np.any(bad):
            index = np.unravel_index(np.argmax(bad), q.shape)
            raise ValueError(f"outside subcritical domain: q={q[index]} at {index}")
        data = np.empty((7, *shape) if layout == "soa" else (*shape, 7))
        channels = np.moveaxis(data, 0, -1) if layout == "soa" else data
        channels[..., 0] = q
        channels[..., 1:4] = alpha * slip / c
        channels[..., 4:] = alpha * tp * np.cross(dl, db)
    data.flags.writeable = False
    return Packed(data, layout)
