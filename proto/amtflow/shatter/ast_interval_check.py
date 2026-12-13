"""Exact controls for AST-INTERVAL (1301455)."""
from fractions import Fraction as Q
import unittest

import ast_interval as ai
import ast_split as asp
import law_coincident as lc
import law_edge as le

ONE = Q(1)
HALF = Q(1, 2)
ROWS = ("I-A", "I-B", HALF, ONE)
CASES = ((Q(4, 5), Q(9, 10)), (ONE, ONE), (Q(6, 5), Q(11, 10)))


def residual(state, r):
    _, w, _, k, g = state
    return k+4*g/3-r*r*w


class Interval(unittest.TestCase):
    def test_transverse_drift_survives(self):
        # E parallel to the wave normal. δu_y mixes E_x with δF_xy;
        # neither the density slope nor F² supplies a compensating term.
        for lam, root in CASES:
            r, t = root**2, lam**6
            for e in (-HALF, HALF):
                bg = le.iso(lam, (e, 0, 0))
                M = asp.lagrangian(r, (1, 0, 0), bg, "I-B", D=ai.cancel(t, r),
                                   kappa=(lc.ALPHA, 0, 0), sqrt_mg=r, c=lc.ALPHA).H
                self.assertEqual(M[4][4], 0)
                self.assertEqual(lam*M[1][4], -lc.ALPHA*(1-r*r)*e*(1+e*e/(2*r*r)))
                self.assertEqual(M[1][4] == 0, r == 1)

    def test_loaded_fields(self):
        for lam, root in CASES:
            r, t = root**2, lam**6
            C = (1/r**2-1)/t
            on = ai.cancel(t, r)
            self.assertEqual(on, (1-r*r, C*r**4, -2*C*C*r**6))
            for D, kappa in ((on, (lc.ALPHA, Q(0), Q(0))),
                             (ai.slopes(t, r, HALF, -ONE), (lc.ALPHA, ONE, -HALF))):
                for e, b in ((0, HALF), (0, -HALF), (HALF, 0), (-HALF, 0), (HALF, -ONE)):
                    bg = le.iso(lam, (0, e, 0), (0, 0, b))
                    jet = ai.field_jet(lam, r, D, kappa, e, b)
                    h = jet.H
                    dm, x, df = asp.block(r, (1, 0, 0), bg, "I-A", (0, 1, 0),
                                          kappa=kappa, D=D, sqrt_mg=r)
                    bare = ai.response("I-A", lam, root, D)
                    self.assertEqual((dm, x, df), (h[0][0]-residual(bare, r), h[0][1], 0))
                    self.assertEqual(h[1][1], 0)
                    drift = kappa[0]*(1/r-r)
                    xb = -2*t*r*kappa[1]+t*kappa[0]*D[1]/r-drift*r*r
                    xe = -2*t*kappa[1]-t*kappa[0]*D[1]/r**2+drift*r
                    self.assertEqual(x, b*xb+e*xe)
                    if D == on:
                        self.assertEqual((xb, xe), (0, 0))

    def test_cauchy_and_wave_jets(self):
        for row in ROWS:
            for lam, root in CASES:
                r, t = root**2, lam**6
                for pp in (False, True):
                    for D in (ai.cancel(t, r), ai.slopes(t, r, -HALF, ONE)):
                        state = ai.response(row, lam, root, D, HALF, pp)
                        H, W, P, K, G = state
                        ref = ai.material_jet(row, lam, root, D, HALF, pp)
                        self.assertEqual((ref.c, ref.g, ref.H), (H, [-P, 0], [[K, 0], [0, G]]))
                        for v in (Q(0), r):
                            L = ai.material_jet(row, lam, root, D, HALF, pp, v)
                            self.assertEqual(L.H, [[W*v*v-K-4*G/3, 0], [0, W*v*v-G]])
                        if not pp and D == ai.cancel(t, r):
                            y = r*r-1
                            defect = 0 if isinstance(row, str) else 4*lc.ALPHA*t/3-row*lam**3
                            self.assertEqual(residual(state, r), r*defect+y*(W+y*H))

    def test_calibration_and_point_fit(self):
        for row in ROWS:
            for root in (Q(99, 100), ONE, Q(101, 100)):
                r = root**2
                D = ai.cancel(ONE, r)
                for pp in (False, True):
                    state = ai.response(row, ONE, root, D, pp=pp)
                    shifted = ai.response(row, ONE, root, D, ONE, pp)
                    offset = (HALF-state[2])/(shifted[2]-state[2])
                    fit = ai.response(row, ONE, root, D, offset, pp)
                    self.assertEqual(fit[2], HALF)
                    self.assertTrue(all(z > 0 for z in fit))
                    if pp:
                        self.assertEqual(residual(state, r), residual(shifted, r))
                    if r == 1:
                        self.assertEqual((offset, fit[3]), (0, 1))
                    elif isinstance(row, str):
                        self.assertEqual(residual(fit, r) > 0, r > 1)
                        self.assertNotEqual(residual(fit, r), 0)
                        if not pp:
                            delta = -residual(state, r)/(residual(shifted, r)-residual(state, r))
                            point = ai.response(row, ONE, root, D, delta)
                            self.assertEqual(residual(point, r), 0)
                            self.assertEqual(point[2], r*r*point[1]/(r*r-1))
                            self.assertNotEqual(point[2], HALF)
                    else:
                        self.assertLess(residual(fit, r), 0)

    def test_unloaded_maximum(self):
        for row in ROWS:
            for pp in (False, True):
                flat = ai.response(row, ONE, ONE, ai.cancel(ONE, ONE), pp=pp)
                for curvature in (Q(-1, 10), Q(-4)):
                    D = ai.slopes(ONE, ONE, Q(0), curvature)
                    H, W, P, K, G = curved = ai.response(row, ONE, ONE, D, pp=pp)
                    self.assertEqual((P, W, G), (HALF, flat[1], flat[4]))
                    self.assertEqual(K, 1+curvature*(3*W/2-H if pp else H))
                    self.assertEqual(K > 0, curvature == Q(-1, 10))
                    self.assertLess(residual(curved, ONE), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
