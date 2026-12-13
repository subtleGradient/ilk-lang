"""Exact checks for LAW-SOURCE-LOADED.md (freeze cfcadb6). Rationals only.

Transverse plane pair (xi, A) on a homogeneous rest background, G1 coefficients eps, nu, with
L = 1/2 w xi_t^2 - 1/2 mu xi_x^2 + 1/2 eps E^2 - 1/2 nu B^2
    - kE E.W_E + kB B.W_B + 1/2 bE W_E^2 - 1/2 bB W_B^2,     E = A_t, W_E = xi_tt, W_B = xi_tx.
Hermitian symbol (Om = omega^2):
    K11 = w Om - mu k2 + bE Om^2 - bB k2 Om,  K12 = i omega (kE Om - kB k2),  K22 = eps Om - nu k2.
"""
from fractions import Fraction as F
import unittest

from law_source_check import Poly, X, Z, exterior

ALPHA = F(1, 137)
G = F(1, 2)*ALPHA                       # g = P_c alpha


def symbol(Om, k2, w, mu, eps, nu, kE, kB, bE, bB):
    W = Z(Om, 0, 1)
    K11 = Z(Om, w*Om - mu*k2 + bE*Om*Om - bB*k2*Om)
    K12 = Z(Om, 0, 0, 0, kE*Om - kB*k2)                 # i omega (...)
    K22 = Z(Om, eps*Om - nu*k2)
    d11 = Z(Om, 0, 2*(w + 2*bE*Om - bB*k2))
    d12 = Z(Om, 0, 0, 3*kE*Om - kB*k2, 0)
    d22 = Z(Om, 0, 2*eps)
    return [[K11, K12], [K12.conj(), K22]], [[d11, d12], [d12.conj(), d22]], W


def det(Om, k2, w, mu, eps, nu, kE, kB, bE, bB):
    a = w*Om - mu*k2 + bE*Om*Om - bB*k2*Om
    return a*(eps*Om - nu*k2) - Om*(kE*Om - kB*k2)**2


def krein(Om, *p):
    """omega v* dK/domega v at a root, v = (K12, -K11). Requires a nonzero null vector."""
    K, dK, W = symbol(Om, *p)
    v = [K[0][1], Z(Om) - K[0][0]]
    assert not all(x.is_zero() for x in v)
    for r in range(2):
        assert (K[r][0]*v[0] + K[r][1]*v[1]).is_zero()
    q = Z(Om)
    for r in range(2):
        for s in range(2):
            q = q + v[r].conj()*dK[r][s]*v[s]
    E = W*q
    assert E.v[1:] == (0, 0, 0)
    return E.v[0]


def shifted(lam, c, gam, w, mu, eps, nu):
    """Sector coefficients for an exact electric shift by constant lam plus magnetic remainder (c, gam)."""
    kB = lam*nu + c
    bB = gam - (c*c - kB*kB)/nu
    return dict(w=w, mu=mu, eps=eps, nu=nu, kE=lam*eps, kB=kB, bE=lam*lam*eps, bB=bB)


def P(Om, k2, w, mu, eps, nu, c2, gam):
    """Shifted determinant: (w Om - mu k2 - gam k2 Om)(eps Om - nu k2) - c^2 k2^2 Om."""
    return (w*Om - mu*k2 - gam*k2*Om)*(eps*Om - nu*k2) - c2*k2*k2*Om


