"""Frozen CPU algebra controls for amt_frame_load; no physical evolution."""
import unittest
from decimal import Decimal, localcontext
from fractions import Fraction

import numpy as np

from amt_frame_load import frame_load


LIMIT = 1e-12  # absolute and relative, charge and signed margin


def fixture(q, velocity, skew):
    # Construct S^0i with a known time axis, independent of frame inversion.
    v = np.array(velocity)
    u = np.r_[1., v]/np.sqrt(1-v@v)
    # At nextafter(1,0), rounding 1/q before subtracting q inflated
    # the fixture momentum by 50%. Round the exact difference once.
    exact = Fraction(float(q))
    p = float(1/exact-exact)*u[0]*u[1:]
    x, y, z, a, b, c = skew
    lower = np.array([[0, x, y, z], [-x, 0, c, -b],
                      [-y, -c, 0, a], [-z, b, -a, 0]])
    # i_u A is orthogonal to u, so its Minkowski square is the
    # squared mixed norm in that frame (PP 164–177, 701).
    w = u @ lower
    square = w[1:]@w[1:] - w[0]**2
    return np.r_[q, p, skew], square


class FrameLoadCheck(unittest.TestCase):
    def test_oblique_boost(self):
        # Independent direct lower-form boost. Momentum along (3,4,0);
        # (4,-3,0) is perpendicular before component rounding.
        with localcontext() as ctx:
            ctx.prec = 200
            for scale in (2.**52, 2.**200):
                p = Decimal(5)*Decimal(scale)
                d = Decimal("1.5")
                speed = ((d*d+4*p*p).sqrt()-d)/(2*p)
                for amplitude in (1., np.nextafter(1., 0.)):
                    s = np.array([.5, 3*scale, 4*scale, 0.,
                                  4*amplitude, -3*amplitude, 0., 0., 0., 5.])
                    # Read the rounded components, not the generating amplitude.
                    diff = Decimal(float(s[4]))-4*speed, Decimal(float(s[5]))+3*speed
                    parallel = (3*diff[0]+4*diff[1])/5
                    transverse = (4*diff[0]-3*diff[1])/5
                    ref = 8*(parallel**2+transverse**2/(1-speed**2))
                    result = frame_load(s, .5)
                    self.assertEqual(result.charge.item(), float(ref))
                    self.assertEqual(result.margin.item(), float(Decimal(".5")-ref))

    def test_exact_oblique_zero(self):
        # β=(1,2,0)/3, k=27/8. e=β×b, with a one-ulp perturbation.
        s = np.array([.5, 9/8, 9/4, 0., 2., -1., -2., 3., 0., 3.])
        self.assertEqual(frame_load(s, .5).charge.item(), 0.)
        s[6] = np.nextafter(-2., 0.)
        self.assertEqual(frame_load(s, .5).charge.item(), 18*2.**-104)

    def test_margin_before_rounding(self):
        # β_x=1/2, γ²=4/3. The radical in the margin cancels exactly.
        s = np.array([.5, 1., 0., 0., 0., 9/64, 0., 0., 0., 0.])
        self.assertEqual(frame_load(s, .375).margin.item(), 0.)
        s = np.zeros(10)
        s[0], s[4], s[5] = .5, .25, 2.**-100
        result = frame_load(s, .5)
        self.assertEqual(result.charge.item(), .5)
        self.assertEqual(result.margin.item(), -2.**-197)
        s[5] = 2.**-600
        with self.assertRaisesRegex(ArithmeticError, "rounds to float64 zero"):
            frame_load(s, .5)

    def test_extremes(self):
        tiny, huge = np.finfo(float).smallest_subnormal, np.finfo(float).max
        # Parallel mixed component is invariant under this axial boost.
        s = np.array([tiny, huge, 0., 0., 2.**-537, 0., 0., 0., 0., 0.])
        self.assertEqual(frame_load(s, 1).charge.item(), tiny)
        s[4] = huge
        self.assertEqual(frame_load(s, huge).charge.item(), 1/float(huge))
        with self.assertRaises(ArithmeticError):
            frame_load(s, tiny)
        s[4] = tiny
        with self.assertRaises(ArithmeticError):
            frame_load(s, huge)
        s[4] = 0
        self.assertEqual(frame_load(s, tiny).charge.item(), 0.)

    def test_projection(self):
        skew = (.031, -.02, .01, .13, .082, -.05)
        cases = [fixture(q, v, skew)
                 for q in (2.**-40, .5, .875, np.nextafter(1., 0.))
                 for v in ((0., 0., 0.), (.25, -.5, .125),
                           (-.8, .2, .1), (.99, 0., 0.))]
        samples = np.stack([s for s, _ in cases], axis=1).reshape(10, 4, 4)
        samples.flags.writeable = False
        for alpha in (.25, .7):
            result = frame_load(samples, alpha)
            expected = np.array([x for _, x in cases]).reshape(4, 4)/alpha**3
            self.assertTrue(result.known.all())
            for actual, target in ((result.charge, expected),
                                   (result.margin, 1-samples[0]-expected)):
                self.assertFalse(np.ma.getmaskarray(actual).any())
                np.testing.assert_allclose(actual, target, atol=LIMIT, rtol=LIMIT)
            print("alpha", alpha, "max projection error",
                  np.max(abs(result.charge-expected)))

    def test_same_skew_opposite_p(self):
        # A_01 + beta_z A_31 cancels in only one frame. The same skew
        # thus admits zero slip even though the other S frame overspends.
        s, _ = fixture(.5, (0., 0., -.5), (.25, 0., 0., 0., .5, 0.))
        opposite = s.copy()
        opposite[1:4] *= -1
        result = frame_load(np.stack([s, opposite], axis=1), .5)
        np.testing.assert_allclose(result.charge, [0., 8/3], atol=LIMIT, rtol=LIMIT)
        self.assertLess(result.margin[1], 0)

    def test_zero_and_margin_boundary(self):
        s = np.zeros(10)
        s[0] = .5
        self.assertEqual(frame_load(s, .5).charge.item(), 0.)
        for x, sign in ((np.nextafter(.25, 0.), 1), (.25, 0),
                        (np.nextafter(.25, 1.), -1)):
            s[4] = x
            self.assertEqual(np.sign(frame_load(s, .5).margin.item()), sign)

    def test_unknown_and_invalid(self):
        grid = np.zeros((10, 3))
        grid[0] = [1., .5, 1.]
        grid[4, 2] = .1
        result = frame_load(grid, .5)
        np.testing.assert_array_equal(result.known, [False, True, False])
        for field in (result.charge, result.margin):
            np.testing.assert_array_equal(field.mask, [True, False, True])
        for alpha in (0., -1., np.nan, np.inf):
            with self.assertRaises(ValueError):
                frame_load(grid, alpha)
        for q, p in ((0., 0.), (1., .1), (1.1, 0.), (.5, np.nan)):
            grid[:2, 0] = q, p
            with self.assertRaises(ValueError):
                frame_load(grid, .5)


if __name__ == "__main__":
    unittest.main()
