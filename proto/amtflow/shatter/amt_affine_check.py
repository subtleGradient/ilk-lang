"""Frozen synthetic controls only. Run directly with NumPy."""
from fractions import Fraction
from itertools import product
import unittest

import numpy as np

from amt_affine import affine
from amt_connection import Jet, connection
from amt_rate_jet_check import fixture


CHOICES = tuple(product(("S", "eta"), ("metric", "half")))
ETA = np.diag([-1., 1., 1., 1.])


class AffineChecks(unittest.TestCase):
    def test_drift_normal_difference(self):
        """The transverse contrast should eliminate the unknown time rates."""
        rates = np.vstack((np.zeros(4), np.eye(4)))
        worst = 0.
        for g, p in product((.125, -.125, .03125, -.03125), (.0625, -.0625)):
            u, dx = (np.asarray(a, float) for a in fixture(Fraction(g), Fraction(p)))
            q = 1-g*g
            b = q**-2 - 1
            n = np.array([-1., 0., 0., g])
            expected = b*p/q*np.array([1., 0., 0., g])
            du = np.zeros((4, 4, 4))
            du[1] = dx
            for rate in rates:
                # Differentiate S = η/q + B n nᵀ before tying the speed to q.
                dq, *dw = rate
                dn = np.array([0., *dw])
                db = (-(1+q**-2)*dq + 2*b*g*dn[3])/q
                du[0] = (-dq/q**2*ETA + db*np.outer(n, n)
                         + b*(np.outer(dn, n) + np.outer(n, dn)))
                for lift, closure in CHOICES:
                    gamma = affine(u, du, lift=lift, closure=closure)
                    contrast = gamma[:, 1, 1] - gamma[:, 2, 2]
                    error = np.max(np.abs(contrast - expected))
                    self.assertLess(error, 1e-14, (g, p, rate, lift, closure))
                    worst = max(worst, error)
        print("drift normal difference, worst absolute error", worst)

    def test_exact_and_oblique(self):
        # Constant old-from-new Lorentz Jacobian, boost along (1,2,2)/3.
        # This keeps eta fixed; no inhomogeneous connection term.
        n = np.array([1., 2., 2.])/3
        b = np.eye(4)
        b[0, 0] = 1.25
        b[0, 1:] = b[1:, 0] = .75*n
        b[1:, 1:] += .25*np.outer(n, n)
        np.testing.assert_allclose(b.T @ ETA @ b, ETA, atol=1e-15, rtol=0)
        for profile in ("rest", "affine", "right", "cross", "constant"):
            packet = Jet(profile, 1, 1)
            u, du = (np.asarray(x, float) for x in packet.lower_part("U"))
            for lift, closure in CHOICES:
                exact = connection(packet, "PP-" + lift, closure)
                ref = np.empty((4, 4, 4))
                for key, value in exact.items():
                    ref[key] = value
                for jac in (np.eye(4), b):
                    with self.subTest(profile=profile, lift=lift, closure=closure, boost=jac is b):
                        moved = jac.T @ u @ jac
                        dm = np.einsum("ai,bj,ck,abc->ijk", jac, jac, jac, du)
                        expected = np.einsum("ia,bj,ck,abc->ijk", np.linalg.inv(jac), jac, jac, ref)
                        actual = affine(moved, dm, lift=lift, closure=closure)
                        np.testing.assert_allclose(actual, expected, atol=1e-14, rtol=0)

    def test_dense_residuals(self):
        rng = np.random.default_rng(1770)
        u = ETA + rng.normal(size=(4, 4))*.1
        du = rng.normal(size=(4, 4, 4))*.1
        s = (u + u.T)/2
        ds = np.array([(d + d.T)/2 for d in du])
        for lift, closure in CHOICES:
            g = affine(u, du, lift=lift, closure=closure)
            # Independently differentiate the full lower tensor and split.
            cov = np.array([d - h.T @ u - u @ h for d, h in zip(du, g.transpose(1, 0, 2))])
            t = g - g.swapaxes(1, 2)
            lowered = (s if lift == "S" else ETA) @ t.reshape(4, 16)
            skew = (cov - cov.swapaxes(1, 2))/2
            np.testing.assert_allclose(lowered.reshape(t.shape), skew, atol=1e-13, rtol=0)
            metric = np.max(np.abs((cov + cov.swapaxes(1, 2))/2))
            half = 0.
            for i, j in product(range(4), repeat=2):
                twice_lc = ds[i, j] + ds[j, i] - ds[:, i, j]
                half = max(half, np.max(np.abs(s @ (g[:, i, j] + g[:, j, i]) - twice_lc)))
            selected, other = (metric, half) if closure == "metric" else (half, metric)
            self.assertLess(selected, 1e-13)
            self.assertGreater(other, 1e-5)

    def test_domain(self):
        du = np.zeros((4, 4, 4))
        for lift, closure in CHOICES:
            with self.assertRaises(np.linalg.LinAlgError):
                affine(np.zeros_like(ETA), du, lift=lift, closure=closure)
        with self.assertRaises(TypeError):
            affine(ETA, du)
        with self.assertRaises(ValueError):
            affine(ETA, du, lift="S", closure="both")


if __name__ == "__main__":
    unittest.main()
