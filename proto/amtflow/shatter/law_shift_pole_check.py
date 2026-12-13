"""Exact checks for LAW-SHIFT-POLE.md (freeze 5f37b86). Rationals and Gaussian rationals only.

Convention: real fields on plane waves e^{i(k.x - omega t)}; the phase average of a real quadratic
density is 1/4 x^dagger K x. Then 1/2 w0 |xi_t|^2 gives K = w0 omega^2 I, and L3 gives
K3 = i (Lambda ^ b), with no relative factor 1/2.
"""
from fractions import Fraction as F
import unittest

from law_shift_constraints_check import tilted_state, Bmat, ISO

ALPHA = F(1, 137)


class C:
    def __init__(self, re, im=0):
        self.re, self.im = F(re), F(im)

    def __add__(self, o):
        o = o if isinstance(o, C) else C(o)
        return C(self.re + o.re, self.im + o.im)
    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, C) else C(o)
        return C(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        o = o if isinstance(o, C) else C(o)
        return C(self.re*o.re - self.im*o.im, self.re*o.im + self.im*o.re)
    __rmul__ = __mul__

    def conj(self):
        return C(self.re, -self.im)


PHASES = [C(1), C(0, 1), C(-1), C(0, -1)]
I = C(0, 1)


def real(z):
    return z.re


def L3_average(xi, k, om, ell, sig_m, E, B, eps, nu, sig0):
    """Phase average of L3 = dlam [ -eps sig0 E.xi_tt - eps E.grad(dsig) + nu sig0 B.curl(xi_t) ]."""
    tot = F(0)
    for e in PHASES:
        d = lambda i, j: real(I*k[j]*xi[i]*e)                      # d_j xi_i
        dd = lambda i, j, l: real(C(-k[l]*k[j])*xi[i]*e)           # d_l d_j xi_i
        dt2 = lambda i: real(C(-om*om)*xi[i]*e)
        dtd = lambda i, j: real(C(om*k[j])*xi[i]*e)                # d_j xi_t,i
        dlam = -sum(ell[i][j]*d(i, j) for i in range(3) for j in range(3))
        gsig = [-sum(sig_m[i][j]*dd(i, j, l) for i in range(3) for j in range(3)) for l in range(3)]
        curl = [dtd(2, 1) - dtd(1, 2), dtd(0, 2) - dtd(2, 0), dtd(1, 0) - dtd(0, 1)]
        Bfac = (-eps*sig0*sum(E[i]*dt2(i) for i in range(3)) - eps*sum(E[l]*gsig[l] for l in range(3))
                + nu*sig0*sum(B[i]*curl[i] for i in range(3)))
        tot += dlam*Bfac
    return tot/4


def K3_form(xi, k, om, ell, sig_m, E, B, eps, nu, sig0):
    Lam = [sum(ell[i][j]*k[j] for j in range(3)) for i in range(3)]
    Sig = [sum(sig_m[i][j]*k[j] for j in range(3)) for i in range(3)]
    Ek = sum(E[i]*k[i] for i in range(3))
    Bxk = [B[1]*k[2] - B[2]*k[1], B[2]*k[0] - B[0]*k[2], B[0]*k[1] - B[1]*k[0]]
    b = [eps*sig0*om*om*E[i] - eps*Ek*Sig[i] + nu*sig0*om*Bxk[i] for i in range(3)]
    q = C(0)
    for i in range(3):
        for j in range(3):
            Kij = I*C(Lam[i]*b[j] - b[i]*Lam[j])
            q = q + xi[i].conj()*Kij*xi[j]
    assert q.im == 0
    return q.re/4


def kinetic_average(xi, om, w0):
    tot = F(0)
    for e in PHASES:
        v = [real(C(0, -om)*xi[i]*e) for i in range(3)]
        tot += w0*sum(x*x for x in v)/2
    return tot/4


class Pole(unittest.TestCase):
    def test_symbol_matches_phase_average(self):
        xi = [C(1, 2), C(F(-1, 3), 1), C(F(1, 2), F(-2, 5))]
        k = [F(2), F(-1), F(1, 3)]
        ell = [[F(3, 2), F(1, 5), 0], [0, F(-1), F(2, 7)], [F(1, 3), 0, F(1, 2)]]
        sig_m = [[F(1, 4), 0, F(1, 9)], [F(-2, 3), F(1, 2), 0], [0, F(1, 6), F(-1, 8)]]
        E, B = [F(1, 3), F(-2, 5), F(1)], [F(1, 7), F(1, 2), F(-3, 4)]
        for om in (F(1, 2), F(-3), F(5, 4)):
            self.assertEqual(L3_average(xi, k, om, ell, sig_m, E, B, F(2), F(1, 3), F(3, 2)),
                             K3_form(xi, k, om, ell, sig_m, E, B, F(2), F(1, 3), F(3, 2)))
            w0 = F(3, 2)
            self.assertEqual(kinetic_average(xi, om, w0), w0*om*om*sum((x.conj()*x).re for x in xi)/4)

    def test_time_matrix_singular_at_finite_k(self):
        """T(k) = m I + i eps sig0 (Lambda ^ E); in the (k, E) plane, k perp E, Lambda = c k:
        eigenvalues m +- a k with a = eps sig0 c |E|; singular at k* = m/a."""
        m, a = F(3, 2), F(1, 4)
        kstar = m/a
        for kk in (F(1), kstar, F(9)):
            # 2x2 Hermitian [[m, i a k], [-i a k, m]]: det = m^2 - a^2 k^2
            det = m*m - (a*kk)**2
            self.assertEqual(det == 0, kk == kstar)
            self.assertEqual(det > 0, kk < kstar)

    def test_pencil_below_at_above(self):
        """Plane block [[Om m - m cL2 k^2, i Om a k], [-i Om a k, Om m - m cT2 k^2]] (m = 1, k = 1):
        A Om^2 - B Om + C with A = 1 - (a k)^2, B = cL2 + cT2, C = cL2 cT2."""
        cL2, cT2 = F(1, 2), F(1, 8)
        B, C_ = cL2 + cT2, cL2*cT2
        # below k*: A = 9/16 gives rational roots 1 and 1/9, both with positive Krein energy
        A = F(9, 16)
        for Om in (F(1), F(1, 9)):
            self.assertEqual(A*Om*Om - B*Om + C_, 0)
            dprime = 2*A*Om - B
            trK = 2*Om - B                                         # K11 + K22 at m = k = 1
            self.assertGreater(Om*dprime*trK, 0)
        # approaching k*: high root B/A grows without bound
        for A in (F(1, 10), F(1, 1000), F(1, 10**6)):
            self.assertGreater(B/A - C_/B, 0)                       # high root ~ B/A
        # at k*: A = 0, degree drops, single root C/B
        self.assertEqual(C_/B, F(1, 10))
        # above k*: A < 0 -> product of roots C/A < 0 -> a negative Om (exponential growth)
        for A in (F(-1, 10**6), F(-1, 3)):
            self.assertLess(C_/A, 0)

    def test_magnetic_branch(self):
        """E = 0, B != 0: det(Om) = (Om m - m cL2 k^2)(Om m - m cT2 k^2) - Om g^2 k^4.
        det(k^2) = k^4 [m^2 (1-cL2)(1-cT2) - g^2 k^2]; det(M k^2) < 0 for every M at large k."""
        m, cL2, cT2, g = F(3, 2), F(2, 3), F(1, 100), F(1, 5)
        det = lambda Om, k2: (Om*m - m*cL2*k2)*(Om*m - m*cT2*k2) - Om*g*g*k2*k2
        for k2 in (F(1), F(50), F(10**4)):
            self.assertEqual(det(k2, k2), k2*k2*(m*m*(1 - cL2)*(1 - cT2) - g*g*k2))
        thresh = m*m*(1 - cL2)*(1 - cT2)/(g*g)
        self.assertLess(det(2*thresh, 2*thresh), 0)
        for M in (F(2), F(100), F(10**4)):
            k2 = F(10)**14
            self.assertLess(det(M*k2, k2), 0)

    def test_boost_match(self):
        """lambda = s, w = u: lab bracket in physical velocity B_V = root^2 gam B_v -> |B_V|/V -> s0 |D|,
        so k' = V omega_lab = w0 / (s0 |D|), equal to the material-frame k* = w0/(eps sig0 |Lambda/k x E|)
        with Lambda = s0 k (ell = s0 I) and eps E = D."""
        root = F(11, 10)
        s0 = root**3
        Dv = [F(0), F(1), F(0)]
        vals = []
        for t in (F(1, 100), F(1, 1000), F(1, 10**4)):
            Vx, gam = 2*t/(1 + t*t), (1 + t*t)/(1 - t*t)
            s, Phi, D, w = tilted_state(Vx, gam, root, ISO)
            Bv = Bmat(s, w, Dv)
            vals.append(abs(root*root*gam*Bv[0][1])/Vx)
        self.assertLess(abs(vals[2] - s0), s0/1000)
        self.assertLess(abs(vals[1] - s0), s0/100)

    def test_coefficients(self):
        """ell for lambda(D) at isotropic states; first variation of Phi under a uniaxial strain."""
        for s0 in (F(11, 10), F(9, 10)):
            dD_ds = (s0 - 1)                                        # Phi = 0, delta Phi = 0
            self.assertNotEqual(dD_ds*s0, 0)
        # d/dt Phi for P = diag(1-t,1,1): d(s^{2/3} h^{-1}) = diag(4/3, -2/3, -2/3) at t = 0
        dC = [F(4, 3), F(-2, 3), F(-2, 3)]
        iso = sum(dC)/2
        aniso = (F(2, 3)*dC[0] + 2*dC[1] + F(3, 4)*dC[2])/2      # gamma^-1 = diag(2/3, 2, 3/4)
        self.assertEqual(iso, 0)
        self.assertEqual(aniso, F(-17, 36))


if __name__ == "__main__":
    unittest.main(verbosity=2)
