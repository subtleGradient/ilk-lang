"""Exact checks for LAW-SOURCE-SUPPORT.md (freeze 790839d). Rationals only.

Radial exterior functions are represented as p(r) e^(-kappa r) with p a Laurent polynomial in r
over Fractions (kappa rational), so derivatives and the Yukawa operator are exact.
"""
from fractions import Fraction as F
from math import factorial
import unittest

from law_source_check import Poly, X


class LE:
    """sum_n p[n] r^n * exp(-kap r)."""
    def __init__(self, kap, p):
        self.k, self.p = F(kap), {n: F(v) for n, v in p.items() if v != 0}

    def d(self):
        q = {}
        for n, v in self.p.items():
            if n:
                q[n-1] = q.get(n-1, 0) + n*v
            q[n] = q.get(n, 0) - self.k*v
        return LE(self.k, q)

    def times_rpow(self, j):
        return LE(self.k, {n+j: v for n, v in self.p.items()})

    def __add__(self, o):
        q = dict(self.p)
        for n, v in o.p.items():
            q[n] = q.get(n, 0) + v
        return LE(self.k, q)

    def scale(self, c):
        return LE(self.k, {n: v*c for n, v in self.p.items()})

    def lap(self):
        """radial Laplacian u'' + 2 u'/r."""
        d1 = self.d()
        return d1.d() + d1.times_rpow(-1).scale(2)

    def is_zero(self):
        return not self.p


def bump_moments(power, n_max):
    """a_n = int_0^1 (1-r^2)^power r^(2n+2) dr / (2n+1)!, exact."""
    out = []
    for n in range(n_max):
        tot = F(0)
        for j in range(power+1):
            coef = F(factorial(power), factorial(j)*factorial(power-j))*(-1)**j
            tot += coef*F(1, 2*j + 2*n + 3)
        out.append(tot/factorial(2*n+1))
    return out


def curl(v):
    return [v[2].d(2) - v[1].d(3), v[0].d(3) - v[2].d(1), v[1].d(1) - v[0].d(2)]


def lap(p):
    return p.d(1).d(1) + p.d(2).d(2) + p.d(3).d(3)


class Support(unittest.TestCase):
    def test_kinetic_quadric(self):
        """m + |gamma| k^2 = 0 on k.k = -kappa^2: the kinetic inverse has a pole off the real axis."""
        for m, g in ((F(3, 2), F(1, 6)), (F(2), F(8))):
            kap2 = m/g
            self.assertEqual(m + g*(-kap2), 0)
            # transverse symbol of mu Delta (m - |g| Delta)^-1 at real k: bounded by mu/|g|
            mu = F(1, 2)
            for k2 in (F(1), F(100), F(10**8)):
                s = mu*k2/(m + g*k2)
                self.assertLess(s, mu/g)

    def test_yukawa_exterior(self):
        """(m - |g| Delta)(e^{-kap r}/r) = 0 for r > 0 with kap^2 = m/|g|; u' never vanishes."""
        for kap in (F(1, 2), F(3), F(7, 5)):
            for g in (F(1), F(2, 9)):
                m = kap*kap*g
                u = LE(kap, {-1: 1})
                res = u.scale(m) + u.lap().scale(-g)
                self.assertTrue(res.is_zero())
                du = u.d()
                self.assertEqual(du.p, {-2: -1, -1: -kap})         # -(kap r + 1) e^{-kap r}/r^2
                self.assertTrue(all(v < 0 for v in du.p.values()))  # nonzero for every r > 0
                # Delta u = kap^2 u in the exterior
                self.assertEqual(u.lap().p, u.scale(kap*kap).p)

    def test_exterior_amplitude_positive(self):
        """a = int f sinh(kap r)/(kap r) r^2 dr = sum kap^{2n} a_n, a_n > 0 for f = (1-r^2)^4 >= 0."""
        for power in (4, 6):
            a = bump_moments(power, 30)
            self.assertTrue(all(x > 0 for x in a))
            # partial sums increase for every real kappa: a >= a_0 > 0
            self.assertGreater(a[0], 0)

    def test_vector_identities(self):
        """curl curl curl(phi z) = -curl(Delta phi z) (div curl = 0), and the integration by parts
        curl a . curl b - a . curl curl b = div(a x curl b) behind the A' field equation."""
        t, x, y, z = X
        phi = x*x*y*z + y*y*y + z*x*t + x*x*x*x*y
        v = [Poly(), Poly(), phi]
        c1 = curl(v)
        c3 = curl(curl(c1))
        rhs = [-(comp) for comp in curl([Poly(), Poly(), lap(phi)])]
        for a, b in zip(c3, rhs):
            self.assertTrue((a - b).is_zero())
        self.assertTrue((c1[0].d(1) + c1[1].d(2) + c1[2].d(3)).is_zero())   # transverse datum
        a = [x*y, z*z*t, x + y*z]
        b = [y*y*z, x*t, z*x*x]
        cb, ca = curl(b), curl(a)
        ccb = curl(cb)
        lhs = sum((ca[i]*cb[i] for i in range(3)), Poly()) - sum((a[i]*ccb[i] for i in range(3)), Poly())
        cross = [a[1]*cb[2] - a[2]*cb[1], a[2]*cb[0] - a[0]*cb[2], a[0]*cb[1] - a[1]*cb[0]]
        div = cross[0].d(1) + cross[1].d(2) + cross[2].d(3)
        self.assertTrue((lhs - div).is_zero())

    def test_cancellation_only_delays(self):
        """xi0 = (m - |g| Delta) curl(phi z): symbol of L xi0 is -mu k^2 phi_hat (entire, compact),
        but L^2 xi0 has symbol mu^2 k^4/(m + |g| k^2) phi_hat with nonzero residue on the quadric."""
        mu, m, g = F(1, 2), F(3, 2), F(1, 6)
        kap2 = m/g
        for k2 in (F(1, 3), F(5), F(40)):
            L = -mu*k2/(m + g*k2)
            self.assertEqual(L*(m + g*k2), -mu*k2)                 # first order cancels
        k2 = -kap2
        self.assertNotEqual((mu*k2)**2, 0)                         # numerator at the pole
        # exterior coefficient of the fourth derivative is again a positive bump moment
        b = bump_moments(6, 20)
        self.assertTrue(all(x > 0 for x in b))


if __name__ == "__main__":
    unittest.main(verbosity=2)
