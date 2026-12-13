"""Exact checks for LAW-SOURCE.md (freeze 78618dc). Rationals only; no trajectories.

S1 relabeling invariance of algebraic R1 tensors; S2 null versus actual divergence forms;
S3 identically conserved label current; S4 transverse symbol of a derivative coupling at
unloaded rest (where G1's eps = nu = g).
"""
from fractions import Fraction as F
import itertools
import unittest

import numpy as np

I3 = np.eye(3, dtype=object)*F(1)
ETA = [F(-1), F(1), F(1), F(1)]


def det3(a):
    return (a[0, 0]*(a[1, 1]*a[2, 2] - a[1, 2]*a[2, 1]) - a[0, 1]*(a[1, 0]*a[2, 2] - a[1, 2]*a[2, 0])
            + a[0, 2]*(a[1, 0]*a[2, 1] - a[1, 1]*a[2, 0]))


def inv3(a):
    t, sq = np.trace(a), a @ a
    return (sq - t*a + F(1, 2)*(t*t - np.trace(sq))*I3)/det3(a)


def comm(a, b):
    return a @ b - b @ a


def zero(a):
    return not any(x != 0 for x in np.asarray(a).flat)


# ------------------------------------------------------------- polynomials in (t, x, y, z)
class Poly:
    def __init__(self, terms=None):
        self.t = {k: v for k, v in (terms or {}).items() if v != 0}

    @staticmethod
    def var(i, c=F(1)):
        e = [0, 0, 0, 0]; e[i] = 1
        return Poly({tuple(e): F(c)})

    @staticmethod
    def const(c):
        return Poly({(0, 0, 0, 0): F(c)})

    def __add__(self, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, 0) + v
        return Poly(r)
    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Poly) else Poly.const(o)))

    def __mul__(self, o):
        if not isinstance(o, Poly):
            return Poly({k: v*o for k, v in self.t.items()})
        r = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = tuple(a+b for a, b in zip(k1, k2))
                r[k] = r.get(k, 0) + v1*v2
        return Poly(r)
    __rmul__ = __mul__

    def d(self, i):
        r = {}
        for k, v in self.t.items():
            if k[i]:
                e = list(k); e[i] -= 1
                r[tuple(e)] = r.get(tuple(e), 0) + v*k[i]
        return Poly(r)

    def is_zero(self):
        return not self.t


X = [Poly.var(i) for i in range(4)]


def eps4(*idx):
    if len(set(idx)) < 4:
        return 0
    perm, sign = list(idx), 1
    for i in range(4):
        while perm[i] != i:
            j = perm[i]
            perm[i], perm[j] = perm[j], perm[i]
            sign = -sign
    return sign


def eps3(a, b, c):
    return eps4(0, a+1, b+1, c+1)


def exterior(theta):
    """G_{mu nu} = d_mu theta_nu - d_nu theta_mu (lower indices)."""
    return [[theta[n].d(m) - theta[m].d(n) for n in range(4)] for m in range(4)]


def raise2(G):
    return [[G[m][n]*(ETA[m]*ETA[n]) for n in range(4)] for m in range(4)]


def div_upper(Mup):
    return [sum((Mup[m][n].d(m) for m in range(4)), Poly()) for n in range(4)]


# ------------------------------------------------------------- Q(omega)[i], omega^2 = Om
class Z:
    """a + b w + i (c + d w), w^2 = Om."""
    def __init__(self, Om, a=0, b=0, c=0, d=0):
        self.O, self.v = Om, tuple(F(x) for x in (a, b, c, d))

    def __add__(self, o):
        return Z(self.O, *(x+y for x, y in zip(self.v, o.v)))

    def __sub__(self, o):
        return Z(self.O, *(x-y for x, y in zip(self.v, o.v)))

    def __mul__(self, o):
        if not isinstance(o, Z):
            return Z(self.O, *(x*o for x in self.v))
        a, b, c, d = self.v
        e, f, g, h = o.v
        O = self.O
        # (A + iB)(C + iD) with A = a + b w, ...; w^2 = O
        re = (a*e + b*f*O) - (c*g + d*h*O), (a*f + b*e) - (c*h + d*g)
        im = (a*g + b*h*O) + (c*e + d*f*O), (a*h + b*g) + (c*f + d*e)
        return Z(O, re[0], re[1], im[0], im[1])

    def conj(self):
        a, b, c, d = self.v
        return Z(self.O, a, b, -c, -d)

    def is_zero(self):
        return all(x == 0 for x in self.v)


