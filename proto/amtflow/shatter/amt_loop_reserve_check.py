"""Manufactured interval controls only. Run with python3 amt_loop_reserve_check.py."""
import unittest
from fractions import Fraction as F

from amt_loop_reserve import Interval, Segment, rectangle


def exact(x):
    return Interval(x, x)


ZERO = exact(0)
SLIP = (ZERO, ZERO, exact(F(1, 32)))
EDGE = Segment(exact(F(11, 16)), SLIP)


def square(**changes):
    inputs = dict(plane="xy", widths=[1], heights=[1], alpha=F(1, 4),
                  ell=exact(1), coverage="whole", rim=[EDGE]*4,
                  faces=[[(ZERO, ZERO, exact(F(3, 8)))]])
    return rectangle(**{**inputs, **changes})


class LoopReserve(unittest.TestCase):
    def test_falsifier_and_scale(self):
        r = square()
        # alpha^(3/2)=1/8. Normalized flux 3 versus allowance 2.
        self.assertEqual(r.flux, exact(F(3, 8)))
        self.assertEqual(r.rim_hi, F(1, 4))
        self.assertEqual(r.ell_min, F(3, 2))
        self.assertEqual(r.verdict, "loop_failure")
        for ell in (None, exact(F(3, 2)), Interval(1, 2)):
            self.assertEqual(square(ell=ell).verdict, "inconclusive")
        half = square(widths=[F(1, 2)], heights=[F(1, 2)])
        self.assertEqual((half.flux, half.rim_hi, half.verdict),
                         (exact(F(3, 32)), F(1, 8), "inconclusive"))

    def test_planes(self):
        box = (Interval(1, 2), Interval(-4, -3), Interval(5, 6))
        for plane, b in zip(("yz", "zx", "xy"), box):
            for name, want in ((plane, b), (plane[::-1], Interval(-b.hi, -b.lo))):
                r = square(plane=name, faces=[[box]])
                self.assertEqual(r.flux, want)
                self.assertEqual(r.verdict, "loop_failure")

    def test_cancellation(self):
        faces = [[(ZERO, ZERO, exact(s)) for s in (10, -10)]]
        r = square(widths=[F(1, 2)]*2, faces=faces, rim=[EDGE]*6)
        self.assertEqual((r.flux, r.ell_min, r.verdict), (ZERO, 0, "inconclusive"))

    def test_uncertainty(self):
        for b, want in ((Interval(F(5, 16), F(7, 16)), "loop_failure"),
                        (Interval(F(1, 4), F(1, 2)), "inconclusive"),
                        (Interval(-2, 1), "inconclusive")):
            self.assertEqual(square(faces=[[(ZERO, ZERO, b)]]).verdict, want)
        # With zero in the slip box, 4 sqrt(1-q_lo) reaches 3 at q_lo=7/16.
        for q_lo, want in ((F(1, 2), "loop_failure"), (F(7, 16), "inconclusive")):
            wide = Segment(Interval(q_lo, 1), (Interval(-1, 2), ZERO, ZERO))
            self.assertEqual(square(rim=[wide]*4).verdict, want)

    def test_unknown_q_and_irrational_rounding(self):
        r = square(rim=[Segment(None, SLIP)]*4)
        self.assertEqual(r.verdict, "inconclusive")
        # True raw allowance sqrt(15)/8. Upper bound within four root ulps.
        self.assertGreater(r.rim_hi**2, F(15, 64))
        self.assertLess((r.rim_hi - F(4, 2**96))**2, F(15, 64))
        self.assertEqual(square(rim=[Segment(None, None)]*4).rim_hi, F(1, 2))

    def test_variable_rim_and_strict_boundary(self):
        # Constant segment budgets with the same four allowances as the
        # analytic variable-rim control. No midpoint quadrature assumption.
        rim = [Segment(exact(1 - v*v), None)
               for v in (F(3, 8), F(1, 2), F(3, 8), F(1, 4))]
        for delta, want in ((0, "inconclusive"), (F(1, 64), "loop_failure"),
                            (F(1, 2**150), "loop_failure")):
            b = exact((F(3, 2) + delta)/8)
            r = square(rim=rim, faces=[[(ZERO, ZERO, b)]])
            self.assertEqual((r.rim_hi, r.verdict), (F(3, 16), want))

    def test_nonuniform_boundary_walk(self):
        rim = [Segment(exact(1 - F(i, 16)**2), None) for i in range(1, 9)]
        faces = [[(ZERO, ZERO, exact(i)) for i in row] for row in ((1, 2), (3, 4))]
        r = square(widths=[1, 2], heights=[3, 4], rim=rim, faces=faces, alpha=1)
        self.assertEqual(r.flux, exact(59))
        self.assertEqual(r.rim_hi, F(1+4+9+16+10+6+28+24, 16))

    def test_zero_and_negative_reserve(self):
        rim = [Segment(exact(1), None)]*4
        r = square(rim=rim, ell=None)
        self.assertEqual((r.verdict, r.ell_min), ("loop_failure", None))
        self.assertEqual(square(rim=rim, faces=[[(ZERO,)*3]]).verdict, "inconclusive")
        rim[2] = Segment(exact(1), SLIP)
        r = square(rim=rim)
        self.assertEqual((r.verdict, r.failed_segment, r.rim_hi), ("local_failure", 2, None))

    def test_invalid_and_unenclosed(self):
        for change in (dict(coverage="points"), dict(plane="xx"), dict(widths=[]),
                       dict(heights=[0]), dict(alpha=-1), dict(ell=Interval(0, 1)),
                       dict(rim=[EDGE]*3), dict(faces=[]), dict(faces=[[]]),
                       dict(faces=[[(0, 0, 1)]]), dict(faces=[[(ZERO, ZERO)]]),
                       dict(rim=[Segment(ZERO, None)]*4),
                       dict(rim=[Segment(Interval(0, 2), None)]*4),
                       dict(rim=[Segment(None, (ZERO,))]*4)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                square(**change)
        for lo, hi in ((2, 1), (False, 1), (0, float("inf")), (0.1, 1)):
            with self.assertRaises(ValueError):
                Interval(lo, hi)


if __name__ == "__main__":
    unittest.main()
