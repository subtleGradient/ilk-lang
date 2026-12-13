"""Frozen synthetic parity and end-to-end benchmark for amt_gpu."""
from statistics import median
from time import perf_counter

import numpy as np

from amt_gpu import evolve, samples
from amt_transverse import step


def compare(a, h, steps, repeats=1):
    before = a.copy()
    start = perf_counter()
    ref = a
    for _ in range(steps):
        ref = step(ref, h, .73)
    cpu = perf_counter()-start
    times = []
    for _ in range(repeats):
        start = perf_counter()
        actual = evolve(a, h, .73, steps)
        times.append(perf_counter()-start)
        np.testing.assert_array_equal(a, before)
        np.testing.assert_array_equal(actual, ref, strict=True)
    print(a.shape, h, steps, "max_abs", np.max(np.abs(actual-ref)),
          "numpy_s", cpu, "gpu_s", times, "median_s", median(times), flush=True)


def main():
    rng = np.random.default_rng(131)
    for channel in range(6):
        a = np.zeros((6, 3, 5, 7))
        a[channel, 0, -1, 0] = 1
        compare(a, .27, 1)
    a = rng.normal(size=(6, 17, 19, 23))[:, ::-1]
    snapshots = list(samples(a, .27, .73, 9, stride=4))
    for got, n in zip(snapshots, (4, 8, 9), strict=True):
        ref = a
        for _ in range(n):
            ref = step(ref, .27, .73)
        np.testing.assert_array_equal(got, ref, strict=True)
    for h, steps in ((.27, 0), (-.27, 9), (.27, 64)):
        compare(a, h, steps)
    for h, dx, steps in ((1.2, 1., 1), (.1, 0., 1), (.1, 1., -1)):
        with np.testing.assert_raises(ValueError):
            evolve(a, h, dx, steps)
    a[0, 0, 0, 0] = np.nan
    with np.testing.assert_raises(ValueError):
        evolve(a, .1, 1., 1)
    a.fill(0)
    a[0, 0, 0, 0] = np.finfo(float).max
    with np.testing.assert_raises(FloatingPointError):
        evolve(a, .1, .2, 2)
    for n in (64, 128):
        compare(rng.normal(size=(6, n, n, n)), .27, 16, 3)


if __name__ == "__main__":
    main()
