"""Exact checks for AST-SPLIT.md (freeze 2065052). No tolerance."""
from fractions import Fraction as Q
import unittest

import ast_split as asp
import law_coincident as lc
import law_edge as le
import law_finite as lf
import law_nonlinear as ln

A_ = asp.ALPHA
ROWS = ("I-A", "I-B")
KAFF = (A_, A_, 0)                                     # κ = αt (LAW-COINCIDENT)
D0 = Q(-9, 16)                                         # widened common cone: speed 5/4
VG = Q(5, 4)


def mag(e):
    return le.iso(1, (0, 0, 0), (0, 0, e))


def ele(e):
    return le.iso(1, (0, e, 0), (0, 0, 0))


def cp(bg, row, **kw):
    xs = [Q(i) for i in range(13)]
    return lf.interpolate(xs, [ln.det(le.temporal(asp.lagrangian(x, (1, 0, 0), bg, row, **kw).H)) for x in xs])


def nblock_at(c, k, bg, row, **kw):
    M = lc.P(c, k, bg, row, **kw)
    zl = [Q(x) for x in k] + [Q(0)]*4
    ap = [Q(0)]*3 + [Q(0), Q(1), Q(0)] + [Q(0)]
    return lc.congruent(M, zl, zl), lc.congruent(M, zl, ap), lc.congruent(M, ap, ap)


