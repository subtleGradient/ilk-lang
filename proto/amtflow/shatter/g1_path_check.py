"""Exact P1 controls; run from the shatter directory or by file path."""
from fractions import Fraction as F
import unittest

from g1_cone import certificate
from g1_cone_check import axes, positive, reduced, zero
from g1_path import (alpha, epsilon, increment, initial, middle, r, s, state,
                     strong, trace, uniform_bounds, weak, witness)


def margins(m, x, limit):
    e, chi = state(x, limit)
    return certificate(m=m, alpha=alpha, r=r, s=s, trace=trace(x), chi=chi,
                       electric2=e*e, magnetic2=0)


def pencil_state(m, x, limit):
    e, chi = state(x, limit)
    shape = [[x**-2, 0, 0], [0, x, 0], [0, 0, x]]
    return m, s, shape, [0, e, 0], zero, chi, r


class Path(unittest.TestCase):
    def test_rates_and_energy(self):
        for limit in (weak, middle, strong):
            e0, chi0 = state(initial, limit)
            self.assertEqual(chi0, 0)
            self.assertEqual(state(F(1), limit)[0], limit)
            for x in (initial, F(7, 6), witness, F(1)):
                e, chi = state(x, limit)
                # Time in units of tau. Check every metric component.
                dx = (1-x**3)/(3*x)
                rates = (2*x*dx, -dx/x**2, -dx/x**2)
                for rate, gamma in zip(rates, (x*x, 1/x, 1/x)):
                    self.assertEqual(rate, 1-trace(x)*gamma/3)
                dD = alpha*s*s*(1-x**-3)*dx
                power = alpha*s*s*sum((y-trace(x)/3)**2 for y in (x**-2, x, x))/2
                self.assertEqual(dD, -power)
                self.assertEqual(epsilon(x)*e, epsilon(initial)*e0)
                heat_rate = power*(1-e*e/alpha)
                dfield = -2*e*dD/(alpha*epsilon(x))
                dW = dD*e*e/alpha+epsilon(x)*e*dfield
                self.assertEqual(dD+heat_rate+dW, 0)
                self.assertEqual(increment(x)+s*chi+epsilon(x)*e*e/2,
                                 increment(initial)+epsilon(initial)*e0*e0/2)
                if x > 1:
                    self.assertGreater(dfield, 0)
                    self.assertGreater(heat_rate, 0)
                    self.assertNotEqual(2*dD*e/alpha, 0)  # fixed E violates Ampere
                    self.assertNotEqual(dD+power+dW, 0)  # uncoupled heat

    def test_containment_and_loss(self):
        self.assertTrue(all(v > 0 for v in uniform_bounds(weak).values()))
        self.assertTrue(all(v > 0 for v in uniform_bounds(middle, pure_electric=True).values()))
        bounds = uniform_bounds(strong, pure_electric=True)
        self.assertGreater(min(bounds["time"], bounds["space_sign"]), 0)
        for limit in (weak, middle, strong):
            print("limit", limit, "uniform", uniform_bounds(limit, pure_electric=limit != weak))
            for m in (F(1, 2), F(1)):
                self.assertTrue(margins(m, initial, limit)["certified"])
                for x in (witness, F(1)):
                    result = margins(m, x, limit)
                    self.assertEqual(result["certified"], limit == weak)
                    if limit == middle:
                        self.assertLess(result["margins"]["space"], 0)
                        self.assertGreater(result["margins"]["light"], 0)

    def test_strict_order(self):
        # Use the same bounds as middle until strong first reaches E=middle.
        self.assertLess(state(initial, strong)[0], middle)
        self.assertGreater(state(witness, strong)[0], middle)
        D = alpha*(epsilon(1)*strong/middle-alpha/2)/2
        self.assertTrue(increment(witness) < D < increment(initial))
        nu = alpha/2+D/alpha
        loss_lower = 2*s*s*D*middle**2/(alpha**2*nu)
        self.assertGreater(loss_lower, alpha*s*s/3)

    def test_mixed_minor(self):
        for m in (F(1, 2), F(1)):
            for limit in (weak, middle, strong):
                jet = pencil_state(m, witness, limit)
                _, p = reduced(jet, axes, 1)
                self.assertTrue(all(p[i][i] > 0 for i in range(5)))
                # Compare metric/cofactor jets to the explicit rank-one null variation.
                _, _, _, (_, e, _), _, chi, _ = jet
                T, j, D = trace(witness), witness**-2, increment(witness)
                M = s*(m+chi)+s*s*(1-3*alpha+4*alpha*T/3-alpha*j)
                K = s*s*(1-3*alpha+20*alpha*T/9-7*alpha*j/3)
                d = s*(s-1)+alpha*s*s*(4*T/3-3-j)
                q = e*e/alpha
                self.assertEqual(p[0][0], (1-q)*(M-K)+q*((m+1+chi)*s+D))
                self.assertEqual(p[0][3], e*(2*d-D)/alpha)
                self.assertEqual(p[3][3], D/alpha)
                det = p[0][0]*p[3][3]-p[0][3]**2
                print("m", m, "limit", limit, "negative mixed minor:", det < 0)
                if limit == strong:
                    self.assertLess(det, 0)
                else:
                    self.assertTrue(positive(p))


if __name__ == "__main__":
    unittest.main()
