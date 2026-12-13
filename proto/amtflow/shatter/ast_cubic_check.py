"""Exact local C3 tests, freeze 79d7992. No trajectory integration."""
from fractions import Fraction as F
from itertools import product
import unittest

import numpy as np

from sc1_cone_check import (ALPHA, Cone, DIRS, HEATS, I3, MASSES, POLS, S,
                            energy, gammas, sdet, second, spow)
from sc1_relax_check import BOOST, ETA


def interaction(d, p, r):
    return d*d*d*(p*F(1, 3) + d*r*F(1, 4))


def curvature(c, a, n, time, space, p, r, boost=False):
    """Second variation of L, transforming both base and tangent covectors."""
    labels = S(np.column_stack((I3[:, 0]*0, c.P)),
               np.outer(c.P @ a, [time, *(space*n)]))
    if boost:
        labels = labels.mm(S(BOOST))
    h = labels.mm(S(ETA)).mm(labels.T())
    d = spow(sdet(h), F(1, 2), c.root**3) - 1
    return -second(energy(h, c.gamma, c.m, c.chi, c.root) + interaction(d, p, r))


def pressure(d, p, r):
    # Vary proper volume at fixed label count; differentiate total energy.
    volume = S(F(1), F(1))
    density = spow(volume, -1, F(1))*(1+d)
    return -(volume*interaction(density-1, p, r)).c[1]


def response(value, slope, sine):
    # Rational sin/cos pair at a chosen phase, or identity at the same value.
    if sine:
        assert value**2 + slope**2 == 1
        return S(value, slope, -value/2)
    return S(value, F(1))