def symbol(Om, k2, w, mu, g, kap, beta):
    """Hermitian K(omega) and dK/domega for the transverse plane pair (xi, A_y).
    L = 1/2 w xi_t^2 - 1/2 mu xi_x^2 - g F.F/4 + (kap/2) F.dw - (beta/4) dw.dw, w_y = xi_t."""
    W = Z(Om, 0, 1)
    K11 = Z(Om, w*Om - mu*k2 + beta*Om*(Om - k2))
    K12 = Z(Om, 0, 0, 0, kap*(Om - k2))          # i kap omega (Om - k2)
    K22 = Z(Om, g*(Om - k2))
    dK11 = Z(Om, 0, 2*(w + beta*(2*Om - k2)))     # 2 omega (...)
    dK12 = Z(Om, 0, 0, kap*(3*Om - k2), 0)        # i kap (3 Om - k2)
    dK22 = Z(Om, 0, 2*g)
    K = [[K11, K12], [K12.conj(), K22]]
    dK = [[dK11, dK12], [dK12.conj(), dK22]]
    return K, dK, W


def det_om(Om, k2, w, mu, g, kap, beta):
    a = w*Om - mu*k2 + beta*Om*(Om - k2)
    return a*g*(Om - k2) - kap*kap*Om*(Om - k2)**2


def krein(Om, *p):
    K, dK, W = symbol(Om, *p)
    v = [K[0][1], Z(Om) - K[0][0]]                # (K12, -K11)
    for r in range(2):
        self_row = K[r][0]*v[0] + K[r][1]*v[1]
        assert self_row.is_zero(), "not a null vector"
    q = Z(Om)
    for r in range(2):
        for s in range(2):
            q = q + v[r].conj()*dK[r][s]*v[s]
    E = W*q
    assert E.v[1] == 0 and E.v[2] == 0 and E.v[3] == 0, E.v
    return E.v[0]


