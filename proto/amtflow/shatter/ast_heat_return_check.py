"""Exact local identities only; none of these samples is a recurrent solution."""
from fractions import Fraction as Q
import unittest

import numpy as np

from ast_heat_return import axial, budget, dilation, equilibrium, vector
from sc1_recurrence_check import BOOSTS
from sc1_relax_check import ALPHA, ETA, MASSES


class HeatReturn(unittest.TestCase):
    def test_equilibria(self):
        for mass in MASSES:
            for null in (False, True):
                body, field, lam, w = axial(mass, null)
                W = field[0, 0]
                self.assertEqual(lam, int(not null))
                self.assertGreater(body.loss, 0)  # old R1 diagnostic would wrongly reject
                self.assertEqual(list(field.diagonal()[1:]), [W*w[0], W*lam*w[1], -W*lam*w[2]])
                self.assertEqual(field[0, 1]**2, W**2*w[0]*(1-lam**2))
                self.assertEqual(np.trace(field[1:, 1:]) < 0, not null)
                T = np.trace(body.Y)
                self.assertGreater(1-3*ALPHA-10*ALPHA*T/3, 0)
                factor = 1-25*ALPHA*T/(9*(1-3*ALPHA)+20*ALPHA*T)
                self.assertGreater(body.mu*min(body.Y.diagonal())*factor,
                                   max(field.diagonal()[1:])*(1-min(w)))
                self.assertGreater(min(w)*(body.m+body.heat)/body.s, 1+59*ALPHA*T/9)
                for L in BOOSTS:
                    V, trace = budget(body, field, L)
                    self.assertGreater(V, 0)
                    self.assertGreaterEqual(trace, -Q(5, 4)*body.mu*(T-3))

    def test_oblique_stress_bound(self):
        rejected = accepted = 0
        for a, b in ((Q(1, 4), Q(1)), (Q(3, 4), Q(4, 5)), (Q(1, 10), Q(2))):
            c = 1/(a*b)
            for d in (Q(1, 8), Q(1), Q(5), Q(40)):
                W, l, (u, v, w) = equilibrium((a, b, c), d)
                self.assertEqual(a+(1-u)*W, b+(1-v)*l*W)
                self.assertEqual(a+(1-u)*W, c-(1-w)*l*W)
                self.assertEqual(l*W*(w-v), (c-b)**2/(b+c+2*d))
                if l >= 1:  # formal equilibrium does not guarantee Maxwell realizability
                    self.assertLessEqual(a-W*u*(1-v), 0)
                    rejected += 1
                    continue
                accepted += 1
                self.assertGreater(l, 0)
                # Lower bound D0 on boosted field energy: test the 2x2 determinant.
                D0 = 1-u+l*l*u
                self.assertGreaterEqual((1-D0)*(u+D0), u*(1-l*l))
                self.assertGreaterEqual(W*(l*l*u-l*(w-v)), -Q(5, 4)*(a+b+c-3))
        self.assertTrue(accepted and rejected)

    def test_field_dilation(self):
        for null in (False, True):
            _, field, _, w = axial(MASSES[0], null)
            metric = np.diag([-Q(1), *(1/x for x in w)])
            velocity = vector(Q(1, 10), Q(-1, 20), 0)
            for L in BOOSTS:
                g = ETA @ L @ ETA
                m = g @ metric @ g.T
                T = L @ field @ L.T
                gradient = ETA.copy()
                gradient[0, 1] = gradient[1, 0] = Q(1, 3)
                direct, energy, work = dilation(T, m, velocity, gradient)
                self.assertEqual(direct, energy+work)
                self.assertNotEqual(work, 0)
                self.assertEqual(dilation(T, m, velocity, m)[2], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
