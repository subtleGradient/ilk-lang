"""D6 split regression and 96³ throughput; see GPU-ORDER6.md."""
from statistics import median
from time import perf_counter

import numpy as np

import amt_gpu
import amt_skew_order6 as cpu
from amt_gpu_order4_check import errors
from amt_gpu_space import modes


def guards():
    theta = np.arccos(1 - 2.5**(1/3))
    symbol = 1.5*np.sin(theta) - .3*np.sin(2*theta) + np.sin(3*theta)/30
    np.testing.assert_allclose(cpu.CFL, 2/(np.sqrt(3)*symbol), atol=0, rtol=2e-15)
    a = np.zeros((6, 7, 7, 7))
    for sign in (-1, 1):
        for h in (cpu.CFL, 1.01*cpu.CFL):
            with np.testing.assert_raises(ValueError):
                amt_gpu.evolve(a, sign*h, 1., 1, order=6)
        amt_gpu.evolve(a, sign*np.nextafter(cpu.CFL, 0.), 1., 1, order=6)
    for axis in range(1, 4):
        with np.testing.assert_raises(ValueError):
            amt_gpu.evolve(a.take(range(6), axis), .1, 1., 1, order=6)
    with np.testing.assert_raises(ValueError):
        amt_gpu.evolve(a, .1, 1., 1, order=8)
    with np.testing.assert_raises_regex(ValueError, "signed kernel indexing"):
        amt_gpu.evolve(np.broadcast_to(0., (6, 1024, 1024, 1024)), .1, 1., 1, order=6)
    a[0, 0, 0, 0] = np.nan
    with np.testing.assert_raises(ValueError):
        amt_gpu.evolve(a, .1, 1., 1, order=6)
    print("guards PASS, strict CFL", cpu.CFL)


def parity(rng):
    for shape in ((7, 9, 11), (17, 19, 23)):
        initial = rng.normal(size=(6, *shape))[:, ::-1]
        original = initial.copy()
        dx = .73
        for h in (.25*dx, -.99*cpu.CFL*dx):
            ref = initial
            snapshots = list(amt_gpu.samples(initial, h, dx, 17, stride=8, order=6))
            for steps, actual in zip((8, 8, 1), snapshots, strict=True):
                for _ in range(steps):
                    ref = cpu.step(ref, h, dx)
                np.testing.assert_array_equal(actual, ref, strict=True)
            np.testing.assert_array_equal(initial, original, strict=True)
    print("noncubic parity PASS")


def stability(rng):
    initial = rng.normal(size=(6, 16, 16, 16))
    h = .99*cpu.CFL
    norm = np.linalg.norm(initial)
    peak = 0.
    for final in amt_gpu.samples(initial, h, 1., 128, stride=1, order=6):
        peak = max(peak, np.linalg.norm(final)/norm)
    back = amt_gpu.evolve(final, -h, 1., 128, order=6)
    reversal = np.linalg.norm(back-initial)/norm
    print("peak relative norm", peak, "reversal", reversal)
    if not (peak < 8 and reversal <= 1e-11):
        raise AssertionError("near-limit stability or reversal failed")


def benchmark():
    n = 96
    initial, exact = modes(n, 0), modes(n, .25)
    for order in (4, 6):
        amt_gpu.evolve(initial, .25/n, 1/n, 1, order=order)
        runs = []
        for _ in range(3):
            start = perf_counter()
            result = amt_gpu.evolve(initial, .25/n, 1/n, n, order=order)
            runs.append(perf_counter()-start)
        print("order", order, runs, "median Mcell-steps/s", n**4/median(runs)/1e6)
        if not np.all(errors(result, exact) < .001):
            raise AssertionError("signed mode check failed")


if __name__ == "__main__":
    rng = np.random.default_rng(641)
    guards()
    parity(rng)
    stability(rng)
    benchmark()
    print("PASS")
