"""Frozen mathematical controls for the PP 371–380 stencil, not physical data."""
from itertools import combinations_with_replacement, product
import unittest

import numpy as np

from amt_inc import inc


H = (0.25, 0.5, 0.75, 1.25)
T, X, Y, Z = COORD = np.indices((3,)*4, dtype=float) - 1
COORD *= np.array(H)[:, None, None, None, None]
ETA = np.diag([-1., 1., 1., 1.])
BASE = np.broadcast_to(ETA[..., None, None, None, None], (4, 4, 3, 3, 3, 3))
PAIRS = tuple(product(range(4), repeat=2))


def minor(rows, cols):
    """Contracted epsilon pair = det(η) times a 3×3 inverse metric minor.

    Here η⁻¹ = η and det(η) = -1. Expand directly for exact integer signs.
    """
    (a, b, c), (d, e, f), (g, h, i) = ETA[np.ix_(rows, cols)]
    return -(a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g))


class FullInc(unittest.TestCase):
    def test_all_quadratic_coefficients(self):
        # 10 Hessian directions × 16 ordered lower entries. Dyadic samples
        # give exact unit derivatives, so compare all outputs without tolerance.
        for a, b in combinations_with_replacement(range(4), 2):
            polynomial = COORD[a]*COORD[b] / (2 if a == b else 1)
            for g, d in PAIRS:
                with self.subTest(axes=(a, b), entry=(g, d)):
                    u = BASE.copy()
                    u[g, d] += polynomial + T - 2*X + 3*Y - Z
                    expected = np.zeros((4, 4))
                    for m, n in PAIRS:
                        expected[m, n] = sum(
                            minor((m, j, g), (n, k, d))
                            for j, k in {(a, b), (b, a)}
                        ) / 4
                    np.testing.assert_array_equal(inc(u, H), expected)

    def test_skew_mixed_sign(self):
        u = BASE.copy()
        u[1, 2] = T*X
        u[2, 1] = -T*X
        expected = np.zeros((4, 4))
        expected[2, 0], expected[0, 2] = 0.25, -0.25
        np.testing.assert_array_equal(inc(u, H), expected)

    def test_temporal_coefficient(self):
        b = np.arange(1., 17.).reshape(4, 4)
        u = BASE + b[..., None, None, None, None]*T**2/2
        spatial = b[1:, 1:]
        expected = np.zeros((4, 4))
        expected[1:, 1:] = (np.eye(3)*np.trace(spatial) - spatial.T)/4
        np.testing.assert_array_equal(inc(u, H), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