class Cubic(unittest.TestCase):
    def test_action(self):
        shear = I3.copy()
        shear[0, 1] = F(1, 2)
        memory = gammas()[1]
        gram = shear @ shear.T
        self.assertTrue(np.any(gram @ memory != memory @ gram))
        shapes = [(I3, I3), (shear, memory)]
        roots = (F(39, 40), F(1), F(41, 40))
        n = DIRS[2]
        for m, heat, root, (labels, gamma) in product(MASSES, HEATS, roots, shapes):
            c = Cone(m, heat, root, gamma, labels*root)
            s, d = c.s, c.s-1
            self.assertTrue(abs(d) < F(1, 12) and 3 <= c.Tb < 5)
            for a, (p, r) in product((n, np.array([F(1), F(0), F(-1)]), POLS[0]),
                                     product((-1, 1), repeat=2)):
                dm = s*(p*d*d+r*d**3)*(a @ a)
                dq = s*s*(2*p*d+3*r*d*d)*(a @ n)**2
                inertia = curvature(c, a, n, 1, 0, p, r)
                q = -curvature(c, a, n, 0, 1, p, r)
                self.assertEqual(inertia, a @ c.M_claim() @ a + dm)
                self.assertEqual(q, c.Q_claim(a, n) + dq)
                self.assertTrue(0 < q < inertia)
                for boosted in (False, True):
                    self.assertEqual(curvature(c, a, n, 2, -3, p, r, boosted),
                                     4*inertia-9*q)
                if d:
                    self.assertNotEqual(inertia, a @ c.M_claim() @ a)
                    if a @ n:
                        self.assertNotEqual(q, c.Q_claim(a, n) + dq/2)

    def test_bounds_and_escape(self):
        b = F(1, 12)
        stiffness = 2*b+3*b*b
        inertia = (b*b+b**3)/(1-b)
        self.assertEqual((stiffness, inertia), (F(3, 16), F(13, 1584)))
        mixed = F(10, 3)
        lower = 1-3*ALPHA + 5*ALPHA*(F(20, 9)-(mixed/2)**2) - stiffness
        cost = F(20, 9)+mixed+1-(F(4, 3)-1)
        gap = min(MASSES)/(1+b)-5*ALPHA*cost-inertia-stiffness
        self.assertEqual(cost, F(56, 9))
        self.assertTrue(lower > 0 and gap > 0)
        for m in MASSES:
            c = Cone(m, F(0), F(41, 40), I3, I3*F(41, 40))
            n = DIRS[0]
            inertia = curvature(c, n, n, 1, 0, 10, 0)
            q = -curvature(c, n, n, 0, 1, 10, 0)
            self.assertTrue(q > inertia > 0)
            self.assertTrue(curvature(c, I3[:, 1], n, 1, 0, 10, 0) > 0)

    def test_exchange(self):
        for sine, d in product((False, True), (F(0), F(-1, 13), F(1, 14))):
            p = response(F(3, 5), F(-4, 5), sine)
            r = response(F(-5, 13), F(12, 13), sine)
            x, y = p.c[0], r.c[0]
            for i, field in enumerate((p, r)):
                k = 3+i
                def work(delta):
                    return interaction(delta, x if i else p, r if i else y)

                source = work(d).c[1]
                self.assertEqual(source, field.c[1]*d**k/k)
                # Polarize simultaneous density and field jets.
                mixed = (second(work(S(d, 1))) - second(work(S(d, -1))))/4
                self.assertEqual(mixed, field.c[1]*d**(k-1))
                # Pressure is linear in the response values; apply it to their slopes.
                dp = pressure(d, 0 if i else p.c[1], r.c[1] if i else 0)
                self.assertEqual(dp+source, (1+d)*mixed)
                if sine and d:
                    self.assertNotEqual(source, d**k/k)
                if not d:
                    self.assertEqual(work(d).c, [0, 0, 0])
                    self.assertEqual((mixed, dp), (0, 0))
            if not d:
                u = S(d, 1)
                self.assertEqual(interaction(u, x, y).c, [0, 0, 0])
                self.assertNotEqual(second(x*u*u*F(1, 2)), 0)

    def test_field_divergence(self):
        # Local jets at sin(phi)=1, sin(psi)=0 with cos(psi)=-1.
        # V_U enters only via the first derivative; keep its slots independent.
        d = F(1, 16)
        sources = [interaction(d, S(F(1), 0, F(-1, 2)), F(0)).c[1],
                   interaction(d, F(1), S(F(0), -1)).c[1]]
        divergence = np.zeros(4, dtype=object)
        force = np.zeros(4, dtype=object)
        for k, source in enumerate(sources):
            grad = BOOST[k+1] + (2+k)*BOOST[0]
            hess = np.outer(grad, grad) + ETA
            dv = F(2+k, 7)
            hess[0, 0] += np.trace(ETA @ hess) - dv - source
            force -= source*(ETA @ grad)
            for mu in range(4):
                g = S(grad, hess[mu])
                kinetic = sum(ETA[i, i]*S(grad[i], hess[mu, i])*
                              S(grad[i], hess[mu, i]) for i in range(4))*F(1, 2)
                raised_mu = S(grad[mu], hess[mu, mu])*ETA[mu, mu]
                lag_cost = kinetic + S(F(0), dv*grad[mu])
                stress_row = g*raised_mu
                divergence += ETA @ stress_row.c[1] - lag_cost.c[1]*ETA[mu]
        self.assertTrue(np.array_equal(divergence, -force))
        self.assertTrue(force[0] and np.any(force[1:]))
        self.assertFalse(np.array_equal(divergence, force))

    def test_parity(self):
        for d, (p, r) in product((F(1, 13), F(1, 40)),
                                  ((F(1), F(0)), (F(0), F(1)), (F(-3, 5), F(5, 13)))):
            plus, minus = pressure(d, p, r), pressure(-d, p, r)
            even, odd = (plus+minus)/(2*d*d), (plus-minus)/(2*d**3)
            self.assertEqual(even, p+3*r*d*d/4)
            self.assertEqual(odd, 2*p/3+r)
            det = 1-d*d/2
            self.assertTrue(det > 0)
            self.assertEqual((even-3*d*d*odd/4)/det, p)
            self.assertEqual((odd-2*even/3)/det, r)
            self.assertNotEqual(plus, (1+d)*(p*d*d+r*d**3))

    def test_onset(self):
        for eps in (F(1, 20), F(-1, 20)):
            div, speed2 = -2*eps, 3*eps**2
            lab = S(F(1), 0, -div/2)
            proper = lab*spow(S(F(1), 0, -speed2), F(1, 2), F(1))
            a = proper.c[2]
            self.assertEqual(a, -(div+speed2)/2)
            self.assertNotEqual(a, lab.c[2])
            # Leading monomials: -U_tt = H_U, neutral data.
            fields = []
            for k in (3, 4):
                power = 2*k+2
                source = a**k/k
                fields.append((power, -source/(power*(power-1)), source))
            (i, x, fx), (j, y, fy) = fields
            self.assertEqual((i, x, j, y), (8, -a**3/168, 10, -a**4/360))
            charge = (j-i)*x*y
            self.assertEqual((i+j-1, charge), (17, a**7/30240))
            self.assertEqual(17*charge, y*fx-x*fy)
            self.assertTrue(eps*charge > 0 and -eps*charge < 0)
        # Two equal-integral constant cells, a moment control only.
        for scale in (1, 2):
            volume = scale**3
            outer = -F(1, volume)
            self.assertEqual(1+volume*outer, 0)
            moment = 1+volume*outer**7
            self.assertEqual(moment, 1-F(1, scale**18))
            self.assertEqual(moment > 0, scale > 1)


if __name__ == "__main__":
    unittest.main()
