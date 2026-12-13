"""Independent exact checks for SC1-CONE.md (frozen in b697b48). Rationals only.

The metric energy is differentiated from scratch along two paths with truncated power series
in t over Fractions. No formula from SC1-CONE is used to produce the reference values:

    e(h) = (m+chi) s + s^2/2 + alpha s^2 (tr(gamma^-1 s^(2/3) h^-1) - 3)/2,   s = sqrt(det h),
    h = psi eta psi^T,  eta = diag(-1,1,1,1),  psi = [psi_0 | P]  (labels index rows).

Time path:  psi_0 = t P v,      P fixed.  Inertia  v^T M v = -e''(0)   (L = -e).
Space path: P -> P (I + t a n^T), psi_0 = 0.   Acoustic form Q(a; n) = e''(0).
Rest-frame dispersion: omega^2 v^T M v = k^2 Q, mixed time-space second derivatives vanish at psi_0 = 0.
Secondary cross-check: the separately written R1 jets in sc1_relax_check.State.
"""
from fractions import Fraction as F
import itertools
import unittest

import numpy as np

from sc1_relax_check import ETA, State

ALPHA = F(1, 137)
I3 = np.eye(3, dtype=object)*F(1)
MASSES = (F(1, 2), F(1))
HEATS = (F(0), F(1, 7))


# ---------------------------------------------------------------- order-2 series in t
class S:
    """c0 + c1 t + c2 t^2 with Fraction or object-array coefficients."""
    def __init__(self, c0, c1=0, c2=0):
        z = 0*c0 if isinstance(c0, np.ndarray) else F(0)
        fix = lambda x: z if (not isinstance(x, np.ndarray) and x == 0) else x
        self.c = [c0, fix(c1), fix(c2)]

    def __add__(self, o):
        o = o if isinstance(o, S) else S(o)
        return S(*(a + b for a, b in zip(self.c, o.c)))
    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, S) else S(o)
        return S(*(a - b for a, b in zip(self.c, o.c)))

    def __mul__(self, o):
        if not isinstance(o, S):
            return S(*(a*o for a in self.c))
        a, b = self.c, o.c
        return S(a[0]*b[0], a[0]*b[1] + a[1]*b[0], a[0]*b[2] + a[1]*b[1] + a[2]*b[0])
    __rmul__ = __mul__

    def mm(self, o):                    # matrix product of matrix-valued series
        a, b = self.c, o.c
        return S(a[0] @ b[0], a[0] @ b[1] + a[1] @ b[0], a[0] @ b[2] + a[1] @ b[1] + a[2] @ b[0])

    def T(self):
        return S(*(np.transpose(x) if isinstance(x, np.ndarray) else x for x in self.c))

    def tr(self):
        return S(*(np.trace(x) for x in self.c))


def det3(a):
    return (a[0, 0]*(a[1, 1]*a[2, 2] - a[1, 2]*a[2, 1]) - a[0, 1]*(a[1, 0]*a[2, 2] - a[1, 2]*a[2, 0])
            + a[0, 2]*(a[1, 0]*a[2, 1] - a[1, 1]*a[2, 0]))


def inv3(a):
    t, sq = np.trace(a), a @ a
    return (sq - t*a + F(1, 2)*(t*t - np.trace(sq))*I3)*F(1, 1)/det3(a)


def sdet(h):
    """det of a matrix series, to order 2, by multilinearity in columns."""
    cols = [S(*(x[:, j] for x in h.c)) for j in range(3)]
    out = [F(0)]*3
    for orders in itertools.product(range(3), repeat=3):
        k = sum(orders)
        if k <= 2:
            m = np.column_stack([cols[j].c[orders[j]] for j in range(3)])
            out[k] += det3(m)
    return S(*out)


def sinv(h):
    h0 = inv3(h.c[0])
    x1 = h0 @ h.c[1]
    x2 = h0 @ h.c[2]
    return S(h0, -x1 @ h0, (x1 @ x1 - x2) @ h0)


def spow(d, p, root_p):
    """d^p for scalar series with d0^p = root_p (exact rational supplied)."""
    x1, x2 = d.c[1]/d.c[0], d.c[2]/d.c[0]
    return S(root_p, root_p*p*x1, root_p*(p*x2 + p*(p-1)/2*x1*x1))


