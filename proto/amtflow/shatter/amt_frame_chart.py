"""Experimental d chart; NOT interchangeable with amt_sample's q arrays.

Float64 planes: d=1/q-q, raised symmetric p=S^0i, six lower skew
entries in amt_sample.PLANES order. All trailing axes index samples.
"""
import numpy as np

from amt_sample import PLANES, _array


def _parts(samples):
    a = _array(samples, (10,))
    d, p = a[0], a[1:4]
    if np.any(d < 0):
        raise ValueError("negative projector coefficient")
    if np.any((d == 0) & np.any(p != 0, axis=0)):
        raise ValueError("flat symmetric sector cannot carry mixed momentum")
    return d, p, a[4:]


def _inverse_q(d):
    half = .5*d
    return np.hypot(1., half) + half


def compliance(samples):
    """Return q and its deficit independently; either can round to one."""
    with np.errstate(all="raise"):
        d, _, _ = _parts(samples)
        r = _inverse_q(d)
        return 1/r, d/(1+r)


def _weight(d, p):
    # Positive root of k²-dk-|p|²=0. Never square the mixed entries.
    half = .5*d
    return half + np.hypot(half, np.hypot.reduce(p, axis=0))


def frame(samples):
    """Return the pair (rounded beta components, timelike margin).

    Only the second output resolves 1-|beta|² near the light cone.
    The rounded vector alone need not have norm strictly below one.
    """
    with np.errstate(all="raise"):
        d, p, _ = _parts(samples)
        if np.any(d == 0):
            raise ValueError("flat symmetric sector does not select a frame")
        k = _weight(d, p)
        return p/k, d/k


def lower(samples):
    """Materialize lower entries for inspection, not lossless storage."""
    with np.errstate(all="raise"):
        d, p, skew = _parts(samples)
        r = _inverse_q(d)
        k = _weight(d, p)
        # At exact flatness the entire rank term vanishes, not a frame choice.
        ratio = np.divide(p, k, out=np.zeros_like(p), where=d != 0)
        u = np.empty((4, 4, *d.shape))
        u[0, 1:] = u[1:, 0] = -p
        u[0, 0] = np.sum(p*ratio, axis=0) - 1/r
        for i in range(3):
            u[i+1, i+1] = r + p[i]*ratio[i]
            for j in range(i):
                u[i+1, j+1] = u[j+1, i+1] = p[i]*ratio[j]
        for value, (i, j) in zip(skew, PLANES):
            u[i, j] += value
            u[j, i] -= value
        return u
