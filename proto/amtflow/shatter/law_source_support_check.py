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


# ---------------------------------------------------------------- rational functions of K = k^2
class RF:
    """num(K) / D(K)^n with D = m + g K; num a coefficient list (ascending)."""
    def __init__(self, num, n, m, g):
        self.num, self.n, self.m, self.g = [F(x) for x in num], n, F(m), F(g)
        self.reduce()

    def reduce(self):
        root = -self.m/self.g
        while self.n > 0 and any(self.num) and self.at(root) == 0:
            # synthetic division by (K - root), then by g
            q, acc = [], F(0)
            for c in reversed(self.num):
                acc = acc*root + c
                q.append(acc)
            rem = q.pop()
            assert rem == 0
            self.num = [x/self.g for x in reversed(q)]
            self.n -= 1
        while len(self.num) > 1 and self.num[-1] == 0:
            self.num.pop()

    def at(self, K):
        return sum(c*K**i for i, c in enumerate(self.num))

    def lift(self, n):
        """same function with denominator power n >= self.n."""
        num = list(self.num)
        for _ in range(n - self.n):
            num = [a + b for a, b in zip([F(0)] + [self.g*x for x in num], [self.m*x for x in num] + [F(0)])]
        return num

    def __add__(self, o):
        n = max(self.n, o.n)
        a, b = self.lift(n), o.lift(n)
        L = max(len(a), len(b))
        a += [F(0)]*(L-len(a)); b += [F(0)]*(L-len(b))
        return RF([x+y for x, y in zip(a, b)], n, self.m, self.g)

    def kmul(self, c, kpow=0, dpow=0):
        """multiply by c K^kpow / D^dpow."""
        return RF([F(0)]*kpow + [c*x for x in self.num], self.n + dpow, self.m, self.g)

    def is_zero(self):
        return not any(self.num)

    def has_pole(self):
        return self.n > 0 and not self.is_zero()


def taylor(xi0, xi1, a0, a1, order, m, g, mu, eps, nu, c):
    """Fourier Taylor coefficients at t = 0 of the transverse plane system
       (m + g K) xi'' = -mu K xi - c K A',      eps A'' = -nu K A + c K xi'."""
    xi, A = [xi0, xi1], [a0, a1]
    for n in range(order - 1):
        xi.append((xi[n].kmul(-mu, 1) + A[n+1].kmul(-c, 1)).kmul(1, 0, 1))
        A.append((A[n].kmul(-nu, 1) + xi[n+1].kmul(c, 1)).kmul(1/eps))
    return xi, A


def vgrad_dot(xi, eta):
    """component j of sum_i d_j xi_i eta_i."""
    return [sum((xi[i].d(j+1)*eta[i] for i in range(3)), Poly()) for j in range(3)]


def cross(a, b):
    return [a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]]


def dot(a, b):
    return sum((a[i]*b[i] for i in range(3)), Poly())