def energy(h, gamma, m, chi, root):
    """Metric energy series. root^6 = det h(0) exactly."""
    D = sdet(h)
    assert D.c[0] == root**6
    s = spow(D, F(1, 2), root**3)
    s23 = spow(D, F(1, 3), root**2)
    trY = (S(inv3(gamma)).mm(sinv(h))).tr()*s23       # tr(gamma^-1 C), C = s^(2/3) h^-1
    return (m+chi)*s + D*F(1, 2) + D*(trY - 3)*(ALPHA/2)


def second(series):
    return 2*series.c[2]


# ---------------------------------------------------------------- states
def unimodular():
    a = I3.copy(); a[0, 1] = F(2, 3)
    b = I3.copy(); b[2, 0] = F(-1, 2)
    c = np.diag([F(2), F(1, 3), F(3, 2)]).astype(object)
    return a @ c @ b                                       # det 1, non-symmetric, non-coaxial


def gammas():
    g1 = I3.copy(); g1[1, 2] = F(1, 5)
    g2 = I3.copy(); g2[0, 2] = F(-2, 7); g2[1, 0] = F(1, 3)
    d = np.diag([F(3, 2), F(1, 2), F(4, 3)]).astype(object)
    return (I3, g1.T @ g1, g2.T @ d @ g2)                  # det 1 each


DIRS = [np.array(v, dtype=object) for v in
        ((F(1), F(0), F(0)), (F(3, 5), F(4, 5), F(0)), (F(2, 3), F(1, 3), F(2, 3)), (F(-2, 7), F(3, 7), F(6, 7)))]
POLS = [np.array(v, dtype=object) for v in ((F(1), F(-2), F(3, 2)), (F(0), F(1), F(1, 4)))]


def states():
    U = unimodular()
    for m in MASSES:
        for chi in HEATS:
            for root in (F(1), F(1, 2), F(5, 4)):
                for gamma in gammas():
                    for P in (I3, U, U.T @ U):
                        yield m, chi, root, gamma, root*P


class Cone:
    def __init__(self, m, chi, root, gamma, P):
        self.m, self.chi, self.root, self.gamma, self.P = m, chi, root, gamma, P
        self.s = root**3
        Pi = inv3(P)
        self.B = root**2*Pi @ inv3(gamma) @ Pi.T
        self.Tb = np.trace(self.B)

    def inertia(self, v):
        w = self.P @ v
        h = S(self.P @ self.P.T, 0*I3, -np.outer(w, w))
        return -second(energy(h, self.gamma, self.m, self.chi, self.root))

    def Q(self, a, n):
        Pt = S(self.P, self.P @ np.outer(a, n))
        h = Pt.mm(Pt.T())
        return second(energy(h, self.gamma, self.m, self.chi, self.root))

    def matrix(self, form):
        e = [I3[:, i] for i in range(3)]
        A = np.zeros((3, 3), dtype=object)
        for i in range(3):
            for j in range(3):
                A[i, j] = (form(e[i]+e[j]) - form(e[i]) - form(e[j]))/2
        return A

    # SC1-CONE closed forms (the objects under test)
    def Q_claim(self, a, n, mixed=F(10, 3)):
        z, w, beta = a @ n, a @ self.B @ n, n @ self.B @ n
        return self.s**2*((1 - 3*ALPHA + 20*ALPHA*self.Tb/9)*z*z - mixed*ALPHA*z*w + ALPHA*(a @ a)*beta)

    def M_claim(self):
        k = (self.m+self.chi)/self.s + 1 - 3*ALPHA + 4*ALPHA*self.Tb/3
        return self.s**2*(k*I3 - ALPHA*self.B)

    def M_no_deviator(self):
        e = (self.m+self.chi)*self.s + self.s**2/2 + ALPHA*self.s**2*(self.Tb-3)/2
        b = self.s**2/2 + ALPHA*self.s**2*(self.Tb-3)/2
        return (e+b)*I3

    def path_energy(self, a, n, t):
        """Claimed exact e(t); call only where d = 1 + t a.n is a rational cube."""
        z, w, beta = a @ n, a @ self.B @ n, n @ self.B @ n
        d = 1 + t*z
        r = cube_root(d)
        d83, s = r**8, self.s
        return ((self.m+self.chi)*s*d + s*s/2*((1-3*ALPHA)*d*d
                + ALPHA*d83*(self.Tb - 2*t*w/d + t*t*(a @ a)*beta/(d*d))))

    def direct_energy(self, Pnew, rootnew):
        h = Pnew @ Pnew.T
        assert det3(h) == rootnew**6
        s = rootnew**3
        trY = np.trace(inv3(self.gamma) @ inv3(h))*rootnew**2
        return (self.m+self.chi)*s + s*s/2 + ALPHA*s*s*(trY-3)/2


