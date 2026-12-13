"""Frozen edge controls: manufactured lower tensors, no physical evolution."""
from itertools import combinations_with_replacement, product
import unittest

import numpy as np

from amt_inc_edge import inc_edge
from amt_inc_full_check import ETA, H, PAIRS, minor


def coordinates(axis, h):
    shape = tuple(4 if a == axis else 3 for a in range(4))
    x = np.indices(shape, dtype=float)
    for a, n in enumerate(shape):
        x[a] = (x[a] - (n-1)/2)*h[a]
    return x


def field(b, profile):
    return ETA[..., None, None, None, None] + b[..., None, None, None, None]*profile


class EdgeInc(unittest.TestCase):
    def test_face_curvature(self):
        for axis in (1, 2, 3):
            x = coordinates(axis, H)[axis]
            for start in (0, 1, 2):
                for g, d in PAIRS:
                    u = np.zeros((4, 4, *x.shape))
                    u[g, d] = x**3
                    expected = np.zeros((4, 4))
                    for m, n in PAIRS:
                        expected[m, n] = (6*(start-1)*H[axis]/4
                                          * minor((m, axis, g), (n, axis, d)))
                    np.testing.assert_array_equal(inc_edge(u, H, axis, start=start), expected)

    def test_quadratics(self):
        for a, b in combinations_with_replacement(range(4), 2):
            for g, d in PAIRS:
                expected = np.zeros((4, 4))
                for m, n in PAIRS:
                    expected[m, n] = sum(
                        minor((m, j, g), (n, k, d))
                        for j, k in {(a, b), (b, a)}
                    ) / 4
                for axis in (1, 2, 3):
                    with self.subTest(axis=axis, axes=(a, b), entry=(g, d)):
                        x = coordinates(axis, H)
                        u = np.zeros((4, 4, *x.shape[1:]))
                        u[g, d] = x[a]*x[b]/(2 if a == b else 1) + x.sum(axis=0)
                        np.testing.assert_array_equal(inc_edge(u, H, axis), expected)

    def test_alternating(self):
        for axis, sign in product((1, 2, 3), (-1, 1)):
            t = coordinates(axis, H)[0]
            j = axis % 3 + 1
            u = np.zeros((4, 4, *t.shape))
            pattern = np.array([-1, 1, -1, 1])*sign
            u[axis, j] = t*np.expand_dims(pattern, tuple(a for a in range(4) if a != axis))
            expected = np.zeros((4, 4))
            expected[j, 0] = -sign / (2*H[axis])
            np.testing.assert_array_equal(inc_edge(u, H, axis), expected)

    def test_convergence(self):
        k = np.array([1., -2., 3., 4.])
        v = np.array([2., 1., -1., 3.])
        # k⊗v cancels against the first alternating tensor. For v⊗v
        # compute the exact cosine Hessian contraction via metric minors.
        for compatible in (True, False):
            b = np.outer(k if compatible else v, v)
            expected = np.zeros((4, 4))
            for m, n in PAIRS:
                expected[m, n] = -sum(
                    k[a]*k[c]*b[g, d]*minor((m, a, g), (n, c, d))
                    for (a, c), (g, d) in product(PAIRS, repeat=2)
                ) / 4
            self.assertEqual(bool(np.any(expected)), not compatible)
            for axis in (1, 2, 3):
                errors = []
                for n in (16, 32, 64):
                    h = np.array(H)/n
                    phase = np.einsum("a,a...->...", k, coordinates(axis, h))
                    actual = inc_edge(field(b, np.cos(phase)), h, axis)
                    errors.append(np.max(np.abs(actual - expected)))
                ratios = np.array(errors[:-1])/errors[1:]
                print(f"{compatible=} {axis=} ratios={ratios}")
                self.assertTrue(np.all((3.8 < ratios) & (ratios < 4.2)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
