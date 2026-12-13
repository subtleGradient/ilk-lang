"""Frozen synthetic skew-only controls for PP 1847–1873, 421–425, 371–380.

Measure the linear A contribution to each operator. Neither the symmetric
response nor compatibility of a completed tensor follows from this test.
"""
from itertools import combinations

import numpy as np

from amt_inc_edge import inc_edge
from amt_sample import PLANES
from amt_transverse import step
from amt_transverse_check import wave


def history(n, amplitude, numerical):
    """Three samples centered at ct=1/8, separated by dx=1/n.

    Use two half-spacing steps per sample so centered time differences
    do not just reproduce the split scheme's one-step divergence identity.
    """
    h = 1/n
    if numerical:
        a = amplitude*wave(n, 0.)
        for _ in range(n//4 - 2):
            a = step(a, h/2, h)
    samples = []
    for offset in (-1, 0, 1):
        if not numerical:
            a = amplitude*wave(n, .125 + offset*h)
        elif offset != -1:
            a = step(step(a, h/2, h), h/2, h)
        # This periodic fixture depends only on x+y+z. A full x line
        # visits every grid phase; keep a halo for all three edge axes.
        samples.append(a[:, :, :4, :4].copy())
    return np.stack(samples, axis=1)


def residuals(samples, h):
    """Max absolute components over phases: div, cyclic, Inc x/y/z."""
    n = samples.shape[2]
    padded = np.take(samples, np.arange(-1, n+2), axis=2, mode="wrap")
    a = np.zeros((4, 4, *padded.shape[1:]))
    for (i, j), values in zip(PLANES, padded):
        a[i, j], a[j, i] = values, -values

    def diff(axis):
        lo = [1, slice(1, n+1), 1, 1]
        hi = lo.copy()
        lo[axis] = slice(0, n) if axis == 1 else 0
        hi[axis] = slice(2, n+2) if axis == 1 else 2
        return (a[(..., *hi)] - a[(..., *lo)])/(2*h)

    d = np.stack([diff(i) for i in range(4)])
    # Raise both slots for ∂_μ A^{μν}; leave all three cyclic terms lower.
    sign = np.array([-1., 1., 1., 1.])
    div = sum(sign[i]*d[i, i] for i in range(4))*sign[:, None]
    cyclic = np.stack([d[i, j, k] + d[j, k, i] + d[k, i, j]
                       for i, j, k in combinations(range(4), 3)])
    peaks = [np.max(abs(div)), np.max(abs(cyclic))]
    for axis in (1, 2, 3):
        widths = [4 if i == axis else 3 for i in (1, 2, 3)]
        edges = [inc_edge(a[..., x:x+widths[0], :widths[1], :widths[2]],
                          (h,)*4, axis) for x in range(n)]
        peaks.append(np.max(np.abs(edges)))
    return np.array(peaks)


def main():
    # Independent amplitude control, assuming the supplied chart is comoving.
    # PP 149–156, 190–203: if q=1, the signed margin is minus the
    # slip charge. This bounds a deficit; it does not set q or the frame.
    for n in (16, 32, 64):
        costs = []
        for amplitude in (1e-7, 5e-8, 2.5e-8):
            a = amplitude*wave(n, 0.)
            slip = np.sum(a[:3]**2, axis=0)*137.036**3
            costs.append(slip.max())
            np.testing.assert_allclose(slip.mean(), amplitude**2*137.036**3, rtol=2e-15, atol=0)
        np.testing.assert_array_equal(costs[:-1], 4*np.array(costs[1:]))
        np.testing.assert_allclose(costs[0], 2e-14*137.036**3, rtol=2e-15, atol=0)
        print(n, "peak conditional slip cost", costs)
    print("max |residual|: raised div, lower cyclic, edge Inc x/y/z")
    for numerical in (False, True):
        previous = None
        for n in (16, 32, 64):
            peaks = np.stack([residuals(history(n, 2.**-p, numerical), 1/n)
                              for p in (8, 9, 10)])
            print(f"{numerical=} {n=} amplitude=2^-8", peaks[0])
            if not (np.isfinite(peaks).all() and (peaks > 0).all()):
                raise AssertionError(peaks)
            np.testing.assert_array_equal(peaks[:-1], 2*peaks[1:])
            if previous is not None:
                ratios = previous/peaks
                print("spacing ratios", ratios[0])
                if not np.all((3.5 < ratios) & (ratios < 4.5)):
                    raise AssertionError(ratios)
            previous = peaks
    print("PASS: second-order spacing and exact linear amplitude scaling")


if __name__ == "__main__":
    main()
