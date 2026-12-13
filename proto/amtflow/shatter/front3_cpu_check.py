"""Synthetic spatial checks only. Require finite, exact equality before timing."""
import platform
from statistics import median
from timeit import repeat

import numpy as np

if __package__:
    from . import front3, front3_cpu
else:
    import front3
    import front3_cpu


def compare(u, s):
    before = u.copy()
    expected = front3.acceleration(u, s)
    actual = front3_cpu.acceleration(u, s)
    np.testing.assert_array_equal(u, before)
    if actual.dtype != np.float64 or not np.isfinite(actual).all():
        raise AssertionError("expected finite float64")
    np.testing.assert_array_equal(actual, expected)


def fixtures(rng):
    s = front3.Setup(n=7, dx=.7)
    xyz = np.indices((s.n,)*3, dtype=float)
    u = np.zeros((s.n,)*3 + (3,))
    yield u, s
    for i in range(3):
        for j in range(3):
            u.fill(0)
            u[..., j] = xyz[i]*xyz[j]
            yield u, s
        for face in (0, -1):
            u.fill(0)
            plane = u.swapaxes(0, i)[face]
            plane[:] = rng.standard_normal(plane.shape)
            yield u, s
    for n in (5, 8, 17):
        u = rng.standard_normal((n,)*3 + (3,))
        yield u[::-1, :, :, ::-1], front3.Setup(n=n, dx=.375)


def main():
    print(platform.system(), platform.machine(), "numpy", np.__version__)
    rng = np.random.default_rng(713)
    for count, (u, s) in enumerate(fixtures(rng), 1):
        compare(u, s)
    print(count, "fixtures exact")
    for n, calls in ((33, 20), (65, 5), (129, 1)):
        s = front3.Setup(n=n, dx=.9)
        u = rng.standard_normal((n,)*3 + (3,))
        compare(u, s)
        rates = []
        for fn in (front3.acceleration, front3_cpu.acceleration):
            seconds = median(repeat(lambda: fn(u, s), number=calls, repeat=5))/calls
            rates.append((n-2)**3 / seconds / 1e6)
        print(f"n={n} exact; M interior nodes/s: numpy={rates[0]:.3f} "
              f"cpu={rates[1]:.3f} speedup={rates[1]/rates[0]:.2f}x")


if __name__ == "__main__":
    main()
