"""Test the full edge residual against the restricted lower i0 identity.

Given identical past and present plus a change in U_i0 alone on the
future slice, PP 374–377 gives 4 Z = M - I tr M at the midpoint,
M_ab = ∂a∂0 U_b0. Only one row of M uses the two adjacent edge nodes.
This checks the measurement, not the admissibility of the histories.
"""
from itertools import product

import numpy as np

from amt_sample import lower
from amt_inc_edge import inc_edge
from amt_step_check import candidates


def measure(u, spacing, axis, start):
    slices = [slice(i-1, i+2) for i in start]
    origin = min(max(start[axis]-1, 0), u.shape[axis+3]-4)
    slices[axis] = slice(origin, origin+4)
    return inc_edge(u[(..., *slices)], spacing, axis+1, start=start[axis]-origin)


def history(shape, mask, component):
    _, base = candidates(20)
    base[1:4] = base[4:7] = np.roll(base[1:4], component)
    a = np.broadcast_to(base[:, None, None, None, None], (10, 3, *shape)).copy()
    a[1:7, 2, 1:-1, 1:-1, 1:-1] *= np.where(mask, -1., 1.)
    u = lower(a)
    diff = u[:, :, 2] - u[:, :, 0]
    np.testing.assert_array_equal(diff[0], 0.)
    np.testing.assert_array_equal(diff[:, 1:], 0.)
    return u


def check(shape, mask, component, spacing):
    u = history(shape, mask, component)
    count = np.zeros(3, dtype=int)
    peaks = np.zeros(3)
    error = 0.
    for axis in range(3):
        ranges = [range(1, n-1) for n in shape]
        ranges[axis] = range(shape[axis]-1)
        for start in product(*ranges):
            end = list(start)
            end[axis] += 1
            y = measure(u, spacing, axis, start)
            z = y[1:, 1:]
            observed = 4*z[axis].copy()
            observed[axis] -= 2*np.trace(z)
            w = u[1:, 0, 2]
            target = (w[(slice(None), *end)]-w[(slice(None), *start)])/(2*spacing[0]*spacing[axis+1])
            if not np.isfinite(y).all():
                raise ArithmeticError((axis, start))
            error = max(error, float(np.max(abs(observed-target))))
            peaks[axis] = max(peaks[axis], np.max(abs(y)))
            count[axis] += 1
    if error > 1e-18 or not np.all((peaks > 0) == mask.any()):
        raise AssertionError((shape, component, peaks, error))
    return count, peaks, error


def gradient_control():
    # ΔU_{γδ} = ∂γ fδ for a single nonzero f2. Inc is identically
    # zero because the first epsilon contracts commuting derivatives.
    # Compare a common interior midpoint as all four spacings shrink.
    k = np.array([1., -2., 3., 4.])
    previous = None
    for h in (.125, .0625, .03125, .015625):
        peak = 0.
        for axis in range(3):
            coords = np.indices((3, 7, 7, 7), dtype=float)
            coords[0] -= 1
            coords[1:] -= 3
            coords[axis+1] -= .5
            wave = np.cos(h*np.einsum("i,i...->...", k, coords))
            u = np.zeros((4, 4, *wave.shape))
            u[:, 2] = k[:, None, None, None, None]*wave
            y = measure(u, (h,)*4, axis, (3, 3, 3))
            peak = max(peak, float(np.max(abs(y))))
        print("compatible gradient", h, "peak", peak)
        if not np.isfinite(peak) or (previous is not None and peak*2**1.9 > previous):
            raise AssertionError("compatible gradient did not converge at order 1.9")
        previous = peak


def main():
    gradient_control()
    rng = np.random.default_rng(352)
    for shape in ((5, 5, 5), (6, 6, 6), (5, 6, 7)):
        inside = tuple(n-2 for n in shape)
        odd = np.zeros(inside, dtype=bool)
        odd[::2, ::2, ::2] = True
        for name, mask in (("constant", np.zeros_like(odd)), ("odd", odd),
                           ("random", rng.random(inside) < .5)):
            spacing = (.5, 1., 1., 1.) if name != "random" else (.25, .5, .75, 1.25)
            results = [check(shape, mask, c, spacing) for c in range(3)]
            print(shape, name, "edges/axis", results[0][0], "peak", max(max(r[1]) for r in results),
                  "max error", max(r[2] for r in results))


if __name__ == "__main__":
    main()