class Split(unittest.TestCase):
    def test_s1_comparison_cone_only(self):
        for row in ROWS:
            for e in (Q(1, 100), Q(-1, 100)):
                for bg in (mag(e), ele(e)):
                    p = asp.char_poly_coincident((1, 0, 0), bg, row, kappa=KAFF)
                    up = asp.count_in(p, Q(1), Q(11, 10))
                    dn = asp.count_in(p, Q(9, 10), Q(1))
                    self.assertEqual((up, dn), (1, 1), (row, e))
            # Even smooth cone 1 + c₂ε²: the N-block stays indefinite for small enough ε, any c₂.
            for bgf in (mag, ele):
                for c2 in (Q(-1), Q(0), Q(1), Q(10**6)):
                    for sign in (-1, 1):
                        e = Q(sign, 100)/(1 + abs(c2))
                        Dm, X, Df = nblock_at(1 + c2*e*e, (1, 0, 0), bgf(e), row, kappa=KAFF)
                        self.assertLess(Dm*Df - X*X, 0, (row, c2))
                # Frozen determinant prediction fails for β=1: both directions are negative.
                e = Q(-1, 100)
                for beta in (Q(1), Q(1, 100)):
                    Dm, X, Df = nblock_at(1 + beta*e, (1, 0, 0), bgf(e), row, kappa=KAFF)
                    self.assertLess(Dm, 0)
                    self.assertEqual(Dm*Df - X*X > 0, beta == 1)
                    self.assertNotEqual(Dm*Df - X*X, 0)

    def test_s2_fixed_frame_common_cone(self):
        """Disformal widening with an external frame u0 (metric_u='fixed'): a true common cone."""
        for row in ROWS:
            Dm, X, Df = asp.block(VG, (1, 0, 0), le.iso(1), row, (0, 1, 0), kappa=(A_, 0, 0),
                                  D=(D0, 0, 0), sqrt_mg=VG, metric_u="fixed")
            self.assertEqual((Dm, X, Df), (0, 0, 0))
            p = cp(le.iso(1), row, kappa=(A_, 0, 0), D=(D0, 0, 0), sqrt_mg=VG, metric_u="fixed")
            self.assertEqual(lf.multiplicity(p, VG)[0], 3)        # material front + two light modes at 5/4
            res = {}
            for name, bgf in (("mag", mag), ("ele", ele)):
                for e in (Q(1, 100), Q(-1, 100)):
                    vals = {}
                    for k1, d1 in ((0, 0), (1, 0), (0, 1), (1, 1)):
                        vals[k1, d1] = asp.block(VG, (1, 0, 0), bgf(e), row, (0, 1, 0), kappa=(A_, k1, 0),
                                                 D=(D0, d1, 0), sqrt_mg=VG, metric_u="fixed")[1]
                    self.assertEqual(vals[0, 0], 0)
                    self.assertEqual(vals[1, 1], vals[1, 0] + vals[0, 1])          # linear
                    res[name, e] = (vals[1, 0], vals[0, 1])
                for i in (0, 1):
                    self.assertEqual(res[name, Q(1, 100)][i], -res[name, Q(-1, 100)][i])   # odd in field
            (a, b), (c, d) = res["mag", Q(1, 100)], res["ele", Q(1, 100)]
            self.assertNotEqual(a*d - b*c, 0, row)                                  # rank 2: no cancellation
            self.assertEqual(b/a, -Q(8, 25)*A_)                                     # (κ√A)_t
            self.assertEqual(d/c, Q(8, 25)*A_)                                      # (κ/√A)_t
            # Conformal Ω(t) leaves the mixing unchanged.
            for bgf in (mag, ele):
                X0 = asp.block(VG, (1, 0, 0), bgf(Q(1, 100)), row, (0, 1, 0), kappa=KAFF, D=(D0, 0, 0),
                               sqrt_mg=VG, metric_u="fixed")[1]
                X1 = asp.block(VG, (1, 0, 0), bgf(Q(1, 100)), row, (0, 1, 0), kappa=KAFF, D=(D0, 0, 0),
                               Om2=(1, 3, 0), sqrt_mg=VG, metric_u="fixed")[1]
                self.assertEqual(X0, X1)

    def test_s2_found_dynamic_frame_is_a_gap(self):
        """Observer-independent disformal metric from the material's own u: light widens to 5/4, the
        material front stays at speed 1 (a gap, not a common cone); extra mixing even at κ_t = D_t = 0,
        needing κ_t of opposite sign in electric and magnetic backgrounds to cancel."""
        for row in ROWS:
            p = cp(le.iso(1), row, kappa=(A_, 0, 0), D=(D0, 0, 0), sqrt_mg=VG)
            self.assertEqual(lf.multiplicity(p, VG)[0], 2)
            self.assertEqual(lf.multiplicity(p, Q(1))[0], 1)
            Dm = asp.block(VG, (1, 0, 0), le.iso(1), row, (0, 1, 0), kappa=(A_, 0, 0), D=(D0, 0, 0), sqrt_mg=VG)[0]
            self.assertGreater(Dm, 0)
            need = {}
            for name, bgf in (("mag", mag), ("ele", ele)):
                x0 = asp.block(VG, (1, 0, 0), bgf(Q(1, 100)), row, (0, 1, 0), kappa=(A_, 0, 0), D=(D0, 0, 0), sqrt_mg=VG)[1]
                x1 = asp.block(VG, (1, 0, 0), bgf(Q(1, 100)), row, (0, 1, 0), kappa=(A_, 1, 0), D=(D0, 0, 0), sqrt_mg=VG)[1]
                self.assertNotEqual(x0, 0)
                need[name] = -x0/(x1 - x0)                                   # κ_t that would cancel
            self.assertLess(need["mag"]*need["ele"], 0)

    def test_s2_dynamic_slopes(self):
        for row in ROWS:
            a, b, c = lc.material(row)
            energy, w = a + 3*b + 3*c, 2*(a + b + 2*c)
            r1, r2 = -1/(2*VG), -1/(4*VG**3)  # D_t=1, D_tt=0
            self.assertGreater(VG*w + 2*r1*energy, 0)
            for v in (Q(0), Q(1), VG):
                dm = asp.block(v, (1, 0, 0), le.iso(1), row, (0, 1, 0), D=(D0, 1, 0), sqrt_mg=VG)[0]
                self.assertEqual(dm, (VG*w + 2*r1*energy)*(v*v-1) - 4*(r2*energy+r1*w))
                self.assertGreater(dm, 0)
            for bgf in (mag, ele):
                e = Q(1, 100)
                for k1, d1 in ((0, 0), (1, 0), (0, 1), (1, 1)):
                    X = asp.block(VG, (1, 0, 0), bgf(e), row, (0, 1, 0), kappa=(A_, k1, 0),
                                  D=(D0, d1, 0), Om2=(1, 3, 0), sqrt_mg=VG)[1]
                    drift = A_*(1/VG - VG)
                    expected = (-2*VG*k1 + A_*d1/VG - drift*VG**2 if bgf is mag else
                                -2*k1 - A_*d1/VG**2 + drift*VG)
                    self.assertEqual(X/e, expected)

    def test_s2_oriented_metric(self):
        for row in ROWS:
            a, b, c = lc.material(row)
            w, mu = 2*(a + b + 2*c), 6*b
            s = w - (a + 3*b + 3*c)
            self.assertGreater(s, 0)
            for v in (Q(0), Q(1), VG):
                dm, x, df = asp.block(v, (1, 0, 0), le.iso(1), row, (0, 1, 0),
                                      kappa=KAFF, beta=1, sqrt_mg=1)
                self.assertEqual((dm, x, df), (w*(v*v-1), 0, (A_+s)*v*v-A_))
            for electric in (True, False):
                slope = asp.oriented_mixing(row, electric, A_, 1)
                # E_rest,y includes the boost of the wave's own magnetic perturbation.
                self.assertEqual(slope, -2*A_ - (w-2*mu-s if electric else s))
            # Along E0, g_0x = β F_0x. Null wave-normal speed √(1+b²) − b k_x.
            x, y = asp.pythag(Q(1), 2)
            for sign in (-1, 1):
                v = y - sign*x
                dm = asp.block(v, (sign, 0, 0), le.iso(1, (x, 0, 0)), row, (0, 1, 0),
                               kappa=(A_, 0, 0), beta=1, sqrt_mg=y)[0]
                self.assertLess(sign*dm, 0)

    def test_s3_impedance_not_speed(self):
        for k1, k2 in ((Q(1), Q(2)), (Q(3), Q(1)), (A_, A_*Q(121, 100))):
            r, tau = asp.fresnel(k1, k2)
            self.assertEqual(1 + r, tau)                                    # E continuous
            self.assertEqual(k1*(1 - r), k2*tau)                            # H = κB continuous
            self.assertEqual(k1*(1 - r*r), k2*tau*tau)                      # energy flux balance
            self.assertNotEqual(r, 0)
        # Speed is unchanged by a uniform scalar κ: the transverse null form vanishes at v = 1 for any κ.
        for lam in (Q(1), Q(11, 10)):
            kap = A_*lam**6
            for v in (Q(0), Q(1), VG):
                M = lc.P(v, (1, 0, 0), le.iso(lam), "I-A", kappa=(kap, A_, 0))
                self.assertEqual(M[4][4], kap*(v*v-1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
