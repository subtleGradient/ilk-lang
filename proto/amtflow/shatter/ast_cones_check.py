"""Exact checks for AST-CONES.md (freeze 3e87bc2). Rationals only; lower-index 4x4 matrices."""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
import unittest

from amt_channels_check import PINS

ETA = [[F(-1), 0, 0, 0], [0, F(1), 0, 0], [0, 0, F(1), 0], [0, 0, 0, F(1)]]
ALPHA = F(1, 137)


def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def tr(A):
    return [[A[j][i] for j in range(4)] for i in range(4)]


def add(A, B, c=1):
    return [[A[i][j] + c*B[i][j] for j in range(4)] for i in range(4)]


def inv(M):
    n = 4
    A = [[F(M[i][j]) for j in range(n)] + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [x/piv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f*y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]


def S_of(u, q):
    """S_{mu nu} = -q u_mu u_nu + (1/q)(eta + u u), u upper."""
    ul = [sum(ETA[i][j]*u[j] for j in range(4)) for i in range(4)]
    return [[-q*ul[i]*ul[j] + (ETA[i][j] + ul[i]*ul[j])/q for j in range(4)] for i in range(4)]


def A_of(e, b):
    A = [[F(0)]*4 for _ in range(4)]
    eps = {(1, 2, 3): 1, (2, 3, 1): 1, (3, 1, 2): 1, (1, 3, 2): -1, (3, 2, 1): -1, (2, 1, 3): -1}
    for i in range(3):
        A[0][i+1], A[i+1][0] = -e[i], e[i]
    for (i, j, k), s in eps.items():
        A[i][j] -= s*b[k-1]
    return A


def speed2(g, axis):
    """Null speed^2 along spatial axis for a rest-frame metric with g_0axis = 0."""
    assert g[0][axis] == 0
    return -g[0][0]/g[axis][axis]


def xboost(v, gam):
    """Lambda (rest -> lab coordinates) along x."""
    return [[gam, gam*v, 0, 0], [gam*v, gam, 0, 0], [0, 0, F(1), 0], [0, 0, 0, F(1)]]


class Cones(unittest.TestCase):
    def test_pins(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in PINS.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)

    def test_X1_skew_and_inverse(self):
        rest = [F(1), 0, 0, 0]
        for q in (F(9, 10), F(1, 3)):
            S = S_of(rest, q)
            for e, b in (((F(1, 5), F(-1, 7), F(1, 3)), (F(2, 9), F(1, 2), F(-1, 4))),):
                A = A_of(e, b)
                U = add(S, A)
                X = [F(1), F(1, 2), F(-2, 3), F(1, 5)]
                quad = lambda M: sum(X[i]*M[i][j]*X[j] for i in range(4) for j in range(4))
                self.assertEqual(quad(U), quad(S))
                Ui = inv(U)
                symUi = [[(Ui[i][j] + Ui[j][i])/2 for j in range(4)] for i in range(4)]
                G = add(S, mm(mm(A, inv(S)), A), -1)
                self.assertEqual(inv(symUi), G)
            # pure e along x, pure b along x
            for ee in (F(1, 3), F(1, 2)):
                G = add(S, mm(mm(A_of((ee, 0, 0), (0, 0, 0)), inv(S)), A_of((ee, 0, 0), (0, 0, 0))), -1)
                self.assertEqual(speed2(G, 1), q*q)
                self.assertEqual(speed2(G, 2), q*q*(1 - ee*ee))
            for bb in (F(1, 3), F(2)):
                Ab = A_of((0, 0, 0), (bb, 0, 0))
                G = add(S, mm(mm(Ab, inv(S)), Ab), -1)
                self.assertEqual(speed2(G, 1), q*q)
                self.assertEqual(speed2(G, 2), q*q/(1 + q*q*bb*bb))
            self.assertEqual(speed2(S, 1), q*q)
            self.assertEqual(speed2(inv(S), 1), 1/(q*q))

    def test_X2_rest(self):
        rest = [F(1), 0, 0, 0]
        S = S_of(rest, F(1))
        self.assertEqual(S, ETA)
        self.assertEqual(inv(S), ETA)
        Gord = add(S, [[(1 - F(1))*(i == 0 and j == 0) for j in range(4)] for i in range(4)])
        self.assertEqual(Gord, ETA)

    def test_X3_boost_covariance(self):
        v, gam = F(3, 5), F(5, 4)
        L = xboost(v, gam)
        Li = inv(L)
        for q in (F(1), F(9, 10)):
            Srest = S_of([F(1), 0, 0, 0], q)
            Slab = mm(mm(tr(Li), Srest), Li)
            ulab = [gam, gam*v, 0, 0]
            self.assertEqual(Slab, S_of(ulab, q))           # comoving scalar q: covariant
        # PP 10.2: q = 1 - v^2 relative to the baseline for a uniformly moving rest medium
        S_bg = S_of([gam, gam*v, 0, 0], 1 - v*v)
        self.assertNotEqual(S_bg, ETA)                       # boosted rest would be eta

    def test_X4_clocks(self):
        """Arithmetic only: under convention (c) of the corrected scope (eta-covariant kinematics PLUS
        an extra S-clock factor sqrt(q), q = 1 - v^2 relative to the baseline), the clock factor is 1/gam^2."""
        v, gam = F(3, 5), F(5, 4)
        q = 1 - v*v
        self.assertEqual(q, 1/gam**2)
        self.assertEqual(F(4, 5)*F(4, 5), q)                 # sqrt(q) = 4/5 = 1/gam
        self.assertEqual(F(4, 5)/gam, 1/gam**2)              # eta-covariant + S-clock: double dilation
        vi = F(338, 1000)
        dev = 1 - (1 - vi*vi)                                 # 1 - 1/gam^2 = v^2
        self.assertTrue(F(5, 100) < 1 - F(9412, 10000) < F(6, 100))   # 1 - 1/gam ~ 0.0588
        self.assertTrue((F(9411, 10000))**2 < 1 - vi*vi < (F(9412, 10000))**2)

    def test_X5_michelson_morley(self):
        """Arithmetic only: round trips with light at c in the baseline frame and arm factors (fpar, fperp).
        The isotropic case is convention (iii) of the corrected scope (strained rods, unstrained light)."""
        def ratio(v, gam, fpar, fperp):
            tpar = 2*fpar*gam*gam
            tperp = 2*fperp*gam
            return tpar/tperp
        v, gam = F(3, 5), F(5, 4)
        self.assertEqual(ratio(v, gam, 1/gam, 1/gam), gam)    # isotropic S rods: anisotropic result
        self.assertEqual(ratio(v, gam, 1/gam, F(1)), 1)       # longitudinal-only contraction: null
        q = 1 - v*v
        self.assertNotEqual(F(4, 5), q)                        # Lean c*alpha_s vs PP 2151 c*q
        # Earth orbit: gam - 1 > 4.9e-9 at v = 1e-4
        ve = F(1, 10**4)
        self.assertTrue(1/(1 - ve*ve) > (1 + F(49, 10**10))**2)

    def test_X6_gordon(self):
        rest = [F(1), 0, 0, 0]
        for q, real in ((F(9, 10), True), (F(3, 5), False), (F(1, 2), False)):
            S = S_of(rest, q)
            Uopt = [[S[i][j] + (1 - q*q)*(i == 0 and j == 0) for j in range(4)] for i in range(4)]
            self.assertEqual(Uopt[0][0], -q + 1 - q*q)
            self.assertEqual(Uopt[0][0] < 0, real)            # u timelike only above golden ratio
            if real:
                s2 = speed2(Uopt, 1)
                self.assertEqual(s2, q*(q + q*q - 1))
                self.assertNotEqual(s2, q*q)
            Geta = [[ETA[i][j] + (1 - q*q)*(i == 0 and j == 0) for j in range(4)] for i in range(4)]
            self.assertEqual(speed2(Geta, 1), q*q)            # Gordon on eta = PP 2151

    def test_X7_stricter(self):
        cL2 = (1 + 4*ALPHA/3)/F(3, 2)
        for v, violates in ((F(2, 5), False), (F(1, 2), True), (F(9, 10), True)):
            q = 1 - v*v
            self.assertEqual(cL2 > q*q, violates)

    def test_X8_loops(self):
        # q -> 0: instantaneous legs in two frames return vL early
        v, L = F(3, 5), F(1)
        self.assertEqual(-v*L, F(-3, 5))
        # finite q: out-leg at s = 1/q in frame 1, back-leg at -s in frame 2 moving at v
        def total(q, v):
            s = 1/q
            w = (v - s)/(1 - v*s)
            return q*L - L/w if w != 0 else None
        for q, v in ((F(1, 10), F(3, 5)), (F(1, 2), F(9, 10)), (F(1, 2), F(3, 5))):
            loops = total(q, v) < 0
            self.assertEqual(loops, v > 2*q/(1 + q*q))
        self.assertTrue(all(2*q/(1 + q*q) < 1 for q in (F(1, 10), F(1, 2), F(99, 100))))

    def test_X9_degeneracy(self):
        for q in (F(1, 10**6), F(1, 100)):
            S = S_of([F(1), 0, 0, 0], q)
            self.assertEqual(speed2(S, 1), q*q)
            self.assertEqual(speed2(inv(S), 1), 1/(q*q))
        self.assertEqual(F(1, 1000)**2, F(1, 10**6))          # proper rate sqrt(q)

    # ---------------------------------------------------------------- corrected scope
    def test_C3_joint_boost_vs_drift(self):
        """q = 1/(u.b)^2 relative to a baseline 4-velocity b is invariant under a joint boost of u and b
        (passive), and changes only when the drift of u relative to b changes (active)."""
        def dot(x, y):
            return sum(x[i]*ETA[i][j]*y[j] for i in range(4) for j in range(4))
        L = xboost(F(3, 5), F(5, 4))
        app = lambda M, x: [sum(M[i][j]*x[j] for j in range(4)) for i in range(4)]
        b = [F(1), 0, 0, 0]
        u = [F(13, 12), F(5, 12), 0, 0]                       # v = 5/13
        q = 1/dot(u, b)**2
        self.assertEqual(q, 1 - F(5, 13)**2)
        self.assertEqual(1/dot(app(L, u), app(L, b))**2, q)    # passive: unchanged
        self.assertNotEqual(1/dot(app(L, u), b)**2, q)         # active drift change: different state

    def test_C4_ives_stilwell_conventions(self):
        """Observable nu_a nu_p / nu0^2 (laser frequencies resonant parallel/antiparallel), lab at rest in
        the baseline, ion at v. (a) relativistic Doppler, clocks on eta proper time: 1.
        (b) absolute frame: light at c in baseline (classical Doppler for a moving receiver nu(1 -+ v)),
            ion counts with an S-clock slowed by sqrt(q) = 1/gam: 1.
        (c) relativistic Doppler PLUS extra S-clock factor sqrt(q_ion): q_ion = 1 - v^2."""
        for v, gam in ((F(3, 5), F(5, 4)), (F(5, 13), F(13, 12))):
            q = 1 - v*v
            nu0 = F(1)
            # (a): nu_a gam (1 - v) = nu0, nu_p gam (1 + v) = nu0
            a = (nu0/(gam*(1 - v)))*(nu0/(gam*(1 + v)))
            self.assertEqual(a, 1)
            # (b): nu_a (1 - v)/sqrt(q) = nu0 with sqrt(q) = 1/gam
            b = (nu0*(1/gam)/(1 - v))*(nu0*(1/gam)/(1 + v))
            self.assertEqual(b, 1)
            # (c): ion's own frequency per eta-proper time is nu0 sqrt(q): resonance at nu0 sqrt(q)
            c = (nu0*(1/gam)/(gam*(1 - v)))*(nu0*(1/gam)/(gam*(1 + v)))
            self.assertEqual(c, q)
        vi = F(338, 1000)
        self.assertTrue(1 - (1 - vi*vi) > F(11, 100))               # deviation beta^2 = 0.114 >> 2.3e-9

    def test_C5_mm_conventions(self):
        """Ratio t_par/t_perp of round trips. (i) homogeneous all-S region: light at speed q and rods
        contracted by sqrt(q) isotropically, both in the u frame: ratio 1 by construction.
        (ii) light c in baseline, longitudinal-only contraction 1/gam: 1. (iii) light c in baseline,
        isotropic rods 1/gam: gam. Earth orbital speed 29.8 km/s: gam - 1 ~ 4.9e-9 >> 1e-17."""
        q = F(16, 25)
        Lr = F(4, 5)                                                 # sqrt(q) rod factor
        tpar = 2*Lr/q
        tperp = 2*Lr/q
        self.assertEqual(tpar/tperp, 1)
        v, gam = F(3, 5), F(5, 4)
        rt = lambda fpar, fperp: (2*fpar*gam*gam)/(2*fperp*gam)
        self.assertEqual(rt(1/gam, F(1)), 1)
        self.assertEqual(rt(1/gam, 1/gam), gam)
        vorb = F(298, 10**4)/F(299792458, 10**7)                      # 29.8 km/s / c
        g2 = 1/(1 - vorb*vorb)
        # gam - 1 > 4.9e-9  <=>  g2 > (1 + 4.9e-9)^2
        self.assertTrue(g2 > (1 + F(49, 10**10))**2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