class Source(unittest.TestCase):
    # ---------------------------------------------------------------- S1
    def test_relabeling(self):
        root = F(5, 4)
        U = np.array([[2, F(2, 3), 0], [0, F(1, 3), 0], [F(-3, 4), 0, F(3, 2)]], dtype=object)
        U = U*F(1)
        self.assertEqual(det3(U), 1)
        P = root*U                                    # labels index rows
        G = I3.copy(); G[1, 2] = F(1, 5); G[0, 1] = F(-1, 3)
        gam = G.T @ np.diag([F(3, 2), F(1, 2), F(4, 3)]).astype(object) @ G
        self.assertEqual(det3(gam), 1)
        R = I3.copy(); R[0, 2] = F(7, 3); R[2, 1] = F(-1, 2)   # SL(3), not orthogonal
        R = R @ np.diag([F(2), F(1, 2), F(1)]).astype(object)
        self.assertEqual(det3(R), 1)
        Ri = inv3(R)
        P2, gam2 = R @ P, Ri.T @ gam @ Ri
        s = det3(P)
        self.assertEqual(s, root**3)
        B = lambda P, g: root**2*inv3(P) @ inv3(g) @ inv3(P).T
        B1, B2 = B(P, gam), B(P2, gam2)
        self.assertTrue(zero(B1 - B2))                                   # invariant
        Ppush1, Ppush2 = P.T @ gam @ P, P2.T @ gam2 @ P2
        self.assertTrue(zero(Ppush1 - Ppush2))
        self.assertTrue(zero(Ppush1 - root**2*inv3(B1)))                 # = s^(2/3) B^-1
        self.assertTrue(zero(comm(B1, Ppush1)))
        # R1 rate pushed forward: tau P^T gamma_dot P = s^(2/3)(I - tr(Y)/3 * B^-1)
        for (PP, gg) in ((P, gam), (P2, gam2)):
            h = PP @ PP.T
            C = root**2*inv3(h)
            Y = inv3(gg) @ C
            rate = C - np.trace(Y)/3*gg
            push = PP.T @ rate @ PP
            self.assertTrue(zero(push - root**2*(I3 - np.trace(Y)/3*inv3(B1))))
            self.assertTrue(zero(comm(B1, push)))
        # label-metric data and index mixing are not invariant
        self.assertFalse(zero(P.T @ P - P2.T @ P2))
        self.assertFalse(zero(comm(B1, P.T @ P)))
        self.assertFalse(zero(comm(B1, P.T @ P) - comm(B2, P2.T @ P2)))
        self.assertFalse(zero(comm(B1, gam) - comm(B2, gam2)))           # LAW-COMMON's [B, gamma]
        # proper spatial rotations act by conjugation (objectivity of B)
        Q = np.array([[3, -4, 0], [4, 3, 0], [0, 0, 5]], dtype=object)*F(1, 5)
        self.assertTrue(zero(B(P @ Q.T, gam) - Q @ B1 @ Q.T))
        # velocity-gradient data are not algebraic: a strain rate need not commute with B
        dsym = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=object)*F(1)
        self.assertFalse(zero(comm(B1, dsym)))

    # ---------------------------------------------------------------- S2
    def test_null_and_actual_divergences(self):
        t, x, y, z = X
        theta = [x*y + t*z, t*t*y - z*z*x, x*z*t + y*y, t*x*x*y]
        A = [y*z, t*x + z, x*x*t, y*t*t + x]
        Gl = exterior(theta)
        Fl = exterior(A)
        # dual of an exact form: identically divergence-free
        dual = [[sum((Gl[r][s]*F(eps4(m, n, r, s), 2) for r in range(4) for s in range(4)), Poly())
                 for n in range(4)] for m in range(4)]
        for comp in div_upper(dual):
            self.assertTrue(comp.is_zero())
        # F wedge d theta is an exact divergence: eps F G = 2 d_mu (eps A_nu G_rs)
        lhs = sum((Fl[m][n]*Gl[r][s]*eps4(m, n, r, s)
                   for m, n, r, s in itertools.permutations(range(4))), Poly())
        cur = [sum((A[n]*Gl[r][s]*eps4(m, n, r, s) for n in range(4) for r in range(4) for s in range(4)
                    if len({m, n, r, s}) == 4), Poly()) for m in range(4)]
        rhs = sum((cur[m].d(m) for m in range(4)), Poly())*2
        self.assertTrue((lhs - rhs).is_zero())
        # actual: neutral rotational velocity (divergence-free), w = (1, v): d_mu (dw)^{mu nu} != 0
        # first run used psi = txyz + y^2 z: v harmonic and linear in t, so the source vanished
        # (a sample choice, recorded in LAW-SOURCE). Use a non-harmonic, accelerating field.
        psi = x*x*y*y*z + t*t*x*z                  # vector potential component; v = curl(0, 0, psi)
        v = [psi.d(2), -psi.d(1), Poly()]
        self.assertTrue((v[0].d(1) + v[1].d(2) + v[2].d(3)).is_zero())
        w = [Poly.const(1)] + v
        src = div_upper(raise2(exterior(w)))
        self.assertFalse(all(c.is_zero() for c in src))

    # ---------------------------------------------------------------- S3
    def test_label_current(self):
        t, x, y, z = X
        psi = [x + t*y*F(1, 3), y - z*z*F(1, 2) + t, z + x*y*t]
        grads = [[p.d(m) for m in range(4)] for p in psi]
        N = []
        for m in range(4):
            acc = Poly()
            for n, r, s in itertools.permutations(range(4), 3):
                e = eps4(m, n, r, s)
                if not e:
                    continue
                for a, b, c in itertools.permutations(range(3)):
                    acc = acc + grads[a][n]*grads[b][r]*grads[c][s]*(e*eps3(a, b, c))
            N.append(acc*F(1, 6))
        self.assertTrue(sum((N[m].d(m) for m in range(4)), Poly()).is_zero())   # identically
        # uniform motion psi^A = c (x^A - v^A t): N = c^3 (1, v); background-subtracted current q(N - n0 t)
        c, vel = F(1), (F(3, 5), 0, 0)
        psi = [(X[1+A] - X[0]*vel[A])*c for A in range(3)]
        grads = [[p.d(m) for m in range(4)] for p in psi]
        vals = []
        for m in range(4):
            acc = F(0)
            for n, r, s in itertools.permutations(range(4), 3):
                e = eps4(m, n, r, s)
                if not e:
                    continue
                for a, b, cc in itertools.permutations(range(3)):
                    term = grads[a][n]*grads[b][r]*grads[cc][s]
                    acc += term.t.get((0, 0, 0, 0), 0)*e*eps3(a, b, cc)
            vals.append(acc/6)
        sign = 1 if vals[0] > 0 else -1
        vals = [sign*x for x in vals]
        self.assertEqual(vals, [c**3, c**3*vel[0], 0, 0])
        # same labels, so lab number density c^3 = s gamma: a moving neutralized medium carries J != 0
        self.assertNotEqual(vals[1], 0)

    # ---------------------------------------------------------------- S4
    def test_derivative_coupling_trichotomy(self):
        # rational-root parameter sets (w, mu, g, k^2, kappa), roots r1 < k^2 < r2 of f at beta = 0
        sets = [((F(5, 2), F(3, 2), F(1), F(1), F(1)), (F(1, 2), F(3))),
                ((F(1, 3), F(1, 8), F(2), F(4), F(1, 3)), (F(1), F(9)))]
        for (w, mu, g, k2, kap), roots in sets:
            p0 = (k2, w, mu, g, kap, F(0))
            for r in roots:
                self.assertEqual(det_om(r, *p0), 0)
            self.assertEqual(det_om(k2, *p0), 0)           # light branch unchanged
            lo, hi = roots
            self.assertTrue(lo < k2 < hi)                  # upper extra branch: phase speed > c
            self.assertGreater(krein(lo, *p0), 0)
            self.assertLess(krein(hi, *p0), 0)             # ghost
            self.assertGreater(krein(k2, *p0), 0)
            # adjugate rule: sign E = sign(Om * det'(Om) * tr K)
            for r in roots:
                a = w*r - mu*k2
                dd = w*g*(r - k2) + a*g - kap*kap*((r - k2)**2 + 2*r*(r - k2))   # exact det'(Om)
                trK = (w*r - mu*k2) + g*(r - k2)
                self.assertEqual((krein(r, *p0) > 0), (r*dd*trK > 0))
            # g beta > kappa^2: f(0) < 0 with positive leading coefficient -> negative Om root
            beta = 2*kap*kap/g
            fb = lambda O: g*(w*O - mu*k2) + (g*beta - kap*kap)*O*(O - k2)
            self.assertLess(fb(F(0)), 0)
            self.assertGreater(g*beta - kap*kap, 0)
            self.assertGreater(fb(F(-10**6)), 0)           # root at Om < 0: growing mode
            # g beta = kappa^2: det = g (Om - k^2)(w Om - mu k^2); exact block diagonalization
            beta = kap*kap/g
            p1 = (k2, w, mu, g, kap, beta)
            for O in (F(1, 3), F(2), F(7)):
                self.assertEqual(det_om(O, *p1), g*(O - k2)*(w*O - mu*k2))
                K, _, W = symbol(O, *p1)
                tau = W*Z(O, 0, 0, kap/g, 0)               # i kappa omega / g
                for tsign in (1, -1):
                    tt = tau*F(tsign)
                    # T = [[1, 0], [tt, 1]] acting on (xi, A): off-diagonal of T^H K T
                    off = K[0][1] + tt.conj()*K[1][1]
                    if off.is_zero():
                        break
                else:
                    self.fail("no decoupling shear")
                top = K[0][0] + K[0][1]*tt + tt.conj()*K[1][0] + tt.conj()*K[1][1]*tt
                self.assertTrue((top - Z(O, w*O - mu*k2)).is_zero())

    def test_principal_part(self):
        """beta = 0: leading symbol -kappa^2 Om (Om - k^2)^2: characteristics Om = 0, k^2 (double)."""
        w, mu, g, kap = F(5, 2), F(3, 2), F(1), F(1)
        for k2 in (F(1), F(4)):
            for lam in (F(10)**6, F(10)**9):
                Om, kk = lam*F(3, 7), lam*k2
                lead = -kap*kap*Om*(Om - kk)**2
                full = det_om(Om, kk, w, mu, g, kap, F(0))
                self.assertLess(abs(full - lead), abs(lead)/lam*1000)


if __name__ == "__main__":
    unittest.main(verbosity=2)
