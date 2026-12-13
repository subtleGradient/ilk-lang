"""Synthetic controls only. Frozen: exact zeros and masks, rtol 1e-12,
atol 0 on positive costs and boost invariance; same relative allowance
on the known-frame upper bound. Reject invalid or unrepresentable results.
"""
import unittest

import numpy as np

from amt_reserve import slip_floor


RTOL = 1e-12
ALPHA = .25
PLANES = [(0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)]


def boost(samples, axis, gamma, momentum):
    # Explicit lower congruence, independent of the invariant formula.
    frame = np.eye(4)
    frame[0, 0] = frame[axis, axis] = gamma
    frame[0, axis] = frame[axis, 0] = momentum
    tensor = np.zeros((*samples.shape[1:], 4, 4))
    for (i, j), entry in zip(PLANES, samples):
        tensor[..., i, j], tensor[..., j, i] = entry, -entry
    moved = frame.T @ tensor @ frame
    return np.stack([moved[..., i, j] for i, j in PLANES])


class Reserve(unittest.TestCase):
    def test_frames(self):
        samples = np.array([
            [0, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 1, 0],
            [5, 0, 0, 0, 3, 0],
            [3, 0, 0, 0, 5, 0],
            [1, 2, 3, -2, -4, -6],
            [0, 0, 0, 2, 1, 4],
            [2, 1, 4, 0, 0, 0],
            [1, 2, 0, 2, -1, 0],
        ], dtype=float).T.reshape(6, 2, 4)
        expected = np.array([[0, 0, 16, 0], [14, 0, 21, 0]]) / ALPHA**3
        for axis in range(4):
            if axis:
                samples = boost(samples, axis, 1.25, -.75)
            cost, attained = slip_floor(samples, ALPHA)
            self.assertEqual((cost.dtype, attained.dtype), (np.float64, np.bool_))
            np.testing.assert_allclose(cost, expected, rtol=RTOL, atol=0)
            np.testing.assert_array_equal(attained, [[1, 0, 1, 1], [1, 1, 1, 0]])

    def test_null_sequence(self):
        a = np.array([1., 0, 0, 0, 1, 0])
        for n in range(1, 11):
            a = boost(a, 3, 1.25, -.75)
            self.assertEqual(a[0]**2, 4.**-n)
            self.assertEqual(slip_floor(a, ALPHA), (0., False))

    def test_known_frame(self):
        # Prepare slip independently in a specified frame; no alignment
        # imposed, so its charge generally exceeds the infimum.
        rng = np.random.default_rng(128)
        slip = rng.integers(-20, 21, (3, 512))/128.
        rotation = rng.integers(-20, 21, (3, 512))/128.
        sample = -ALPHA*np.vstack((slip, rotation))
        known = (slip*slip).sum(axis=0)/ALPHA
        floor, mask = slip_floor(sample, ALPHA)
        self.assertTrue(np.all(floor <= known*(1+RTOL)))
        self.assertTrue(np.any(floor < known/2))
        moved = boost(boost(sample, 2, 1.25, .75), 1, 1.25, -.75)
        other, attained = slip_floor(moved, ALPHA)
        np.testing.assert_allclose(other, floor, rtol=RTOL, atol=0)
        np.testing.assert_array_equal(attained, mask)

    def test_cancellation(self):
        t = 2.**-40
        for a, expected in [
            ([t, 0, 0, 1, 2, 0], t*t/5),
            ([1, t, 0, 0, 0, 1], t*t),
            ([0, 0, 1, 1, t, 0], 0),
            ([1, t, 1, 1, t, -1], t*t),
            ([2.**200, 0, 0, 0, 0, 0], 2.**400),
        ]:
            cost, attained = slip_floor(np.array(a, dtype=float), 1.)
            self.assertTrue(attained)
            np.testing.assert_allclose(cost, expected, rtol=RTOL, atol=0)

    def test_invalid(self):
        for alpha in (0, -1, np.nan, np.inf, [1.]):
            with self.assertRaises(ValueError):
                slip_floor(np.zeros(6), alpha)
        for a in (np.zeros(5), np.ones(6, np.float32), np.full(6, np.nan),
                  np.full(6, np.inf)):
            with self.assertRaises(ValueError):
                slip_floor(a, ALPHA)
        for x in (2.**-600, 2.**600):
            with self.assertRaises(ArithmeticError):
                slip_floor(np.array([x, 0, 0, 0, 0, 0]), ALPHA)


if __name__ == "__main__":
    unittest.main()