def cube_root(x):
    for num in range(1, 200):
        for den in range(1, 200):
            if F(num, den)**3 == x:
                return F(num, den)
    raise ValueError(x)


def pos_def(A):
    return A[0, 0] > 0 and det3(A) > 0 and A[0, 0]*A[1, 1] - A[0, 1]*A[1, 0] > 0


class ConeCheck(unittest.TestCase):
    def test_series_engine(self):
        """Controls for the differentiator: det and inverse series against closed forms."""
        a = S(I3*F(2), np.diag([F(1), F(0), F(0)]).astype(object), np.diag([F(0), F(3), F(0)]).astype(object))
        # det(diag(2+t, 2+3t^2, 2)) = 8 + 4t + 12 t^2 + ...
        self.assertEqual(sdet(a).c, [F(8), F(4), F(12)])
        inv = sinv(a)
        prod = a.mm(inv)
        self.assertTrue(np.array_equal(prod.c[0], I3) and not np.any(prod.c[1]) and not np.any(prod.c[2]))
        # (1+x)^(1/2) with x = t: 1 + t/2 - t^2/8
        self.assertEqual(spow(S(F(1), F(1)), F(1, 2), F(1)).c, [F(1), F(1, 2), F(-1, 8)])

    def test_inertia_from_metric_energy(self):
        """-e''(0) along psi_0 = t P v equals v^T(e I + stress)v from SC1-CONE and the R1 jets."""
        n = 0
        for st in states():
            c = Cone(*st)
            Mc = c.M_claim()
            Mt = c.matrix(c.inertia)
            self.assertTrue(np.array_equal(Mt, Mc), st)
            # R1 jet cross-check: vT P^T W P v, W = 2 de/dh
            r1 = State(np.column_stack((np.zeros(3, dtype=object), c.P)), c.gamma, c.m, c.chi, c.root)
            self.assertTrue(np.array_equal(c.P.T @ r1.W @ c.P, Mc), st)
            stress = r1.T[1:, 1:]
            self.assertTrue(np.array_equal(r1.e*I3 + stress, Mc), st)
            n += 1
        self.assertEqual(n, 2*2*3*3*3)

    def test_acoustic_form_from_metric_energy(self):
        """e''(0) along P(I + t a n^T) equals the frozen Q for transverse, longitudinal, oblique a."""
        for st in states():
            c = Cone(*st)
            for n in DIRS:
                self.assertEqual(n @ n, 1)
                t1 = np.cross(n, POLS[0]) if any(np.cross(n, POLS[0])) else np.cross(n, POLS[1])
                for a in (n, t1, POLS[0], POLS[1], n + t1*F(1, 3)):
                    self.assertEqual(c.Q(a, n), c.Q_claim(a, n), (st, n, a))
                A = c.matrix(lambda a: c.Q(a, n))
                self.assertTrue(np.array_equal(A, A.T))
                # R1 jets: Q = dP : dPi on spatial columns
                r1 = State(np.column_stack((np.zeros(3, dtype=object), c.P)), c.gamma, c.m, c.chi, c.root)
                a = POLS[0]
                dp = np.column_stack((np.zeros(3, dtype=object), c.P @ np.outer(a, n)))
                _, dpi, _, _ = r1.jet(dp, 0*I3)
                self.assertEqual(np.sum(dp[:, 1:]*dpi[:, 1:]), c.Q_claim(a, n))

    def test_planted_errors_rejected(self):
        """A changed mixed coefficient and inertia without the deviatoric stress must fail."""
        bad_mixed = bad_inertia = 0
        for st in states():
            c = Cone(*st)
            if not np.array_equal(c.M_no_deviator(), c.M_claim()):
                bad_inertia += 1
            for n in DIRS:
                if c.Q(POLS[0], n) != c.Q_claim(POLS[0], n, mixed=F(3)):
                    bad_mixed += 1
        self.assertGreater(bad_inertia, 0)
        self.assertGreater(bad_mixed, 0)

    def test_path_energy_finite_t(self):
        """Claimed exact e(t) against direct metric energy at finite t where d is a rational cube."""
        hits = 0
        for st in states():
            c = Cone(*st)
            for n in DIRS[:3]:
                for a in POLS:
                    z = a @ n
                    if z == 0:
                        continue
                    for r in (F(6, 5), F(4, 5), F(1, 2)):
                        t = (r**3 - 1)/z
                        Pn = c.P @ (I3 + t*np.outer(a, n))
                        self.assertEqual(det3(Pn), c.s*r**3)
                        self.assertEqual(c.direct_energy(Pn, c.root*r), c.path_energy(a, n, t))
                        hits += 1
        self.assertGreater(hits, 100)

    def test_bound_algebra(self):
        """Every intermediate inequality of the proof, at every sample (rational comparisons)."""
        for st in states():
            c = Cone(*st)
            al, Tb, s2 = ALPHA, c.Tb, c.s**2
            self.assertGreaterEqual(Tb, 3)                        # unimodular, AM-GM
            self.assertEqual(det3(c.B), 1)
            Mlow = (c.m+c.chi)/c.s + 1 - 3*al + al*Tb/3
            for n in DIRS:
                beta = n @ c.B @ n
                self.assertLessEqual(beta, Tb)
                for a in POLS + [n]:
                    z, w, aa = a @ n, a @ c.B @ n, a @ a
                    self.assertLessEqual(w*w, aa*Tb*beta)        # Cauchy-Schwarz in B
                    self.assertLessEqual(z*z, aa)
                    Q = c.Q(a, n)
                    self.assertGreaterEqual(Q/s2, (1 - 3*al - 5*al*Tb/9)*z*z)
                    self.assertLessEqual(Q/s2, (1 - 3*al + 59*al*Tb/9)*aa)
                    self.assertGreaterEqual(a @ c.M_claim() @ a/s2, Mlow*aa)
            # completing the square, as an identity in X = |a| sqrt(beta), Y = |z| sqrt(T)
            for X, Y in ((F(1), F(2)), (F(3, 7), F(-1, 5))):
                lhs = 20*al*Y*Y/9 - F(10, 3)*al*X*Y + al*X*X
                self.assertEqual(lhs, -5*al*Y*Y/9 + al*(X - 5*Y/3)**2)

    def test_domain_samples(self):
        """Inside the sufficient domain: 0 < A(n) < M exactly (Sylvester) for sampled n."""
        inside = 0
        for st in states():
            c = Cone(*st)
            al, Tb = ALPHA, c.Tb
            ok = 5*al*Tb/9 < 1 - 3*al and (c.m+c.chi)/c.s > 56*al*Tb/9
            if not ok:
                continue
            inside += 1
            M = c.matrix(c.inertia)
            for n in DIRS:
                A = c.matrix(lambda a: c.Q(a, n))
                self.assertTrue(pos_def(A) and pos_def(M - A), st)
        self.assertGreater(inside, 50)
        # example clause: alpha = 1/137, 1/2 < s < 2, T < 5, m >= 1/2
        self.assertLess(56*ALPHA*5/9, F(1, 4))
        self.assertEqual(56*ALPHA*5/9, F(280, 1233))

    def test_outside_domain_controls(self):
        """A causal state outside the sufficient domain, and the isotropic superluminal control."""
        for m, root, causal in ((F(1, 2), F(2), True), (F(1, 2), F(4), False),
                                (F(1), F(2), True), (F(1), F(5), False)):
            c = Cone(m, F(0), root, I3, root*I3)
            self.assertEqual(c.Tb, 3)
            self.assertFalse((c.m)/c.s > 56*ALPHA*3/9)            # outside the domain
            M = c.matrix(c.inertia)
            cl2 = c.s*(1 + 4*ALPHA/3)/(m + c.s)                    # isotropic c_L^2
            for n in DIRS:
                A = c.matrix(lambda a: c.Q(a, n))
                self.assertEqual(n @ A @ n, cl2*(n @ M @ n))
                self.assertEqual(pos_def(M - A), causal, (m, root))
            self.assertEqual(cl2 < 1, causal)
            self.assertEqual(c.s > 3*m/(4*ALPHA), not causal)       # luminal 3m/(4 alpha)
        # anisotropic memory, T = tr B ~ 19.77 (outside the domain at every s here).
        # s = 27/8: causal on every sampled ray. s = 8: superluminal along x although the
        # isotropic s = 8 state above is causal (float diagnosis: c^2 ~ 1.0497).
        for root, causal in ((F(3, 2), True), (F(2), False)):
            c = Cone(F(1, 2), F(0), root, gammas()[2], root*unimodular())
            self.assertFalse((c.m)/c.s > 56*ALPHA*c.Tb/9)
            M = c.matrix(c.inertia)
            verdicts = []
            for n in DIRS:
                A = c.matrix(lambda a: c.Q(a, n))
                self.assertTrue(pos_def(A))
                verdicts.append(pos_def(M - A))
            self.assertEqual(all(verdicts), causal)
            if not causal:
                self.assertFalse(verdicts[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
