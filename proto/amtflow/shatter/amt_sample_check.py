"""Synthetic algebra checks of PP §§3,5. No independent fields in the codec."""
import unittest

import numpy as np

import amt_sample


LIMIT = 1e-13
ETA = np.diag([-1., 1., 1., 1.])


def transformed(q, beta):
    # Independent lower-index Lorentz transformation from a rest matrix.
    b = np.array(beta)
    g = 1/np.sqrt(1-b@b)
    transform = np.eye(4)
    transform[0, 0] = g
    transform[1:, 0] = transform[0, 1:] = -g*b
    transform[1:, 1:] += g*g/(g+1)*np.outer(b, b)
    skew = np.array([[0, 1, -2, 3], [-1, 0, 4, 5],
                     [2, -4, 0, -6], [-3, -5, 6, 0]])*1e-6
    rest = np.diag([-q, 1/q, 1/q, 1/q]) + skew
    return transform.T @ rest @ transform


class SampleCheck(unittest.TestCase):
    def test_rest(self):
        a = amt_sample.encode(ETA, max_error=0)
        np.testing.assert_array_equal(amt_sample.lower(a), ETA)
        with self.assertRaises(ValueError):
            amt_sample.frame_beta(a)

    def test_boost_grid(self):
        directions = [(0., 0., 0.), (.125, -.25, .5), (-.5, .25, -.125), (.8, 0., 0.)]
        fixtures = [(q, b) for q in (.5, .875) for b in directions]
        u = np.stack([transformed(*case) for case in fixtures], axis=-1).reshape(4, 4, 2, 2, 2)
        a = amt_sample.encode(u, max_error=LIMIT)
        self.assertEqual(a.nbytes, 8*80)
        expected = np.array([b for _, b in fixtures]).T.reshape(3, 2, 2, 2)
        beta = amt_sample.frame_beta(a)
        error = np.max(abs(amt_sample.lower(a)-u))
        print("max tensor error", error, "max frame error", np.max(abs(beta-expected)))
        np.testing.assert_allclose(beta, expected, rtol=0, atol=LIMIT)
        self.assertLessEqual(error, LIMIT)

    def test_signed_momentum(self):
        # PP 425–428: special shear-free baseline q=gamma^-2.
        for speed in (-.6, .6):
            q = 1-speed**2
            p = speed*(q**-2-1)
            a = np.array([q, p, 0., 0., 0., 0., 0., 0., 0., 0.])
            self.assertAlmostEqual(amt_sample.frame_beta(a)[0], speed, delta=LIMIT)
            self.assertEqual(amt_sample.lower(a)[0, 1], -p)
            self.assertEqual(amt_sample.static_pressure(a, 2.), 2*q)

    def test_tensor_history(self):
        # Frozen: centered residual vs explicit raised matrix, max 1e-13.
        # Include time, all three spatial axes and distinct spacings.
        h = (.125, .25, .5, 1.)
        a = np.random.default_rng(10).uniform(-1e-6, 1e-6, (10, 4, 5, 6, 7))
        a[0] += .999
        raised = np.einsum("ij,jk...,kl->il...", ETA, amt_sample.lower(a), ETA)
        explicit = sum(np.gradient(raised[i], h[i], axis=i+1) for i in range(4))
        np.testing.assert_allclose(amt_sample.weak_divergence(a, h),
                                   explicit[:, 1:-1, 1:-1, 1:-1, 1:-1], atol=LIMIT, rtol=0)

    def test_skew_cancellation(self):
        # ∂_0 A^01 cancels ∂_2 A^21. Flipping the x-y plane must double it.
        a = np.zeros((10, 3, 3, 3, 3))
        a[0] = .999
        a[1] = 1e-5
        a[4] = np.arange(3)[:, None, None, None]*1e-25
        a[9] = -np.arange(3)[None, None, :, None]*1e-25
        h = (1.,)*4
        np.testing.assert_array_equal(amt_sample.weak_divergence(a, h), 0.)
        a[9] *= -1
        self.assertEqual(amt_sample.weak_divergence(a, h)[1].item(), -2e-25)

    def test_invalid(self):
        for q in (0., -.5, 1.5, np.inf, np.nan, 1.):
            with self.assertRaises(ValueError):
                amt_sample.lower(np.array([q, .25]+[0.]*8))
        bad = ETA.copy()
        bad[1, 1] = 2.
        with self.assertRaises(ValueError):
            amt_sample.encode(bad, max_error=LIMIT)


if __name__ == "__main__":
    unittest.main(verbosity=2)
