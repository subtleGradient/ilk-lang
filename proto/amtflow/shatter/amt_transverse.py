"""PP 1847–1873, weak transverse indexed-equation control only.

Lower skew tensor planes [01,02,03,23,31,12,x,y,z] (six channels,
three grid axes). No independent physical fields. Periodic centered
differences and symmetric time splitting are our numerical choices.
"""
import numpy as np


def derivative(a, axis, dx):
    return (np.roll(a, -1, axis)-np.roll(a, 1, axis))/(2*dx)


def curl(a, dx):
    return np.stack([derivative(a[k], j, dx)-derivative(a[j], k, dx)
                     for j, k in ((1, 2), (2, 0), (0, 1))])


def step(skew, dct, dx):
    """Advance just the six skew entries, with time measured as ct.

    With e=A_0i and b=(A_23,A_31,A_12), cyclic closure gives b'=curl e.
    Raising indices for first-index divergence gives e'=-curl b.
    No update to the symmetric sector follows from this routine.
    """
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 3
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew tensor planes on a 3D grid")
    if not (np.isfinite(dx) and dx > 0 and np.isfinite(dct) and abs(dct)*np.sqrt(3) < 2*dx):
        raise ValueError("outside the periodic centered curl stability interval")
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        half = skew[3:] + (.5*dct)*curl(skew[:3], dx)
        mixed = skew[:3] - dct*curl(half, dx)
        spatial = half + (.5*dct)*curl(mixed, dx)
        return np.concatenate((mixed, spatial))
