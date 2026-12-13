"""Exact checks for LAW-SOURCE-SHIFT.md (freeze d1be00d). Rationals only.

Frozen pencil at a background point (rest frame of u, isotropic elastic state, frozen memory),
k = k x, unknowns v = (xi_x, xi_y, xi_z, C_y, C_z), only jet G = sigma grad_perp(lambda):
    2L = w om^2 |xi|^2 - w k^2 (cL2 xi_x^2 + cT2 (xi_y^2 + xi_z^2)) + eps om^2 |C|^2 - nu |Bt|^2,
    Bt = k x C - om sigma G x xi            (R_B = sigma G x xi_t; common phase i removed).
"""
from fractions import Fraction as F
import itertools
import unittest

from law_source_check import Poly, X, exterior
from sc1_relax_check import State, I as I3R, ZERO, spatial

ALPHA = F(1, 137)
G1 = F(1, 2)*ALPHA


# ---------------------------------------------------------------- univariate polynomials in omega
class UP:
    def __init__(self, c):
        c = [F(x) for x in c]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c or [F(0)]

    def __add__(self, o):
        o = o if isinstance(o, UP) else UP([o])
        n = max(len(self.c), len(o.c))
        return UP([(self.c[i] if i < len(self.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])
    __radd__ = __add__

    def __neg__(self):
        return UP([-x for x in self.c])

    def __sub__(self, o):
        return self + (-(o if isinstance(o, UP) else UP([o])))

    def __mul__(self, o):
        if not isinstance(o, UP):
            return UP([x*o for x in self.c])
        r = [F(0)]*(len(self.c) + len(o.c) - 1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                r[i+j] += a*b
        return UP(r)
    __rmul__ = __mul__

    def deg(self):
        return len(self.c) - 1 if any(self.c) else -1

    def at(self, x):
        return sum(c*x**i for i, c in enumerate(self.c))

    def deriv(self):
        return UP([i*c for i, c in enumerate(self.c)][1:] or [0])

    def divmod(self, d):
        r, q = list(self.c), [F(0)]*max(1, len(self.c) - len(d.c) + 1)
        while len(r) >= len(d.c) and any(r):
            s = len(r) - len(d.c)
            f = r[-1]/d.c[-1]
            q[s] = f
            for i, x in enumerate(d.c):
                r[i+s] -= f*x
            r.pop()
        return UP(q), UP(r or [0])


OM = UP([0, 1])


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    tot = UP([0])
    for j in range(n):
        if M[0][j].deg() < 0:
            continue
        minor = [row[:j] + row[j+1:] for row in M[1:]]
        term = M[0][j]*det(minor)
        tot = tot + (term if j % 2 == 0 else -term)
    return tot


def sturm(p):
    seq = [p, p.deriv()]
    while seq[-1].deg() > 0:
        _, r = seq[-2].divmod(seq[-1])
        if r.deg() < 0:
            break
        seq.append(-r)
    return seq


def variations(vals):
    s = [v for v in vals if v != 0]
    return sum(1 for a, b in zip(s, s[1:]) if (a > 0) != (b > 0))


def roots_above(p, a):
    seq = sturm(p)
    va = variations([q.at(a) for q in seq])
    vinf = variations([q.c[-1] for q in seq])
    return va - vinf


def real_roots(p):
    seq = sturm(p)
    vneg = variations([q.c[-1]*(-1)**q.deg() for q in seq])
    vinf = variations([q.c[-1] for q in seq])
    return vneg - vinf


def pencil(k, w, cL2, cT2, eps, nu, sig, G, b=(0, 0, 0)):
    """G: magnetic jet, R_B = sig G x xi_t (G = grad_perp lambda, sig = sigma).
    b: electric jet, R_E = b (k.xi) from -delta(lambda) dw0; its k-parallel part is removed by Gauss."""
    Gx, Gy, Gz = G
    S = [[0, -Gz, Gy], [Gz, 0, -Gx], [-Gy, Gx, 0]]
    H = [[UP([0]) for _ in range(5)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            H[i][j] = OM*(-sig*S[i][j])
    H[2][3] = UP([k])        # C_y -> k z
    H[1][4] = UP([-k])       # C_z -> -k y
    K = [[UP([0]) for _ in range(5)] for _ in range(5)]
    stiff = [cL2, cT2, cT2]
    for i in range(3):
        K[i][i] = OM*OM*w - w*k*k*stiff[i]
    for i in (3, 4):
        K[i][i] = OM*OM*eps
    HE = [[UP([0]) for _ in range(5)] for _ in range(2)]     # transverse E_y, E_z
    HE[0][3], HE[1][4] = OM, OM
    HE[0][0], HE[1][0] = UP([-k*b[1]]), UP([-k*b[2]])
    for p_ in range(5):
        for q_ in range(5):
            K[p_][q_] = (K[p_][q_] - sum((H[i][p_]*H[i][q_] for i in range(3)), UP([0]))*nu
                         + sum((HE[i][p_]*HE[i][q_] for i in range(2)), UP([0]))*eps - (OM*OM*eps if (p_ == q_ and p_ >= 3) else UP([0])))
    return K


def sc1a(s, r=F(1, 2), m=F(1, 2)):
    D = (s - 1)**2/2
    w = s*(m + s)
    cL2 = s*(1 + 4*ALPHA/3)/(m + s)
    cT2 = ALPHA*s/(m + s)
    return w, cL2, cT2, G1 + 2*D/ALPHA, G1 + 2*r*D/ALPHA


def sc1h(s, m=F(1, 2), chi=F(0), r=F(1, 2)):
    """Isotropic SC-1 point with heat: w, cL2, cT2, cb2 (= s^2/w), eps, nu."""
    D = (s - 1)**2/2
    w = s*(m + chi + s)
    return (w, s*s*(1 + 4*ALPHA/3)/w, ALPHA*s*s/w, s*s/w, G1 + 2*D/ALPHA, G1 + 2*r*D/ALPHA)


def block_light_cone(w, cL2, eps, nu, G, b):
    return (w*(1 - cL2) + eps*b*b - nu*G*G)*(eps - nu) - (eps*b + nu*G)**2


class Shift(unittest.TestCase):
    def test_identities(self):
        t, x, y, z = X
        lam = 2 + x*y + t*z*z
        w = [Poly.const(-1) + x*t, y*z, t*x*x, z*y*t]
        A = [x*z, t*y, z*z + x, t*x*y]
        Fl, Wl = exterior(A), exterior(w)
        Ap = [A[m] - lam*w[m] for m in range(4)]
        Fp = exterior(Ap)
        Ft = [[Fl[m][n] - lam*Wl[m][n] for n in range(4)] for m in range(4)]
        for m in range(4):
            for n in range(4):
                wedge = lam.d(m)*w[n] - lam.d(n)*w[m]
                self.assertTrue((Ft[m][n] - Fp[m][n] - wedge).is_zero())
        cyc = lambda T, a, b, c: T[a][b].d(c) + T[b][c].d(a) + T[c][a].d(b)
        for a, b, c in itertools.combinations(range(4), 3):
            dl_dw = (lam.d(a)*Wl[b][c] + lam.d(b)*Wl[c][a] + lam.d(c)*Wl[a][b])
            self.assertTrue((cyc(Ft, a, b, c) + dl_dw).is_zero())
        nonzero = [cyc(Ft, a, b, c) for a, b, c in itertools.combinations(range(4), 3)]
        self.assertFalse(all(q.is_zero() for q in nonzero))
        # L0: constant background w0 = -sigma0 dt: d(dl) ^ w0 = d(dl w0), electric part a gradient
        sig0 = F(3, 2)
        dl = x*y*t + z*z
        w0 = [Poly.const(-sig0), Poly(), Poly(), Poly()]
        ex = exterior([dl*c for c in w0])
        for m in range(4):
            for n in range(4):
                self.assertTrue((dl.d(m)*w0[n] - dl.d(n)*w0[m] - ex[m][n]).is_zero())
        for i in range(1, 4):
            for j in range(1, 4):
                self.assertTrue(ex[i][j].is_zero())                       # no magnetic part
            self.assertTrue((ex[0][i] - dl.d(i)*sig0).is_zero())          # electric = sigma0 grad(dl)

    def test_invariant_block_and_light_cone(self):
        for s in (F(1), F(11, 10), F(9, 10)):
            w, cL2, cT2, eps, nu = sc1a(s)
            for Gy in (F(1, 1000), F(1, 10)):
                k, sig = F(1), F(1)
                K = pencil(k, w, cL2, cT2, eps, nu, sig, (0, Gy, 0))
                for a in (0, 3):
                    for b in (1, 2, 4):
                        self.assertEqual(K[a][b].deg(), -1)
                        self.assertEqual(K[b][a].deg(), -1)
                blk = K[0][0]*K[3][3] - K[0][3]*K[3][0]
                expect = (w*(1 - cL2) - nu*sig*sig*Gy*Gy)*(eps - nu) - nu*nu*sig*sig*Gy*Gy
                self.assertEqual(blk.at(k), expect*k**4)
                self.assertGreater(w - nu*sig*sig*Gy*Gy, 0)               # kinetic positivity

    def test_luminal_points_any_gradient(self):
        """D = 0 (s = 1, Phi = 0, any heat): eps = nu, every G with a component perp to k is superluminal.
        On shell this jet alone is the exact static heat spot (G = lambda_chi grad chi, no acceleration);
        a density gradient also forces acceleration (see test_luminal_on_shell_cases)."""
        w, cL2, cT2, eps, nu = sc1a(F(1))
        self.assertEqual(eps, nu)
        for G in ((0, F(1, 1000), 0), (F(1, 100), F(1, 50), F(-1, 70)), (0, 0, F(1, 10**4))):
            p = det(pencil(F(1), w, cL2, cT2, eps, nu, F(1), G))
            self.assertGreaterEqual(roots_above(p, F(1)), 1)
        # control: G = 0 has no root above the light cone
        p = det(pencil(F(1), w, cL2, cT2, eps, nu, F(1), (0, 0, 0)))
        self.assertEqual(roots_above(p, F(1) + F(1, 10**9)), 0)
        # r = 1 at D > 0 is also luminal
        w, cL2, cT2, eps, nu = sc1a(F(11, 10), r=F(1))
        self.assertEqual(eps, nu)
        p = det(pencil(F(1), w, cL2, cT2, eps, nu, F(1), (0, F(1, 1000), 0)))
        self.assertGreaterEqual(roots_above(p, F(1)), 1)

    def test_bound_for_r_below_one(self):
        s = F(11, 10)
        w, cL2, cT2, eps, nu = sc1a(s)
        bound = w*(1 - cL2)*(eps - nu)/(eps*nu)
        # rational G with G^2 just below and above the bound
        lo, hi = F(0), F(1)
        while hi*hi <= bound:
            hi *= 2
        for _ in range(40):
            mid = (lo + hi)/2
            if mid*mid < bound:
                lo = mid
            else:
                hi = mid
        self.assertLess(lo*lo, bound)
        self.assertGreater(hi*hi, bound)
        for Gy, causal in ((lo*F(9, 10), True), (hi*F(11, 10), False)):
            p = det(pencil(F(1), w, cL2, cT2, eps, nu, F(1), (0, Gy, 0)))
            self.assertEqual(p.deg(), 10)
            above = roots_above(p, F(1))
            if causal:
                self.assertEqual(above, 0)
                self.assertNotEqual(p.at(F(1)), 0)
                self.assertEqual(real_roots(p), 10)                     # all real and distinct
            else:
                self.assertGreaterEqual(above, 1)
        # the bound vanishes with D and with r -> 1
        for r in (F(1, 2), F(9, 10), F(1)):
            w, cL2, cT2, eps, nu = sc1a(s, r=r)
            self.assertEqual(eps - nu, 2*(1 - r)*(s - 1)**2/2/ALPHA)

    def test_electric_jet_not_absorbable(self):
        """FROZEN SIDE-CLAIM FALSIFIED. Electric jet R_E = D(lambda) xi_t (transverse part):
        eps om^2 |C + Dl P_T xi|^2 is a perfect square in the electric term, but the shift of C
        re-enters through k x C. The determinant changes, and at luminal points (D = 0) every
        sampled Dl != 0 gives a root above the light cone. Sampled D > 0, r = 1/2: none above."""
        for s, luminal in ((F(1), True), (F(11, 10), False)):
            w, cL2, cT2, eps, nu = sc1a(s)
            K0 = pencil(F(1), w, cL2, cT2, eps, nu, F(1), (0, 0, 0))
            for Dl in (F(1, 1000), F(1, 10), F(2, 7)):
                K = [row[:] for row in K0]
                for xi_i, c_i in ((1, 3), (2, 4)):
                    K[xi_i][xi_i] = K[xi_i][xi_i] + OM*OM*(eps*Dl*Dl)
                    K[xi_i][c_i] = K[xi_i][c_i] + OM*OM*(eps*Dl)
                    K[c_i][xi_i] = K[c_i][xi_i] + OM*OM*(eps*Dl)
                p = det(K)
                self.assertNotEqual(p.c, det(K0).c)
                above = roots_above(p, F(1) + F(1, 10**9))
                self.assertEqual(above >= 1, luminal)
    # ------------------------------------------------------------ correction (on-shell jets)
    def test_on_shell_accelerations(self):
        """At s = 1, Phi = 0, rest, gradient ds/dy = sp: momentum balance w a_y = -d_y T^yy.
        Uniaxial labels, gamma = I: d_y T^yy = (1 + 4 alpha/3) sp = w cL2 sp.
        Relaxed memory (B = I, gamma = C everywhere): d_y T^yy = sp = w cb2 sp.
        Heat gradient: no stress gradient, a = 0 (exact static heat spot)."""
        sp = F(3, 7)
        for m in (F(1, 2), F(1)):
            for chi in (F(0), F(1, 7)):
                st = State(spatial(I3R), I3R, m, chi, F(1))
                w = st.e + st.b
                self.assertEqual(w, m + chi + 1)
                dp = ZERO.copy()
                dp[1, 2] = sp                                   # d_y of label gradient, uniaxial along y
                dT = st.jet(dp, 0*I3R)[0]
                self.assertEqual(dT[2, 2], (1 + 4*ALPHA/3)*sp)
                self.assertEqual((dT[1, 2], dT[3, 2], dT[0, 2]), (0, 0, 0))
                dg = sp*I3R*F(2, 3)
                dg[1, 1] = -sp*F(4, 3)                          # d_y C at B = I
                dT = st.jet(dp, dg)[0]
                self.assertEqual(dT[2, 2], sp)
                self.assertEqual((dT[1, 2], dT[3, 2]), (0, 0))
                dT = st.jet(ZERO, 0*I3R, sp)[0]
                self.assertTrue(all(dT[i, j] == 0 for i in range(4) for j in range(4) if (i, j) != (0, 0)))

    def test_block_formula_with_acceleration(self):
        w, cL2, cT2, cb2, eps, nu = sc1h(F(11, 10))
        for G, b in ((F(1, 100), F(-1, 70)), (F(1, 3), F(2, 5)), (F(0), F(1, 9))):
            K = pencil(F(1), w, cL2, cT2, eps, nu, F(1), (0, G, 0), (0, b, 0))
            for a_ in (0, 3):
                for b_ in (1, 2, 4):
                    self.assertEqual(K[a_][b_].deg(), -1)
            blk = K[0][0]*K[3][3] - K[0][3]*K[3][0]
            self.assertEqual(blk.at(F(1)), block_light_cone(w, cL2, eps, nu, G, b))

    def test_luminal_on_shell_cases(self):
        """D = 0 (s = 1, Phi = 0), w = u (sigma = 1): b = -c*^2 G with c* = 0 (heat spot),
        cL (uniaxial labels) or cb (relaxed memory). Light-cone block det = -nu^2 G^2 (1 - c*^2)^2 < 0."""
        for m in (F(1, 2), F(1)):
            for chi in (F(0), F(1, 7)):
                w, cL2, cT2, cb2, eps, nu = sc1h(F(1), m, chi)
                self.assertEqual(eps, nu)
                for c2 in (F(0), cL2, cb2):
                    for G in (F(1, 1000), F(1, 10)):
                        b = -c2*G
                        self.assertEqual(block_light_cone(w, cL2, eps, nu, G, b), -(nu*G*(1 - c2))**2)
                        p = det(pencil(F(1), w, cL2, cT2, eps, nu, F(1), (0, G, 0), (0, b, 0)))
                        self.assertGreaterEqual(roots_above(p, F(1)), 1)
        # exceptional cancellation b = -G (possible only for other sigma choices): block det zero
        w, cL2, cT2, cb2, eps, nu = sc1h(F(1))
        self.assertEqual(block_light_cone(w, cL2, eps, nu, F(1, 10), F(-1, 10)), 0)

    def test_bound_relaxed_memory_r_half(self):
        """s = 1.1, r = 1/2, relaxed-memory compression (b = -cb2 G). Three necessary limits on the
        k ⊥ G ray: light-cone sign of the block (~3.99), transverse kinetic speed (~2.54), and the effective
        longitudinal stiffness w cL2 - eps b^2 (~1.88), which binds first (imaginary roots). Bracket the exact threshold by Sturm."""
        s = F(11, 10)
        w, cL2, cT2, cb2, eps, nu = sc1h(s)
        den = (nu - eps*cb2*cb2)*(eps - nu) + (nu - eps*cb2)**2
        block = w*(1 - cL2)*(eps - nu)/den
        trans = w*(1 - cT2)/nu
        self.assertLess(trans, block)

        def ok(G):
            p = det(pencil(F(1), w, cL2, cT2, eps, nu, F(1), (0, G, 0), (0, -cb2*G, 0)))
            return roots_above(p, F(1)) == 0 and real_roots(p) == 10

        def stiff(G):                      # block quadratic in Om at Om = 0: nu (w cL2 - eps b^2)
            b = -cb2*G
            return w*cL2 - eps*b*b
        lo, hi = F(0), F(2)
        self.assertTrue(ok(lo + F(1, 10**6)) and not ok(hi))
        for _ in range(30):
            mid = (lo + hi)/2
            lo, hi = (mid, hi) if ok(mid) else (lo, mid)
        self.assertTrue(ok(lo) and not ok(hi))
        self.assertLess(hi*hi, trans)                  # binds before both other limits
        self.assertGreater(stiff(lo), 0)               # it is the sign of the effective longitudinal
        self.assertLess(stiff(hi), 0)                  # stiffness: Om < 0 root, growth ~ k (Hadamard)
        self.assertTrue(F(18, 10) < lo*lo < F(19, 10))

    def test_lambda_of_D_bounded_gradient_domain(self):
        """lambda = lambda(D), lambda' = 1, relaxed-memory compression: G = (s-1) ds. The necessary
        gradient bound |ds|^2 <= bound/(s-1)^2 tends to a finite nonzero limit as s -> 1."""
        vals = []
        for s in (1 + F(1, 10**3), 1 + F(1, 10**4), 1 + F(1, 10**5)):
            w, cL2, cT2, cb2, eps, nu = sc1h(s)
            den = (nu - eps*cb2*cb2)*(eps - nu) + (nu - eps*cb2)**2
            vals.append(w*(1 - cL2)*(eps - nu)/den/(s - 1)**2)
        self.assertTrue(all(v > 0 for v in vals))
        self.assertLess(abs(vals[2] - vals[1]), vals[2]/100)
        w0, cL0, _, cb0, g, _ = sc1h(F(1))
        limit = w0*(1 - cL0)*(F(1, 2))/ALPHA/(g*g*(1 - cb0)**2)
        self.assertLess(abs(vals[2] - limit), limit/100)

    def test_lambda_of_Phi_isotropic(self):
        """At isotropic points Phi has a minimum: grad Phi = 0 and the first variation of Phi vanishes
        (tr dY = 0 at Y = I by unimodularity). So lambda(Phi) gives R = 0 there at linear order."""
        for tt in (F(1, 10), F(1, 1000)):
            Y = [1 + tt, F(1), 1/(1 + tt)]
            self.assertEqual(Y[0]*Y[1]*Y[2], 1)
            self.assertEqual(sum(Y) - 3, tt*tt/(1 + tt))              # second order


if __name__ == "__main__":
    unittest.main(verbosity=2)
