"""Exact checks for AST-DRIFT; no tolerance or physical evolution."""
from fractions import Fraction as Q
import unittest

import ast_drift as ad

RADII = (Q(9, 10), Q(1), Q(11, 10))
H = Q(1, 100)
K = ad.K


def tuned(r):
    return -K*(1-r*r)/r, -K*r*(1-r*r), Q(0)


class Drift(unittest.TestCase):
    def test_pullback_escape(self):
        # Post-freeze challenge, including Gauss (ν=0) and non-null covectors.
        for c in (Q(9, 16), Q(-1, 5)):
            for labels in ((1, 1, 1), (Q(3, 2), Q(4, 5), 1)):
                for k in ((Q(-4, 5), 1, 0, 0), (-2, 1, -3, 4)):
                    for z in ad.ID:
                        args = (k, labels, c, (H, -H, 2*H), (-H, 3*H, H), z)
                        self.assertEqual(ad.pullback_flux(*args, True), [0]*4)
                        if k[2]:
                            self.assertNotEqual(ad.pullback_flux(*args, False), [0]*4)

    def test_full_gauss(self):
        for r in RADII:
            for pp in (False, True):
                volume = 1/r if pp else r
                for n in (-1, 1):
                    for E, B in ((H, 0), (-H, 0), (0, H), (0, -H), (H, -H), (-H, -H)):
                        M = ad.hessian(r, r, (E, 0, 0), (B, 0, 0), n, pp)
                        R = ad.reduce_gauss(M)
                        self.assertEqual(M[5][1:5], [0]*4)
                        self.assertNotEqual(M[5][0], 0)  # scalar sector does change
                        self.assertEqual([row[3:5] for row in R[3:]], [[0, 0], [0, 0]])
                        F = (B*B-E*E/(r*r))*r/(2*volume)
                        G = E*B/volume
                        drift = K*(1-F-G)*(1-r*r)
                        self.assertEqual([row[3:5] for row in R[1:3]],
                                         [[-n*E*drift, -r*B*drift], [r*B*drift, -n*E*drift]])
                tilted = ad.hessian(r, r, (H, H, 0), pp=pp)
                self.assertLess(ad.reduce_gauss(tilted)[3][3], tilted[3][3])

    def test_exterior_roots(self):
        for r in RADII:
            for pp in (False, True):
                for E, B in ((H, 0), (0, -H), (-H, H)):
                    minors, report = ad.census(r, E=(E, 0, 0), B=(B, 0, 0), pp=pp)
                    self.assertGreater(min(minors), 0)
                    self.assertTrue(report["hyperbolic"], report)
                    self.assertEqual((report["above"], report["below"]),
                                     (0, 0) if r == 1 else (1, 1), report)

    def test_crossed_cancellation(self):
        for r in RADII:
            for n in (-1, 1):
                for E, B in ((H, 0), (0, -H), (-H, H)):
                    for shear in (tuned(r), (K, -K, K)):
                        M = ad.hessian(r, r, (E, 0, 0), (B, 0, 0), n, shear=shear, nonlinear=False)
                        R = ad.reduce_gauss(M)
                        a, b, d = (x-y for x, y in zip(shear, tuned(r)))
                        self.assertEqual((R[1][3], R[2][3]), (-n*r*(a*E+d*B), b*B+d*E))
                        self.assertEqual((R[2][4], R[1][4]), (R[1][3], -R[2][3]))

    def test_signed_shear(self):
        for r in (RADII[0], RADII[2]):
            for sign in (-1, 1):
                l = 1+sign*H
                # Axial stretch: exact cone form is b*(Hyy+Hzz) for tuned shear.
                P = ((1/l**2, 0, 0), (0, l, 0), (0, 0, l))
                R = ad.reduce_gauss(ad.hessian(r, r, P=P, shear=tuned(r)))
                value = tuned(r)[1]*2*(l*l-1/l**4)/3
                self.assertEqual([row[3:] for row in R[3:]], [[value, 0], [0, value]])
                self.assertLess(value*sign*(1-r*r), 0)
                # Transverse diagonal difference, then yz shear: isolate a,b,d.
                for P in (((1, 0, 0), (0, l, 0), (0, 0, 1/l)),
                          ((1, 0, 0), (0, 1, sign*H), (0, 0, 1))):
                    for a, b, d in (tuned(r), (K, -K, K)):
                        R = ad.reduce_gauss(ad.hessian(r, r, P=P, shear=(a, b, d)))
                        diff = P[1][1]**2-P[1][2]**2-P[2][2]**2
                        yz = P[1][1]*P[1][2]
                        self.assertEqual(R[3][3]-R[4][4], (r*r*a-b)*diff-4*r*d*yz)
                        self.assertEqual(R[3][4], (r*r*a-b)*yz+r*d*diff)


if __name__ == "__main__":
    unittest.main(verbosity=2)
