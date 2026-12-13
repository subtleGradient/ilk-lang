"""Time-exact numerical control for amt_transverse's periodic centered curl.

Asymmetric Tensor Preprint 1847–1873 and 701: raised divergence and
lower cyclic closure, restricted to the weak indexed evolution equations.
"""
import operator

import numpy as np


def _symbol(n):
    q = np.sin(2*np.pi*np.fft.fftfreq(n))
    if n % 2 == 0:
        q[n//2] = 0  # centered difference annihilates alternating samples
    return q


def evolve(skew, dct, dx, steps):
    """Advance lower [01,02,03,23,31,12] by steps*dct, without splitting."""
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 3
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew tensor planes on a 3D grid")
    steps = operator.index(steps)
    if not (np.isfinite(dx) and dx > 0 and np.isfinite(dct) and steps >= 0):
        raise ValueError("expected positive dx, finite dct and nonnegative steps")
    if not steps or not dct:
        return skew.copy()

    with np.errstate(over="raise", divide="raise", invalid="raise"):
        q = np.stack(np.meshgrid(*map(_symbol, skew.shape[1:]), indexing="ij"))
        norm = np.linalg.norm(q, axis=0)
        # At zero symbol the entire generator vanishes; leave q exactly zero.
        np.divide(q, norm, where=norm != 0, out=q)
        phase = norm * (float(dct)*steps/dx)
        sine = np.sin(phase)
        versine = 2*np.sin(phase/2)**2

        # C = i q_hat cross. C² projects onto the active transverse plane.
        # For e'=-curl b, b'=curl e the normalized generator squares to
        # -diag(C²,C²). Add only increments, retaining both longitudinal parts.
        def C(a):
            return 1j*np.cross(q, a, axis=0)

        axes = (1, 2, 3)
        modes = np.fft.fftn(skew, axes=axes)
        ce, cb = C(modes[:3]), C(modes[3:])
        modes[:3] -= sine*cb + versine*C(ce)
        modes[3:] += sine*ce - versine*C(cb)
        result = np.fft.ifftn(modes, axes=axes).real.copy()
        if not np.isfinite(result).all():
            raise FloatingPointError("nonfinite Fourier evolution")
        return result
