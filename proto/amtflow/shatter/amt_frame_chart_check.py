"""Synthetic binary64 chart checks. No evolution or material state."""
from decimal import Decimal as D, localcontext
import platform
import unittest

import numpy as np

import amt_frame_chart as chart
from amt_frame_precision import DIRECTIONS, LIMIT, SCALES, exact, truth


def matched(q, direction, skew=D(0)):
    # Never form d from the legacy fixture's rounded first plane.
    d = 1/q-q
    _, u, beta = truth(q, direction, skew)
    return d, q, u, beta, q, skew


def independent(q, margin, sign):
    """Boost the rest t,x block with a separately chosen rapidity."""
    b = sign*(1-margin).sqrt()
    u = np.diag([(-q+b*b/q)/margin, (1/q-q*b*b)/margin, 1/q, 1/q])
    u[0, 1] = u[1, 0] = (q*b-b/q)/margin
    return 1/q-q, q, u, [b, D(0), D(0)], margin, D(0)


def coordinates(d, u, skew):
    # Use specified A, not the roundoff difference between two Decimal
    # multiplication orders in the symmetric congruence.
    p = [-(u[0, i]+u[i, 0])/2 for i in range(1, 4)]
    return np.array([d, *p, skew, 0, 0, 0, 0, 0], dtype=float)


def relative(x, y):
    if not y:
        if x != 0:
            raise AssertionError(f"expected exact zero, got {x}")
        return D(0)
    return abs(exact(x)-y)/abs(y)


class ChartCheck(unittest.TestCase):
    def sweep(self, label, cases):
        samples = np.stack([coordinates(d, u, a) for d, _, u, _, _, a in cases], axis=1)
        before = samples.copy()
        reserve, deficit = chart.compliance(samples)
        beta, margin = chart.frame(samples)
        lower = chart.lower(samples)
        np.testing.assert_array_equal(samples, before)
        worst = {}
        for i, (_, q, u, b, m, skew) in enumerate(cases):
            delta = sum((exact(x)-y)**2 for x, y in zip(beta[:, i], b))
            scale = abs(u).max()
            errors = dict(
                q=relative(reserve[i], q), deficit=relative(deficit[i], 1-q),
                margin=relative(margin[i], m),
                beta=(delta/(1-m)).sqrt() if m != 1 else delta.sqrt(),
                matrix=max(abs(exact(x)-y) for x, y in zip(lower[:, :, i].flat, u.flat))/scale,
                p=max(relative(samples[j, i], -(u[0, j]+u[j, 0])/2) for j in range(1, 4)),
                A=relative(samples[4, i], skew),
            )
            if m == 1:
                self.assertEqual(delta, 0)
            for key, error in errors.items():
                self.assertLessEqual(error, LIMIT, (label, i, q, m, key))
                worst[key] = max(worst.get(key, D(0)), error)
        print(label, len(cases), *(f"{k}={v:.4g}" for k, v in worst.items()))

    def test_precision(self):
        with localcontext() as ctx:
            ctx.prec = 400
            qs = [1-D(10)**(-2*i) for i in (1, 3, 4, 5, 6, 7, 8, 9)]
            qs += [1-D(2)**-i for i in (52, 53, 54)]
            qs += [D(10)**-i for i in (1, 4, 6, 8, 10, 12, 14, 16, 17, 80, 154)]
            self.sweep("matched", [matched(q, n) for q in qs for n in DIRECTIONS])
            self.sweep("mixed", [matched(q, DIRECTIONS[0], a) for a in SCALES
                                 for q in (1-D("1e-14"), D(".5"), D("1e-4"),
                                           D("1e-6"), D("1e-8"))])
            self.sweep("independent", [
                independent(q, m, sign)
                for q in (1-D("1e-60"), D(".625"), D("1e-80"))
                for m in (D(1), 1-D("1e-24"), D(".75"), D("1e-100"))
                for sign in (-1, 1)])
            for n in DIRECTIONS:
                d, _, u, _, _, skew = matched(D("1e-155"), n)
                sample = coordinates(d, u, skew)
                self.assertTrue(np.isinf(sample[1:4]).any())
                with self.assertRaises(ValueError):
                    chart.frame(sample)

    def test_flat(self):
        a = np.zeros(10)
        self.assertEqual(chart.compliance(a), (1., 0.))
        np.testing.assert_array_equal(chart.lower(a), np.diag([-1., 1., 1., 1.]))
        with self.assertRaisesRegex(ValueError, "does not select"):
            chart.frame(a)
        a[1] = 1e-30
        for fn in (chart.frame, chart.compliance, chart.lower):
            with self.assertRaisesRegex(ValueError, "cannot carry"):
                fn(a)

    def test_planes(self):
        a = np.zeros((10, 1, 2))
        a[0, 0, 1] = 1.5
        a[4:] = np.arange(1., 7.)[:, None, None]
        skew = np.array([[0, 1, 2, 3], [-1, 0, 6, -5],
                         [-2, -6, 0, 4], [-3, 5, -4, 0]])
        u = chart.lower(a)
        for i, q in enumerate((1., .5)):
            np.testing.assert_array_equal(u[:, :, 0, i], skew+np.diag([-q, 1/q, 1/q, 1/q]))
        with self.assertRaises(ValueError):
            chart.frame(a)

    def test_domain(self):
        a = np.zeros(10)
        for bad in (a[:-1], a.astype("f"), -np.ones(10), np.full(10, np.nan)):
            with self.assertRaises(ValueError):
                chart.lower(bad)
        a[0] = np.finfo(float).smallest_subnormal
        with self.assertRaises(FloatingPointError):
            chart.compliance(a)
        a[0] = a[1] = np.finfo(float).max
        with self.assertRaises(FloatingPointError):
            chart.frame(a)
        a[0], a[1] = 1e-100, 1e250
        with self.assertRaises(FloatingPointError):
            chart.frame(a)


if __name__ == "__main__":
    print(platform.python_version(), np.__version__)
    unittest.main()