def div3(v):
    return v[0].d(1) + v[1].d(2) + v[2].d(3)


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

    def test_euler_lagrange_signs(self):
        """delta L - eta.EL = d_t P0 + div P exactly, for
        L = m/2 xi_t^2 + g/2 (curl xi_t)^2 - mu/2 |grad xi|^2 + eps/2 A_t^2 - nu/2 (curl A)^2 + c curl A.curl xi_t.
        Material: m xi_tt + g curl curl xi_tt = mu Lap xi - c curl curl A_t  (MINUS).
        Field:    eps A_tt = -nu curl curl A + c curl curl xi_t                 (PLUS)."""
        t, x, y, z = X
        m, g, mu, eps, nu, c = F(3, 2), F(1, 6), F(1, 2), F(2), F(1), F(1, 3)
        xi = [x*y*t + z*t*t, y*z*x*t, x*x*t + y*t*t*z]
        A = [y*z*t*t, x*x*z + t*y, x*y*z*t]
        eta = [y*z*t + x, x*t*t, z*y*x + t]
        dt = lambda v: [p.d(0) for p in v]
        xt, xtt, At = dt(xi), dt(dt(xi)), dt(A)
        cc = lambda v: curl(curl(v))
        lapv = lambda v: [lap(p) for p in v]
        et = dt(eta)
        dL = (dot(xt, et)*m + dot(curl(xt), curl(et))*g
              - sum((dot([xi[i].d(j) for i in range(3)], [eta[i].d(j) for i in range(3)]) for j in (1, 2, 3)), Poly())*mu
              + dot(curl(A), curl(et))*c)
        EL = [-(xtt[i]*m) - cc(xtt)[i]*g + lapv(xi)[i]*mu - cc(At)[i]*c for i in range(3)]
        P0 = dot(xt, eta)*m + dot(curl(xt), curl(eta))*g + dot(curl(A), curl(eta))*c
        P = [cross(eta, curl(xtt))[j]*(-g) + cross(eta, curl(At))[j]*(-c) - vgrad_dot(xi, eta)[j]*mu
             for j in range(3)]
        self.assertTrue((dL - dot(eta, EL) - P0.d(0) - div3(P)).is_zero())
        wrong = [EL[i] + cc(At)[i]*(2*c) for i in range(3)]          # planted: + c curl curl A_t
        self.assertFalse((dL - dot(eta, wrong) - P0.d(0) - div3(P)).is_zero())
        zeta = [x*t + y, z*z*t, x*y]
        zt = dt(zeta)
        Att = dt(At)
        dLA = dot(At, zt)*eps - dot(curl(A), curl(zeta))*nu + dot(curl(zeta), curl(xt))*c
        ELA = [-(Att[i]*eps) - cc(A)[i]*nu + cc(xt)[i]*c for i in range(3)]
        Q0 = dot(At, zeta)*eps
        Q = [cross(zeta, curl(A))[j]*(-nu) + cross(zeta, curl(xt))[j]*c for j in range(3)]
        self.assertTrue((dLA - dot(zeta, ELA) - Q0.d(0) - div3(Q)).is_zero())

    def test_symbol_decompositions(self):
        """G Lap = -1/g + kap^2 G and G Lap^2 = kap^4 G + local (symbols at rational K)."""
        for m, g in ((F(3, 2), F(1, 6)), (F(2), F(8))):
            kap2 = m/g
            for K in (F(1, 3), F(2), F(17)):
                Gs = 1/(m + g*K)
                self.assertEqual(-K*Gs, -1/g + kap2*Gs)
                self.assertEqual(K*K*Gs, kap2*kap2*Gs + K/g - m/g**2)

    def test_counterexample_orders(self):
        """Compact ORIGINAL data. c != 0: xi = xi_t = A'_t = 0, A' = curl(f z) (symbol 1).
        Then xi_tt = 0, xi_ttt has the Yukawa pole; A'_ttt = 0, A'_tttt has it: E' ~ t^3, A' ~ t^4.
        Original E = E' + lam xi_tt is zero at t = 0 and exported at order t (lam != 0).
        c = 0: cancelled data xi0 = (m - g Lap) curl(phi z) (symbol D); export at xi_tttt.
        Old P1 data (xi0 = curl(f z), A' = 0) give A' ~ t^3 but E' ~ t^2, and E(0) = lam xi_tt(0)
        is noncompact when lam != 0."""
        m, g, mu, eps, nu = F(3, 2), F(1, 6), F(1, 2), F(2), F(1)
        Z0 = lambda: RF([0], 0, m, g)
        One = lambda: RF([1], 0, m, g)
        for c in (F(1, 3), F(-2)):
            xi, A = taylor(Z0(), Z0(), One(), Z0(), 6, m, g, mu, eps, nu, c)
            self.assertTrue(xi[2].is_zero())
            self.assertTrue(xi[3].has_pole())
            kap2 = m/g
            # xi_ttt = (c nu/eps) G Lap^2 A'0: exterior coefficient (c nu/eps) kap^4
            expect = RF([0, 0, c*nu/eps], 1, m, g)
            self.assertTrue((xi[3] + expect.kmul(-1)).is_zero())
            self.assertNotEqual(xi[3].at(-kap2), 0)
            for n in range(4):
                self.assertFalse(A[n].has_pole())
            self.assertTrue(A[3].is_zero())
            self.assertTrue(A[4].has_pole())                  # A'_tttt: A' ~ t^4, E' = A'_t ~ t^3
            # original data: A(0) = A'(0) + lam xi_t(0) = A'(0); E(0) = A'_t(0) + lam xi_tt(0) = 0
            for lam in (F(0), F(1, 4)):
                E = [A[n+1] + xi[n+2].kmul(lam) for n in range(4)]   # E^(n), n = 0..3
                self.assertTrue(E[0].is_zero())
                self.assertEqual(E[1].has_pole(), lam != 0)    # exported at order t iff lam != 0
                if lam == 0:                                   # E = E': compact through t^2, pole at t^3
                    self.assertFalse(E[1].has_pole() or E[2].has_pole())
                    self.assertTrue(E[3].has_pole())
        # c = 0 with the P2 cancellation and compact original data
        D = RF([m, g], 0, m, g)
        xi, A = taylor(D, Z0(), Z0(), Z0(), 6, m, g, mu, eps, nu, F(0))
        self.assertFalse(xi[2].has_pole())                    # compact acceleration
        self.assertTrue(xi[3].is_zero())
        self.assertTrue(xi[4].has_pole())                     # exported at t^4
        for lam in (F(0), F(1, 4)):
            self.assertFalse((A[1] + xi[2].kmul(lam)).has_pole())   # original E(0) compact
        # old P1 data: A' ~ t^3 so E' ~ t^2; with lam != 0 E(0) was noncompact
        xi, A = taylor(One(), Z0(), Z0(), Z0(), 6, m, g, mu, eps, nu, F(1, 3))
        self.assertTrue(xi[2].has_pole())
        self.assertTrue(A[2].is_zero() and A[3].has_pole())
        self.assertTrue(xi[2].kmul(F(1, 4)).has_pole())


if __name__ == "__main__":
    unittest.main(verbosity=2)
