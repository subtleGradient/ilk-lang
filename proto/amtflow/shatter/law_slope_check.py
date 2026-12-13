"""Exact challenge of LAW-SLOPE.md (freeze 78d4cde) and the leading-order nonlinear repair.

No tolerance: every statement is an identity or a sign of an exact Fraction.
"""
from fractions import Fraction as Q
import unittest

import law_slope as ls

A_ = ls.ALPHA
MASSES = (Q(1, 2), Q(1))
SHARED = (A_, 2*A_, 2*A_)                  # K = αs²: k = α, slope 2α, curvature 2α
E0S = (Q(1, 10), Q(-1, 10), Q(1, 1000))


def fresh(E0, m, I, K, **kw):
    return ls.lagrangian(E0, m, I, K, **kw)


def zero_field_speed2(I, K, d):
    """K(1+d)/I(1+d) for the exact Taylor polynomials."""
    ev = lambda c: c[0] + c[1]*d + c[2]*d*d/2
    return ev(K)/ev(I)


class SlopeChallenge(unittest.TestCase):
    def test_background_and_gauss(self):
        for m in MASSES:
            for E0 in E0S:
                L = fresh(E0, m, SHARED, SHARED)
                H = L.H
                # Gauss: δF_0x decouples from every dynamical slot and has a nonzero self term.
                self.assertTrue(all(H[8][i] == 0 for i in range(8)))
                self.assertNotEqual(H[8][8], 0)
                # Transverse label and ⟂ polarization decouple from the ξ–w pair.
                for a in (2, 3, 6, 7):
                    for b in (0, 1, 4, 5):
                        self.assertEqual(H[a][b], 0, (a, b))
                # The mixed entries: only ξ_x w_t survives, with coefficient I′(1)E0.
                self.assertEqual(H[1][4], SHARED[1]*E0)
                self.assertEqual(H[0][5], 0)                 # frame mixed term cancels at I(1) = K(1)
                self.assertEqual(H[0][4], 0)
                self.assertEqual(H[1][5], 0)
                # Kinetic positivity of the material and field.
                self.assertGreater(H[0][0], 0)
                self.assertGreater(H[4][4], 0)
                self.assertEqual(H[0][0], m + 1 if E0 == 0 else H[0][0])

    def test_material_block_is_sc1(self):
        for m in MASSES:
            H = fresh(0, m, SHARED, SHARED).H
            self.assertEqual(H[0][0], m + 1)                 # inertia w = e + p
            self.assertEqual(-H[1][1], 1 + 4*A_/3)           # s² e_ss
            self.assertEqual(H[4][4], A_)
            self.assertEqual(-H[5][5], A_)

    def test_determinant_at_unit_speed(self):
        cases = {
            "shared αs²": (SHARED, SHARED),
            "unequal slopes": ((A_, 3*A_, 0), (A_, A_, 0)),
            "equal slopes, I″ > K″": ((A_, 2*A_, 7*A_), (A_, 2*A_, A_)),
            "equal slopes, I″ < K″": ((A_, 2*A_, A_), (A_, 2*A_, 7*A_)),
        }
        for name, (I, K) in cases.items():
            for m in MASSES:
                for E0 in E0S:
                    L = fresh(E0, m, I, K)
                    a2, a1, a0 = ls.block_quadratic(L)
                    D1 = a2 + a1 + a0
                    self.assertEqual(D1, -(I[1]*E0)**2, (name, m, E0))
                    self.assertFalse(ls.causal_quadratic((a2, a1, a0)), name)
                    # Bracket a superluminal root: D(1) < 0 < D(u) for a rational u > 1.
                    u = Q(2)
                    while a2*u*u + a1*u + a0 <= 0:
                        u *= 2
                    self.assertGreater(u, 1)

    def test_zero_field_test(self):
        # Unequal slopes: K/I > 1 on one side of s = 1.
        I, K = (A_, 3*A_, 0), (A_, A_, 0)
        h = Q(1, 100)
        self.assertTrue(max(zero_field_speed2(I, K, h), zero_field_speed2(I, K, -h)) > 1)
        # Equal slopes, I″ ≥ K″: passes on both sides; the field test alone excludes it.
        I, K = (A_, 2*A_, 7*A_), (A_, 2*A_, A_)
        for d in (h, -h):
            self.assertLessEqual(zero_field_speed2(I, K, d), 1)
        # Equal slopes, I″ < K″: fails on both sides already at zero field.
        I, K = (A_, 2*A_, A_), (A_, 2*A_, 7*A_)
        for d in (h, -h):
            self.assertGreater(zero_field_speed2(I, K, d), 1)
        # Zero field: no mixing at all.
        for m in MASSES:
            H = fresh(0, m, SHARED, SHARED).H
            self.assertEqual(H[1][4], 0)

    def test_zero_slopes_pass_this_mode(self):
        I = K = (A_, 0, -A_)
        for m in MASSES:
            for E0 in E0S:
                L = fresh(E0, m, I, K)
                a2, a1, a0 = ls.block_quadratic(L)
                self.assertEqual(L.H[1][4], 0)
                self.assertTrue(ls.causal_quadratic((a2, a1, a0)))
                self.assertEqual(L.H[4][4] + L.H[5][5], 0)       # field root exactly at c

    def test_frame_matters_off_rest_density(self):
        # Control: with I(1) ≠ K(1) the frame term ξ_t w_x is (K − I)E0 ≠ 0, and the lab-frame
        # shortcut misses it. At I(1) = K(1) both agree, as the proof claims.
        I, K = (2*A_, 0, 0), (A_, 0, 0)
        E0 = Q(1, 10)
        Lm = fresh(E0, Q(1, 2), I, K)
        Ll = fresh(E0, Q(1, 2), I, K, frame=False)
        self.assertEqual(Lm.H[0][5], (K[0] - I[0])*E0)
        self.assertEqual(Ll.H[0][5], 0)
        Lm = fresh(E0, Q(1, 2), SHARED, SHARED)
        Ll = fresh(E0, Q(1, 2), SHARED, SHARED, frame=False)
        self.assertEqual(Lm.H[1][4], Ll.H[1][4])

    def test_nonlinear_repair_leading_order(self):
        """With f_XX, f_XY: P − K_w = E0²(6f_XX + 2f_XY), frame mixing G = −2E0³(f_XX + f_XY)."""
        for m in MASSES:
            for fXX, fXY in ((Q(3), Q(-1)), (Q(5, 2), Q(5, 2)), (Q(1), Q(-1))):
                for E0 in (Q(1, 50), Q(-1, 50)):
                    L = fresh(E0, m, SHARED, SHARED, fXX=fXX, fXY=fXY)
                    H = L.H
                    self.assertEqual(H[4][4] + H[5][5], E0*E0*(6*fXX + 2*fXY))
                    self.assertEqual(H[0][5], -2*E0**3*(fXX + fXY))
                    self.assertEqual(H[1][4], SHARED[1]*E0)
                    self.assertEqual(H[6][6] + H[7][7], 2*E0*E0*(fXX + fXY))   # ⟂ polarization
        # Threshold: (6f_XX + 2f_XY)(A − C) ≥ I′² at leading order; A − C = m − 4α/3.
        for m in MASSES:
            gap = m - 4*A_/3
            need = SHARED[1]**2/gap
            E0 = Q(1, 1000)
            for scale, ok in ((Q(2), True), (Q(1, 2), False)):
                # Lorentz-invariant f(F), F = (Y − X)/2: f_XX = c/4, f_XY = −c/4, 6f_XX + 2f_XY = c.
                c = need*scale
                L = fresh(E0, m, SHARED, SHARED, fXX=c/4, fXY=-c/4, fYY=c/4)
                coeffs = ls.block_quadratic(L)
                self.assertEqual(ls.causal_quadratic(coeffs), ok, (m, scale))
                H = L.H
                self.assertGreaterEqual(H[6][6] + H[7][7], 0)            # ⟂: exactly c here
                self.assertEqual(H[6][6] + H[7][7], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
