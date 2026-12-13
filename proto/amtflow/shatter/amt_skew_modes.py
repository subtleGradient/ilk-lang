"""Centered periodic curl diagnostic for amt_transverse, not an evolution law.

Asymmetric Tensor Preprint §13.1, lines 1847–1873: raised divergence
and lower cyclic closure couple the skew triples in the weak-wave limit.
The stencil, FFT and squared sample norm are numerical choices here.
"""
import numpy as np


def _symbol(n):
    j = np.arange(n)
    null = (j == 0) | (2*j == n)
    signed = np.where(2*j > n, j-n, j)
    return np.where(null, 0., np.sin(2*np.pi*signed/n)), null


def fractions(skew, dx):
    """Split squared norm of [01,02,03,23,31,12] on a periodic xyz grid.

    Frozen = zero_frequency + checkerboard + longitudinal. Propagating
    means transverse at non-null symbol, not observed motion. Fractions
    are undefined for zero total norm. The input is never projected in place.
    """
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 3
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew tensor planes on a 3D grid")
    if not (np.isfinite(dx) and dx > 0):
        raise ValueError("expected positive finite grid spacing")
    scale = np.max(np.abs(skew))
    if scale == 0:
        raise ValueError("undefined fractions for zero skew norm")

    # i/dx cancels in the direction projector. Only simultaneous axis
    # zeros kill both curls; one Nyquist coordinate alone is insufficient.
    symbols, zeros = zip(*map(_symbol, skew.shape[1:]))
    q = np.ix_(*symbols)
    null = np.zeros(skew.shape[1:], dtype=bool)
    null[np.ix_(*zeros)] = True
    length = np.sqrt(sum(v*v for v in q))
    unit = [np.divide(v, length, out=np.zeros_like(length), where=~null) for v in q]
    checker = null.copy()
    checker[0, 0, 0] = False

    total = dc = alternating = longitudinal = propagating = 0.
    for triple in (skew[:3], skew[3:]):
        modes = np.fft.fftn(triple/scale, axes=(1, 2, 3))
        parallel = sum(v*a for v, a in zip(unit, modes))
        longitudinal += np.sum(np.abs(parallel)**2)
        for v, a in zip(unit, modes):
            power = np.abs(a)**2
            total += power.sum()
            dc += power[0, 0, 0]
            alternating += power[checker].sum()
            residual = a-v*parallel
            residual[null] = 0
            propagating += np.sum(np.abs(residual)**2)
    return dict(zero_frequency=float(dc/total),
                checkerboard=float(alternating/total),
                longitudinal=float(longitudinal/total),
                frozen=float((dc+alternating+longitudinal)/total),
                propagating=float(propagating/total))
