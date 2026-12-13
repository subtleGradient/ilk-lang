"""Exact adversarial checks for AST-NONLINEAR-REVIEW."""
from fractions import Fraction as Q
import unittest

import ast_nonlinear_review as ar
from ast_nonlinear_review import N, Y, Z, VOLUME, dot, scale

ZERO = (0, 0, 0)
EPS = Q(1, 100)


def transverse(H):
    return H[3:5]


def nonzero(rows):
    return any(any(row) for row in rows)


class NonlinearReview(unittest.TestCase):
    def test_frame(self):
        self.assertEqual([dot(a, b) for a in (N, Y, Z) for b in (N, Y, Z)],
                         [1, 0, 0, 0, 1, 0, 0, 0, 1])
        self.assertNotEqual(dot(ar.P[0], ar.P[1]), 0)
        M = ar.matmul(ar.transpose(ar.R), ar.R)
        self.assertNotEqual(M[0][1], 0)
        self.assertEqual(len({dot(row, row) for row in ar.R}), 3)
        _, m, _ = ar.geometry(False)
        self.assertEqual([[x.c for x in row[1:]] for row in m[1:]], M)

    def test_protected_rows(self):
        for frozen in (False, True):
            for e in (-EPS, EPS):
                for kind, E, B in (("null", scale(-e, Y), scale(e, Z)),
                                   ("electric", scale(e, N), ZERO),
                                   ("magnetic", ZERO, scale(e, N)),
                                   ("both", scale(e, N), scale(-2*e, N))):
                    with self.subTest(kind=kind, frozen=frozen, load=e):
                        action, volume, F, G, dh, axion = ar.action(E, B, frozen)
                        self.assertEqual((F.c, G.c), ((dot(B, B)-dot(E, E))/2, dot(E, B)))
                        # Independently switch on every Hessian basis element of L(h,F,G).
                        coords = [dh[i][j] for i in range(3) for j in range(i, 3)]+[F, G]
                        for i, x in enumerate(coords):
                            self.assertEqual(x.g[3:5], [0, 0])
                            for y in coords[i:]:
                                term = volume*(x-x.c)*(y-y.c)
                                self.assertFalse(nonzero(transverse(term.H)))
                        self.assertFalse(nonzero(transverse((volume*G).H)))
                        self.assertFalse(nonzero(transverse(axion.H)))
                        self.assertEqual(any(axion.H[5][:3]), kind in ("magnetic", "both"))
                        kappa = 1-F.c-3*G.c-3*F.c**2
                        self.assertGreater(kappa, 0)
                        self.assertEqual(transverse(action.H), transverse((-kappa*volume*F).H))
                        self.assertEqual([row[3:] for row in transverse(action.H)], [[0]*3]*2)
                        R = ar.reduced(action.H)
                        self.assertEqual(transverse(R), [row[:5] for row in transverse(action.H)])
                        for j in range(3):
                            sn = [dot(row, N) for row in ar.remainder(j)]
                            for i, p in enumerate((Y, Z)):
                                if kind == "null":
                                    current = -e*dot(p, Y)*dot(N, sn)
                                else:
                                    current = dot(p, ar.cross(sn, B))-dot(E, N)*dot(p, sn)
                                self.assertEqual(R[3+i][j], 0 if frozen else -VOLUME*kappa*current)
                        self.assertEqual(nonzero(transverse(R)), not frozen)
                        if kind != "null":
                            self.assertNotEqual(kappa, 1)
                            self.assertNotEqual(action.H[5][5], VOLUME*kappa)
                            self.assertTrue(any(action.H[5][:3]))

    def test_unprotected_controls(self):
        for kind, E, B in (("counter", scale(EPS, Y), scale(EPS, Z)),
                           ("tilted", tuple(EPS*(n+y) for n, y in zip(N, Y)), ZERO)):
            action, V, F, G, _, axion = ar.action(E, B)
            self.assertTrue(any(F.g[3:5]))
            self.assertTrue(any(G.g[3:5]))
            self.assertTrue(nonzero(transverse(axion.H)))
            self.assertTrue(nonzero([row[3:5] for row in transverse(action.H)]))
            self.assertNotEqual(transverse(action.H), transverse((-V*F).H))
            if kind == "tilted":
                self.assertLess(ar.reduced(action.H)[3][3], action.H[3][3])


if __name__ == "__main__":
    unittest.main(verbosity=2)
