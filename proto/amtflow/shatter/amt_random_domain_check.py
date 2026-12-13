"""Independent analytic controls for the synthetic rest-chart diagnostic."""
import unittest

import numpy as np

from amt_random_domain import classify
from amt_sample import lower


class Domain(unittest.TestCase):
    def test_exhaustion(self):
        # Three equal mixed magnitudes 2^-12 consume exactly 3*137³/2²⁴.
        # Adjacent q values resolve either side without a tolerance.
        q = 1 - 3 * 137**3 / 2**24
        for value, expected in ((np.nextafter(q, 0), "positive"), (q, "zero"),
                                (np.nextafter(q, 1), "negative")):
            x = 2**-12
            sample = np.array([value, 0, 0, 0, x, -x, x, 0, 0, 0])
            self.assertEqual(classify(lower(sample)), expected)

    def test_rest_and_spatial_skew(self):
        self.assertEqual(classify(np.diag([-1., 1., 1., 1.])), "zero")
        # Spatial skew does not by itself supply a rotational load.
        sample = np.array([.5, 0, 0, 0, 0, 0, 0, 1, -2, 3])
        self.assertEqual(classify(lower(sample)), "positive")

    def test_matrix_gate(self):
        for i, j in np.ndindex(4, 4):
            matrix = np.diag([-.5, 2., 2., 2.])
            matrix[i, j] = np.nextafter(matrix[i, j], 1.)
            self.assertEqual(classify(matrix), "matrix_rejected", (i, j))
        for q in (-1., 2.):
            self.assertEqual(classify(np.diag([-q, 1/q, 1/q, 1/q])), "matrix_rejected")


if __name__ == "__main__":
    unittest.main()
