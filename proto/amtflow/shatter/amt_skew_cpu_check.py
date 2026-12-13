"""Synthetic parity and warm timings only. Target exact bits; fallback
per-entry tolerance 1e-13 absolute plus 1e-13 relative to NumPy.
"""
import platform
from statistics import median
from time import perf_counter

import numpy as np

from amt_skew_cpu import evolve
from amt_transverse import step


def reference(a, dct, dx, steps):
    for _ in range(steps):
        a = step(a, dct, dx)
    return a


def timed(fn, args, repeats):
    times = []
    for _ in range(repeats):
        start = perf_counter()
        result = fn(*args)
        times.append(perf_counter()-start)
    return result, median(times)


def check(a, dct, dx, steps, repeats=1):
    before = a.copy()
    args = a, dct, dx, steps
    expected, ref = timed(reference, args, repeats)
    got, cpu = timed(evolve, args, repeats)
    assert not np.shares_memory(got, a) and got.dtype == np.float64
    np.testing.assert_array_equal(a, before)
    different = np.count_nonzero(got.view(np.uint64) != expected.view(np.uint64))
    print(a.shape[1:], steps, "steps, bit-different entries", different,
          "max abs", np.max(abs(got-expected)),
          f"NumPy {ref:.6f}s CPU {cpu:.6f}s speedup {ref/cpu:.2f}x")
    np.testing.assert_allclose(got, expected, rtol=1e-13, atol=1e-13, equal_nan=False)


if __name__ == "__main__":
    print(platform.platform(), "NumPy", np.__version__)
    rng = np.random.default_rng(1847)
    a = np.zeros((6, 3, 4, 5))
    a[1, 0, 0, 0] = 1.
    evolve(a, .25, 1., 1)  # exclude compilation
    check(a, .25, 1., 1)
    check(a, 0., 1., 0)
    check(rng.standard_normal((6, 7, 13, 9))[:, ::-1], -.38, .37, 31)
    for bad in (a.astype(np.float32), a[:, :2], a[:5], a+np.nan):
        with np.testing.assert_raises(ValueError):
            evolve(bad, .25, 1., 1)
    for args in ((1.2, 1., 1), (.25, 0., 1), (.25, 1., -1)):
        with np.testing.assert_raises(ValueError):
            evolve(a, *args)
    with np.testing.assert_raises(FloatingPointError):
        evolve(a*np.finfo(float).max, .01, .1, 1)
    for n in (64, 96):
        check(rng.standard_normal((6, n, n, n)), .13, .31, 8, repeats=3)
