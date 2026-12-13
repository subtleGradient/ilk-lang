"""Exact probes of unloaded rigidity, AST-UNLOADED."""
from fractions import Fraction as Q
import unittest

import ast_unloaded as au
import law_finite as lf
import law_nonlinear as ln

ONE = Q(1)
ZERO = Q(0)
X, Y, Z = au.AXES


class Unloaded(unittest.TestCase):
    def test_gauge_and_gauss(self):
        n = (Q(3, 5), Q(4, 5), ZERO)
        k = (-1, *n)
        E, B = (1, 2, 3), (-2, 1, 1)
        scale = [[au.ETA[i]*int(i == j) for i in au.J] for j in au.J]
        self.assertEqual(au.flux(n, E, B, scale), [0]*4)
        dm = au.sym(k, (0, 1, 2, 3))
        current = au.flux(n, E, B, dm)
        self.assertNotEqual(current[0], 0)
        self.assertEqual(current, [current[0]*x for x in (1, *n)])
        # A transverse spatial trace is invisible to this direction, not to every direction.
        trace = [[Q(i == j and i in (2, 3)) for j in au.J] for i in au.J]
        self.assertEqual(au.flux(X, E, B, trace)[2:], [0, 0])
        self.assertNotEqual(au.flux(Y, E, B, trace)[1], 0)

    def test_null_alone_misses_a_derivative(self):
        # At identity, dC[H]=tr(H)I−H is isotropic and kills every co-propagating probe.
        n = (Q(3, 5), Q(4, 5), ZERO)
        dh = au.sym(Z, n)
        trace = sum(dh[i][i] for i in au.I)
        S = [[trace*int(i == j)-dh[i][j] for j in au.I] for i in au.I]
        dm = [[0]*4]+[[0, *row] for row in S]
        B = ln.cross(n, Z)
        self.assertEqual(au.dot(Z, au.flux(n, (0, 0, -1), B, dm)[1:]), 0)
        self.assertEqual(au.dot(Z, au.flux(n, n, (0, 0, 0), dm)[1:]), 1)

    def test_ranks(self):
        directions = [X, Y, Z, (Q(3, 5), Q(4, 5), ZERO),
                      (Q(4, 5), ZERO, Q(-3, 5)), (ZERO, Q(3, 5), Q(4, 5))]
        strained = ((ONE, Q(1, 5), ZERO), (ZERO, Q(9, 10), Q(-1, 4)), (ZERO, ZERO, Q(6, 5)))
        for P, scales in ((au.AXES, (ONE, ONE, ONE)), (strained, (Q(6, 5), Q(7, 6), Q(8, 7)))):
            rows = []
            for n in directions:
                probes = list(au.probe_rows(n, P, scales))
                self.assertEqual(lf.rank([out for _, out, _ in probes]), 5)
                rows.extend(probes)
            def rank(kinds):
                return lf.rank([row for kind, _, row in rows if kind in kinds])
            self.assertLess(rank({"null"}), 36)
            self.assertLess(rank({"electric", "magnetic"}), 36)
            for kind in ("electric", "magnetic"):
                self.assertEqual(rank({"null", kind}), 36)

    def test_gapped_sc1(self):
        for mass in (Q(1, 2), ONE):
            for lam in (Q(99, 100), ONE, Q(101, 100)):
                r = au.speed(lam)
                self.assertEqual(r < 1, lam != 1)
                for eps in (Q(-1, 100), Q(1, 100)):
                    for frozen in (False, True):
                        def block(x):
                            return au.witness(x*r, lam, mass, eps, frozen)
                        A, P, N = block(0), block(1), block(-1)
                        kinetic = [[(P[i][j]+N[i][j])/2-A[i][j] for j in range(2)] for i in range(2)]
                        self.assertGreater(kinetic[0][0], 0)
                        self.assertGreater(ln.det(kinetic), 0)
                        self.assertGreater(P[0][0], 0)
                        self.assertEqual(P[1][1], 0)
                        fails = not frozen and lam != 1
                        t = lam**6
                        slope = 4*(t-1)/r - (1/r**2-1)/(3*t)  # λ² c′(t)
                        self.assertEqual(P[0][1], 0 if frozen else 2*ln.ALPHA*r**3*t*slope*eps)
                        self.assertEqual(ln.det(P) < 0, fails)
                        xs = list(map(Q, range(-2, 3)))
                        poly = lf.interpolate(xs, [ln.det(block(x)) for x in xs])
                        report = lf.root_report(poly)
                        self.assertTrue(report["hyperbolic"], report)
                        self.assertEqual(report["above"], int(fails), report)


if __name__ == "__main__":
    unittest.main(verbosity=2)
