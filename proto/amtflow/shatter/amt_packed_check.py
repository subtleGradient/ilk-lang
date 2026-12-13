"""Frozen synthetic parity against exact rest samples, then optional read timings."""
import argparse
from fractions import Fraction as Q
from statistics import median
from time import perf_counter
import unittest

import numpy as np

import amt_channels as exact
from amt_packed import pack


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
        fields = exact.Fields(*(np.array(col, dtype=float).reshape(shape + np.shape(col[0]))
                                for col in zip(*cases)))
        matrices = np.array([exact.lower(M, exact.forward(M, f)) for f in cases],
                            dtype=float).reshape(shape + (4, 4))
        for layout in LAYOUTS:
            view = pack(M, fields, layout)
            self.assertEqual(view.data.dtype, np.float64)
            self.assertEqual(view.data.nbytes, 56 * len(cases))
            self.assertTrue(view.data.flags.c_contiguous)
            self.assertFalse(view.data.flags.writeable)
            channels = np.moveaxis(view.data, -1, 0) if layout == "aos" else view.data
            pairs = ((0, 0), (0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2))
            expected = np.stack([-matrices[..., i, j] for i, j in pairs])
            np.testing.assert_allclose(channels, expected, rtol=2e-15, atol=0)
            np.testing.assert_array_equal(view.q, channels[0])
            for i, j in np.ndindex(4, 4):
                np.testing.assert_allclose(view.component(i, j), matrices[..., i, j],
                                           rtol=2e-15, atol=0)

    def test_domain(self):
        m = exact.Medium(1, 1, Q(1, 4), 1)
        for f in (REST._replace(v0=1), REST._replace(v0=2),
                  REST._replace(slip=(0, .5, 0)), REST._replace(lam=np.nan),
                  REST._replace(dl=(np.inf, 0, 0)), REST._replace(db=(1, 2))):
            with self.assertRaises(ValueError):
                pack(m, f)
        f = REST._replace(v0=1-Q(1, 2**26))
        view = pack(m, f)
        self.assertEqual(view.q, float(exact.forward(m, f).q))
        self.assertEqual(view.component(2, 2), float(1/exact.forward(m, f).q))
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
    def vector(a, b, c):
        return np.stack(np.broadcast_arrays(a, b, c), axis=-1)

    fields = FULL._replace(v0=(x+y+z)/(4*n), slip=vector(x/n, -y/n, z/n)/20)
    views = [pack(M, fields, layout) for layout in LAYOUTS]
    del fields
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
