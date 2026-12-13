"""Synthetic fixed-loop quadrature checks; no front evolution or archives."""
import unittest

import numpy as np

from front3_loop import loop


def stokes(v, dx, x0, x1, y, z0, z1):
    """Integrate cell-centred curl from bilinear nodal interpolation."""
    plane = v[x0:x1+1, y, z0:z1+1]
    dz_vx = np.diff(plane[..., 0], axis=1) / dx
    dx_vz = np.diff(plane[..., 2], axis=0) / dx
    curl = (dz_vx[:-1] + dz_vx[1:] - dx_vz[:, :-1] - dx_vz[:, 1:]) / 2
    return curl.sum() * dx**2


class LoopCheck(unittest.TestCase):
    def test_signed_gradients(self):
        dx = .25
        x, y, z = np.indices((7, 4, 9)) * dx
        area = (5-1) * (8-2) * dx**2
        for a, b in ((1, 0), (0, 1), (2, -2), (3, 3), (0, 0)):
            with self.subTest(a=a, b=b):
                v = np.stack((a*z + 7, x*z, b*x - 4), axis=-1)
                result = loop(v, dx, 1, 5, 3, 2, 8)
                self.assertIs(type(result), float)
                self.assertEqual(result, (a-b)*area)

    def test_discrete_stokes(self):
        v = np.random.default_rng(42).normal(size=(7, 4, 9, 3))
        for box in ((0, 6, 0, 0, 8), (2, 3, 3, 5, 6), (1, 5, 2, 1, 7)):
            with self.subTest(box=box):
                self.assertAlmostEqual(loop(v, .37, *box), stokes(v, .37, *box), places=12)

    def test_invalid_input(self):
        v = np.zeros((7, 4, 9, 3))
        args = [.25, 1, 5, 2, 3, 8]
        for i, bad in enumerate(((0, -1, np.inf, np.nan, True), (-1, 1.5, False),
                                 (1, 0, 7), (-1, 4), (-1, 8), (2, 9))):
            for value in bad:
                with self.subTest(index=i, value=value), self.assertRaises(ValueError):
                    loop(v, *args[:i], value, *args[i+1:])
        for invalid in (v[..., 0], v[..., :2], v.astype(complex)):
            with self.assertRaises(ValueError):
                loop(invalid, *args)
        for value in (np.nan, np.inf):
            v[1, 2, 4, 2] = value
            with self.assertRaises(ValueError):
                loop(v, *args)


if __name__ == "__main__":
    unittest.main()
