"""Matched spatial-order checks for the indexed weak skew control."""
from statistics import median
from time import perf_counter

import numpy as np

import amt_gpu
import amt_skew_order4 as cpu
from amt_gpu_space import modes


def parity():
    rng = np.random.default_rng(412)
    for shape in ((5, 7, 9), (17, 19, 23)):
        initial = rng.normal(size=(6, *shape))[:, ::-1]
        original = initial.copy()
        dx = .73
        for h in (.25*dx, -.99*cpu.CFL*dx):
            results = list(amt_gpu.samples(initial, h, dx, 17, stride=8, order=4))
            ref = initial
            for count, actual in zip((8, 8, 1), results, strict=True):
                for _ in range(count):
                    ref = cpu.step(ref, h, dx)
                np.testing.assert_array_equal(actual, ref, strict=True)
            np.testing.assert_array_equal(initial, original, strict=True)
    for h in (cpu.CFL, -cpu.CFL, .9, -.9):
        with np.testing.assert_raises(ValueError):
            amt_gpu.evolve(initial, h, 1., 1, order=4)
    for axis in range(1, 4):
        with np.testing.assert_raises(ValueError):
            amt_gpu.evolve(initial.take(range(4), axis), .1, 1., 1, order=4)
    with np.testing.assert_raises(ValueError):
        amt_gpu.evolve(initial, .1, 1., 1, order=3)
    huge = np.broadcast_to(0., (6, 1024, 1024, 1024))
    with np.testing.assert_raises_regex(ValueError, "signed kernel indexing"):
        amt_gpu.evolve(huge, .1, 1., 1, order=4)
    print("D4 noncubic parity and guards PASS")


def errors(actual, exact):
    # A01 and A03 isolate the two modes; compare their signed Fourier phases.
    n = actual.shape[1]
    x, y, z = np.ogrid[:n, :n, :n]
    phases = []
    for plane, cycles in ((0, x+y+z), (2, 2*x-y+z)):
        basis = np.exp((-2j*np.pi/n)*cycles)
        got = np.sum(actual[plane]*basis)
        target = np.sum(exact[plane]*basis)
        phases.append(np.angle(got*target.conjugate()))
    delta = actual-exact
    print("signed extrema", delta.min(), delta.max(), "phase rad", *phases)
    return np.abs([np.max(np.abs(delta)), *phases])


def matched(n):
    initial, exact = modes(n, 0), modes(n, .25)
    times = {2: [], 4: []}
    outputs = {}
    for order in (2, 4, 4, 2, 2, 4):
        start = perf_counter()
        result = amt_gpu.evolve(initial, .25/n, 1/n, n, order=order)
        times[order].append(perf_counter()-start)
        outputs[order] = result
    scores = {}
    for order, runs in times.items():
        print(n, order, runs, "median Mcell-steps/s", n**4/median(runs)/1e6)
        scores[order] = errors(outputs[order], exact)
    if not np.all(scores[4] < scores[2]):
        raise AssertionError("D4 did not improve all three errors")


if __name__ == "__main__":
    parity()
    amt_gpu.evolve(modes(8, 0), .25/8, 1/8, 1)
    for size in (32, 64, 128):
        matched(size)
    print("PASS")
