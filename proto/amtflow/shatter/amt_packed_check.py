"""Frozen synthetic parity against exact rest samples, then optional read timings."""
import argparse
from fractions import Fraction as Q
from statistics import median
from time import perf_counter
import unittest

import numpy as np

import amt_channels as exact
from amt_packed import pack, pack_matrix


M = exact.Medium(3, 2, Q(1, 137), 2)
ZERO = (0, 0, 0)
REST = exact.Fields(0, ZERO, ZERO, 0, ZERO, ZERO)
FULL = exact.Fields(Q(1, 3), (0, Q(-1, 4), 1), (Q(1, 20), Q(-1, 25), Q(1, 40)),
                    Q(1, 50), (2, -1, 3), (1, 5, 1))
LAYOUTS = ("aos", "soa")


class Parity(unittest.TestCase):
    def test_grid(self):
        cases = (REST, FULL, FULL._replace(dl=ZERO), FULL._replace(lam=0),
                 FULL._replace(dl=FULL.db, db=FULL.dl), FULL._replace(dl=(1, 2, 3)))
        shape = (2, 1, 3)
        matrices = np.array([exact.lower(M, exact.forward(M, f)) for f in cases],
                            dtype=float).reshape(shape + (4, 4))
        pairs = ((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2))
        expected = np.stack([-matrices[..., 0, 0], *(matrices[..., i, j] for i, j in pairs)])
        for layout in LAYOUTS:
            view = pack(*expected, layout=layout)
            self.assertEqual(view.data.dtype, np.float64)
            self.assertEqual(view.data.nbytes, 56 * len(cases))
            self.assertTrue(view.data.flags.c_contiguous)
            self.assertFalse(view.data.flags.writeable)
            channels = np.moveaxis(view.data, -1, 0) if layout == "aos" else view.data
            np.testing.assert_array_equal(channels, expected)
            np.testing.assert_array_equal(view.q, channels[0])
            for i, j in np.ndindex(4, 4):
                np.testing.assert_allclose(view.component(i, j), matrices[..., i, j],
                                           rtol=2e-15, atol=0)
            # Exact float64 codec: separately rounded rational reciprocals may differ.
            canonical = matrices.copy()
            for i in range(1, 4):
                canonical[..., i, i] = 1 / expected[0]
            np.testing.assert_array_equal(pack_matrix(canonical, layout).data, view.data)

    def test_matrix_rejection(self):
        for i, j in ((0, 0), (2, 2), (3, 1), (0, 2)):
            matrix = np.diag([-1., 1., 1., 1.])
            matrix[i, j] += .25
            with self.assertRaises(ValueError):
                pack_matrix(matrix)
        with self.assertRaises(ValueError):
            pack_matrix(np.eye(3))

    def test_domain(self):
        skew = (1, -2, 3, -4, 5, -6)
        for q in (0, -1, 1.01, np.nan, np.inf, 1e-320):
            with self.assertRaises(ValueError):
                pack(q, *skew)
        with self.assertRaises(ValueError):
            pack(1, np.inf, *skew[1:])
        view = pack(1e-300, *skew)
        self.assertEqual(view.q, 1e-300)
        self.assertEqual(view.component(2, 2), 1/1e-300)
        for i, j in ((-1, 0), (4, 2), (1, 4)):
            with self.assertRaises(ValueError):
                view.component(i, j)


def mixed(view):
    return (view.component(0, 1) + view.component(2, 0) +
            view.component(2, 3) + view.component(1, 3)).sum()


def benchmark(n):
    # Vary the supplied values along all three axes; no trajectory or archive.
    x, y, z = np.ogrid[:n, :n, :n]
    shape = (n, n, n)
    coords = (.5+(x+y+z)/(8*n), -x/n, y/n, -z/n, z/n, -y/n, x/n)
    views = [pack(*coords, layout=layout) for layout in LAYOUTS]
    del coords
    calls = max(1, 2_000_000 // n**3)
    print(f"{shape} bytes/layout={views[0].data.nbytes} calls/batch={calls}")
    for name, read in (("q.sum", lambda v: v.q.sum()), ("mixed", mixed)):
        np.testing.assert_allclose(read(views[0]), read(views[1]), rtol=1e-12)
        times = [[], []]
        for batch in range(10):
            for k in (batch % 2, 1 - batch % 2):
                start = perf_counter()
                for _ in range(calls):
                    read(views[k])
                times[k].append((perf_counter()-start)*1000/calls)
        for layout, samples in zip(LAYOUTS, times):
            print(f"{name} {layout} median_ms={median(samples):.6f} "
                  f"range_ms={min(samples):.6f}..{max(samples):.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--bench", action="store_true")
    args = parser.parse_args()
    suite = unittest.main(argv=[__file__], exit=False)
    if not suite.result.wasSuccessful():
        raise SystemExit(1)
    if args.bench:
        for n in (33, 65, 129):
            benchmark(n)