class Loaded(unittest.TestCase):
    # ---------------------------------------------------------------- T1
    def test_k0_schur(self):
        for w, eps, kE in ((F(3, 2), F(2), F(1)), (F(2), F(1, 3), F(1, 5))):
            for S in (F(-1, 4), F(1, 3)):
                bE = S + kE*kE/eps
                p = (F(0), w, F(1, 2), eps, eps, kE, kE, bE, F(0))
                Om = -w/S
                self.assertEqual(det(Om, *p), 0)
                # leading Om^3 coefficient is eps*S: kinetic Schur complement
                self.assertEqual(det(F(1), *p) - det(F(0), *p) - (w*eps*1), eps*S)
                if S < 0:
                    self.assertGreater(Om, 0)
                    self.assertLess(krein(Om, *p), 0)          # ghost
                else:
                    self.assertLess(Om, 0)                     # growing mode, rate^2 = w/S
            # S = 0: no third root; det = w eps Om^2 at k = 0
            p = (F(0), w, F(1, 2), eps, eps, kE, kE, kE*kE/eps, F(0))
            for Om in (F(1), F(5, 3)):
                self.assertEqual(det(Om, *p), w*eps*Om*Om)

    def test_constant_coefficients_fail_under_strain(self):
        kap, w = F(1, 3), F(3, 2)
        beta = kap*kap/G                                       # degenerate at rest
        rates = []
        for D in (F(1, 100), F(1, 10**4), F(1, 10**6)):
            eps = G + 2*D/ALPHA
            S = beta - kap*kap/eps
            self.assertGreater(S, 0)
            self.assertEqual(S, kap*kap*(eps - G)/(G*eps))
            rate2 = w/S
            self.assertEqual(rate2, w*G*eps*ALPHA/(2*D*kap*kap))
            rates.append(rate2)
        self.assertTrue(rates[0] < rates[1] < rates[2])        # diverges as D -> 0+
        self.assertEqual(G*beta - kap*kap, 0)                  # rest is the degenerate point

    # ---------------------------------------------------------------- T2
    def test_variable_lambda_is_not_a_redefinition(self):
        t, x, y, z = X
        lam = 1 + x*y + t*z                                     # state-dependent lambda as a field
        v = [y*z + t, x*x - t*z, x*y*t]                          # first-order velocity
        w = [Poly.const(-1)] + v                                 # w_mu = u_mu + perturbation
        A = [x*z, t*y, z*z + x, t*x*y]
        Fl, Wl = exterior(A), exterior(w)
        lw = [lam*c for c in w]
        Fp = [[Fl[m][n] - exterior(lw)[m][n] for n in range(4)] for m in range(4)]
        wedge = [[lam.d(m)*w[n] - lam.d(n)*w[m] for n in range(4)] for m in range(4)]
        for m in range(4):
            for n in range(4):
                lhs = Fl[m][n] - lam*Wl[m][n]
                self.assertTrue((lhs - Fp[m][n] - wedge[m][n]).is_zero())
        # d(lam dw) = dlam ^ dw != 0, so F - lam dw is not closed
        cyc = lambda T, a, b, c: T[a][b].d(c) + T[b][c].d(a) + T[c][a].d(b)
        lamW = [[lam*Wl[m][n] for n in range(4)] for m in range(4)]
        self.assertFalse(all(cyc(lamW, *ix).is_zero() for ix in ((0, 1, 2), (1, 2, 3), (0, 1, 3), (0, 2, 3))))
        # constant lambda: exact
        cW = [[Wl[m][n]*3 for n in range(4)] for m in range(4)]
        self.assertTrue(all(cyc(cW, *ix).is_zero() for ix in ((0, 1, 2), (1, 2, 3))))
        # linear order: dlam ^ u, u_mu = (-1,0,0,0): electric part grad(lam), magnetic part zero
        u = [Poly.const(-1), Poly(), Poly(), Poly()]
        X1 = [[lam.d(m)*u[n] - lam.d(n)*u[m] for n in range(4)] for m in range(4)]
        for i in range(1, 4):
            self.assertTrue((X1[0][i] - lam.d(i)).is_zero())
            for j in range(1, 4):
                self.assertTrue(X1[i][j].is_zero())
        for i, j in ((1, 2), (2, 3), (1, 3)):
            self.assertTrue((X1[0][i].d(j) - X1[0][j].d(i)).is_zero())     # curl-free
        # second order: dlam ^ v has a rotational electric part and a magnetic part
        vv = [Poly()] + v
        X2 = [[lam.d(m)*vv[n] - lam.d(n)*vv[m] for n in range(4)] for m in range(4)]
        self.assertFalse(all((X2[0][i].d(j) - X2[0][j].d(i)).is_zero() for i, j in ((1, 2), (2, 3), (1, 3))))
        self.assertFalse(all(X2[i][j].is_zero() for i in range(1, 4) for j in range(1, 4)))

    # ---------------------------------------------------------------- T3
    def test_completed_squares(self):
        for lam, nu, kB, bB, eps in ((F(1), F(1), F(3, 2), F(1), F(2)), (F(-2, 3), F(5, 7), F(1, 9), F(-3), F(4))):
            c = kB - lam*nu
            gam = bB + (c*c - kB*kB)/nu
            mag = lambda B, W: -nu*B*B/2 + kB*B*W - bB*W*W/2
            rem = lambda Bp, W: -nu*Bp*Bp/2 + c*Bp*W - gam*W*W/2
            for Bp, W in ((F(1), F(0)), (F(0), F(1)), (F(1), F(1)), (F(-2), F(3))):
                self.assertEqual(mag(Bp + lam*W, W), rem(Bp, W))
            el = lambda E, W: eps*E*E/2 - lam*eps*E*W + lam*lam*eps*W*W/2
            for Ep, W in ((F(1), F(0)), (F(0), F(1)), (F(2), F(-1))):
                self.assertEqual(el(Ep + lam*W, W), eps*Ep*Ep/2)
            # shift-value magnetic coefficient: gam = -2 lam c
            self.assertEqual(lam*lam*nu + (c*c - kB*kB)/nu, -2*lam*c)

    def test_window_and_its_edges(self):
        w, mu, eps, nu, gam, lam = F(2), F(3, 2), F(2), F(1), F(-1), F(1)
        # inside: c^2 = 1/4 <= |gam|(eps - nu) = 1, k^2 = 1: roots 3/8, 2/3
        p = shifted(lam, F(1, 2), gam, w, mu, eps, nu)
        args = (F(1), p['w'], p['mu'], p['eps'], p['nu'], p['kE'], p['kB'], p['bE'], p['bB'])
        for Om in (F(3, 8), F(2, 3)):
            self.assertEqual(det(Om, *args), 0)
            self.assertEqual(P(Om, F(1), w, mu, eps, nu, F(1, 4), gam), 0)
            self.assertGreater(krein(Om, *args), 0)
            self.assertLess(Om, 1)
        for Om in (F(1, 7), F(1, 2), F(5)):                      # det invariant under the shift
            self.assertEqual(det(Om, *args), P(Om, F(1), w, mu, eps, nu, F(1, 4), gam))
        # identities used by the proof, at several k
        for k2 in (F(1, 5), F(1), F(40)):
            for c2 in (F(1, 4), F(9, 4)):
                self.assertEqual(P(k2, k2, w, mu, eps, nu, c2, gam),
                                 k2*k2*((w - mu)*(eps - nu) + k2*(-gam*(eps - nu) - c2)))
                Om_m = mu*k2/(w - gam*k2)
                self.assertEqual(P(Om_m, k2, w, mu, eps, nu, c2, gam), -c2*k2*k2*Om_m)
                self.assertEqual(P(F(0), k2, w, mu, eps, nu, c2, gam), mu*nu*k2*k2)
        # outside: c^2 = 9/4 > 1: superluminal root at large k
        k2 = F(100)
        self.assertLess(P(k2, k2, w, mu, eps, nu, F(9, 4), gam), 0)
        # gam = 0, c != 0: det(M k^2) < 0 for large k at every M -> unbounded speeds
        for M in (F(2), F(10), F(1000)):
            k2 = F(10)**12
            self.assertLess(P(M*k2, k2, w, mu, eps, nu, F(1, 4), F(0)), 0)
        # gam > 0: kinetic coefficient of xi negative beyond k^2 = w/gam
        g2 = F(1, 3)
        self.assertLess(w - g2*(w/g2 + 1), 0)
        # unloaded (eps = nu): any c != 0 is superluminal at every k
        for k2 in (F(1, 10), F(1), F(10)):
            self.assertLess(P(k2, k2, w, mu, eps, eps, F(1, 4), gam), 0)
        # r = 1 at D > 0 also gives eps = nu: same; G1 eps - nu = 2(1-r)D/alpha
        D, r = F(1, 1000), F(1, 2)
        self.assertEqual((G + 2*D/ALPHA) - (G + 2*r*D/ALPHA), 2*(1 - r)*D/ALPHA)


if __name__ == "__main__":
    unittest.main(verbosity=2)
