"""Exact checks for LAW-FINITE.md (freeze edfe299). Frozen predictions are marked P1–P5;
results found by the frozen scan (and its degeneracy probe) are marked FOUND. No tolerance."""
from fractions import Fraction as Q
import unittest

import amt_spin_flux_gauge as g
import law_finite as lf
import law_nonlinear as ln

A_ = ln.ALPHA
MASSES = (Q(1, 2), Q(1))
DIRS = lf.DIRS


def causal_hyperbolic(k, E0, B0, m, cs):
    r = lf.root_report(lf.char_poly(k, E0, B0, m, cs))
    return r["hyperbolic"] and not r["above"] and not r["below"], r


class FiniteField(unittest.TestCase):
    def test_p1_gauss_stiffening(self):
        for m, ok_e, bad_e in ((Q(1, 2), Q(4), Q(41, 10)), (Q(1), Q(29, 5), Q(59, 10))):
            for E0, expect in ((ok_e, True), (bad_e, False)):
                p = lf.char_poly((1, 0, 0), (E0, 0, 0), (0, 0, 0), m, (0, 0, 0))
                A = m + 1 - A_*E0**2
                C = 1 + 4*A_/3 - A_*E0**2
                beta = 2*A_*E0
                factor = [-(C*A_ + beta**2), Q(0), A*A_]                 # A K v² − (C K + β²)
                self.assertEqual(lf.pdivmod(p, factor)[1], [])
                self.assertEqual(((C*A_ + beta**2)/(A*A_) <= 1), expect)
                ok, r = causal_hyperbolic((1, 0, 0), (E0, 0, 0), (0, 0, 0), m, (0, 0, 0))
                self.assertEqual(ok, expect, (m, E0, r))
            # Threshold E0² = (m − 4α/3)/(4α) lies between the two samples.
            th = (m - 4*A_/3)/(4*A_)
            self.assertTrue(ok_e**2 < th < bad_e**2)
            # The rescue's longitudinal ℒ_EE moves it up: causal at E0 = 5 along E0.
            for name in ("edge", "interior"):
                self.assertTrue(causal_hyperbolic((1, 0, 0), (5, 0, 0), (0, 0, 0), m, lf.choices(m)[name])[0])

    def test_found_edge_exactly_luminal(self):
        """At the edge, both transverse modes sit exactly at v = ±1 (double, semisimple) in every
        background, below the static loss. Paper: on the null cone s² = det h = 1 + 2ζ_L − |ζ_⊥|²,
        so K = αs² is linear in ζ_L, the material gap is exactly m − 4α/3, and
        ½(m − 4α/3)ζ_L² − 2αζ_L ℓ_F + ½need ℓ_F² is a perfect square."""
        for m in MASSES:
            cs = lf.choices(m)["edge"]
            for e in (Q(1, 2), Q(2)):
                for name, (E0, B0) in lf.backgrounds(e).items():
                    for k in DIRS[3:6]:
                        ok, r = causal_hyperbolic(k, E0, B0, m, cs)
                        self.assertTrue(ok, (m, e, name, k))
                        self.assertEqual((r["mult"][1], r["mult"][-1]), (2, 2), (m, e, name, k))
                        for v in (1, -1):
                            self.assertEqual(lf.kernel_dim(k, E0, B0, m, cs, Q(v)), 2)
            # Inside the cone the luminal roots leave ±1 (k ⟂ B0): subluminal, not degenerate.
            r = lf.root_report(lf.char_poly((1, 0, 0), (0, 0, 0), (0, 0, 1), m, lf.choices(m)["interior"]))
            self.assertEqual((r["mult"][1], r["above"]), (0, 0))
            # Without rescue one mode is luminal (ℓ_G) and one superluminal.
            r = lf.root_report(lf.char_poly((1, 0, 0), (0, 0, 0), (0, 0, 1), m, (0, 0, 0)))
            self.assertEqual((r["mult"][1], r["above"]), (1, 1))

    def test_p3_interior_small_fields(self):
        for m in MASSES:
            cs = lf.choices(m)["interior"]
            for e in (Q(1, 10), Q(1, 2)):
                for name, (E0, B0) in lf.backgrounds(e).items():
                    for k in DIRS:
                        self.assertTrue(causal_hyperbolic(k, E0, B0, m, cs)[0], (m, e, name, k))

    def test_p4_static_energy(self):
        # Field-only magnetic energy along B: H = αB²/2 − cB⁴/8, so H″ = α − 3cB²/2 (frozen P4).
        for m in MASSES:
            c = ln.need(m)
            H = lambda b: A_*b*b/2 - c*b**4/8
            b_max2 = 2*A_/c
            self.assertGreater(H(Q(1)), 0)
            # Correction to the freeze: H peaks at B² = 2α/c (H′ = αB − cB³/2 = 0) and turns
            # negative only beyond B² = 4α/c; unbounded below as B → ∞.
            x = Q(3, 2)*b_max2                                            # B² between the two
            self.assertLess(A_ - c*x/2, 0)                                # H′/B < 0: decreasing
            self.assertGreater(A_*x/2 - c*x*x/8, 0)                       # but still positive
            x = 4*b_max2
            self.assertLess(A_*x/2 - c*x*x/8, 0)
        # FOUND: the material lowers the loss. Exact static condition for k ⟂ B0 (δB ∥ B0, δs):
        #   (α − 3cB²/2)(1 + 4α/3 + αB²) ≥ (2αB)²  — magnetostriction plus truncated quartic.
        cases = ((Q(1, 2), "edge", Q(29, 10), Q(3)), (Q(1, 2), "interior", Q(22, 10), Q(23, 10)),
                 (Q(1), "edge", Q(37, 10), Q(38, 10)), (Q(1), "interior", Q(29, 10), Q(3)),
                 (Q(1, 2), "none", Q(67, 10), Q(68, 10)), (Q(1), "none", Q(67, 10), Q(68, 10)))
        for m, name, lo, hi in cases:
            c = lf.choices(m)[name][0]
            cond = lambda b: (A_ - 3*c*b*b/2)*(1 + 4*A_/3 + A_*b*b) - (2*A_*b)**2
            self.assertGreater(cond(lo), 0, (m, name))
            self.assertLess(cond(hi), 0, (m, name))
            for b, expect in ((lo, True), (hi, False)):
                R, _ = lf.static_energy_hessian((1, 0, 0), (0, 0, 0), (0, 0, b), m, lf.choices(m)[name])
                self.assertEqual(R is not None and ln.psd(R), expect, (m, name, b))
                # Static loss coincides with loss of hyperbolicity (a root pair through v = 0).
                if name != "none":
                    r = lf.root_report(lf.char_poly((1, 0, 0), (0, 0, 0), (0, 0, b), m, lf.choices(m)[name]))
                    self.assertEqual(r["hyperbolic"], expect, (m, name, b))
        # The frozen field-only P4 threshold 2α/(3c) overstates the range: edge, m = ½, B = 3.1 < 3.35.
        c = ln.need(Q(1, 2))
        self.assertGreater(2*A_/(3*c), Q(31, 10)**2)
        R, _ = lf.static_energy_hessian((1, 0, 0), (0, 0, 0), (0, 0, Q(31, 10)), Q(1, 2), lf.choices(Q(1, 2))["edge"])
        self.assertFalse(ln.psd(R))
        # Unrescued magnetostrictive threshold is exactly B² = (1 + 4α/3)/(3α).
        self.assertTrue(Q(67, 10)**2 < (1 + 4*A_/3)/(3*A_) < Q(68, 10)**2)
        # Electric backgrounds stay convex (frozen P4), sampled up to E0 = 5.
        for m in MASSES:
            for name in ("edge", "interior"):
                for k in (DIRS[0], DIRS[1], DIRS[5]):
                    R, LEE = lf.static_energy_hessian(k, (5, 0, 0), (0, 0, 0), m, lf.choices(m)[name])
                    self.assertTrue(ln.psd(R) and ln.pd(LEE))

    def test_p5_rest_material(self):
        # Label equation at identity labels and rest: ∂_A(ℒ_s) = 0, with ℒ_s = −e′(1) − K′(1)F.
        # The jet gradient in ζ′ along k̂ equals ℒ_s·k̂ for any uniform background.
        for E0, B0 in (((0, 0, 0), (0, 0, 2)), ((3, 0, 0), (0, 0, 0)), ((1, 2, 0), (2, 0, 1))):
            for m in MASSES:
                F = (sum(Q(b)**2 for b in B0) - sum(Q(e)**2 for e in E0))/2
                Ls = -(m + 1) - 2*A_*F                     # e′(1) = m + 1 (Φ′(1) = 0), K′(1) = 2α
                cs = lf.choices(m)["interior"]
                k = (Q(3, 5), Q(4, 5), 0)
                grad = tuple(lf.static_lagrangian_gradient(k, E0, B0, m, cs)[6:9])
                self.assertEqual(grad, tuple(Ls*Q(x) for x in k))
        T, X, Y = g.T, g.X, g.Y
        # (a) one null plane wave of arbitrary polynomial profile: F = G = 0 identically.
        p = (T - X)*(T - X)*(T - X)*Q(1, 7) + (T - X)*2
        Ey, Bz = -p.d(0), p.d(1)                          # a_y = p(t − x): E = −∂_t a, B_z = ∂_x a_y
        self.assertEqual((Bz*Bz - Ey*Ey)*Q(1, 2), g.ZERO)
        self.assertEqual(Ey*g.ZERO, g.ZERO)               # G = E·B = E_y B_y = 0 (B_y = 0)
        # (b) counter-propagating pair: F = −2p′r′ ≠ 0 and varies, so −K′∇F ≠ 0 at rest.
        r = (T + X)*(T + X)*Q(1, 3)
        Ey = -(p.d(0) + r.d(0))
        Bz = p.d(1) + r.d(1)
        F = (Bz*Bz - Ey*Ey)*Q(1, 2)
        self.assertNotEqual(F.d(1), g.ZERO)
        # (c) static harmonic field B = ∇(x² − y²): div B = curl B = 0, F = 2(x² + y²), ∇F ≠ 0.
        Bv = (X*2, Y*(-2), g.ZERO)
        self.assertEqual(g.div(Bv), g.ZERO)
        self.assertEqual(g.curl(Bv), (g.ZERO,)*3)
        F = g.dot(Bv, Bv)*Q(1, 2)
        self.assertNotEqual(F.d(1), g.ZERO)

    def test_degeneracies(self):
        for m in MASSES:
            for name in ("edge", "interior", "none"):
                cs = lf.choices(m)[name]
                for E0, B0, k in (((0, 0, 0), (0, 0, 1), (1, 0, 0)), ((1, 2, 0), (2, 0, 1), DIRS[5])):
                    r = lf.root_report(lf.char_poly(k, E0, B0, m, cs))
                    self.assertEqual(r["mult"][0], 2)                       # temporal gauge
                    self.assertEqual(lf.kernel_dim(k, E0, B0, m, cs, Q(0)), 1)   # Jordan: removed by Gauss
                # k ∥ B0: ℓ_F = ℓ_G = 0, both polarizations exactly luminal and semisimple.
                r = lf.root_report(lf.char_poly((0, 0, 1), (0, 0, 0), (0, 0, 1), m, cs))
                self.assertEqual((r["mult"][1], r["mult"][-1]), (2, 2))
                self.assertEqual(lf.kernel_dim((0, 0, 1), (0, 0, 0), (0, 0, 1), m, cs, Q(1)), 2)
            # Crossed null: inside the cone exactly one propagation sense along E×B stays luminal.
            cs = lf.choices(m)["interior"]
            up = lf.root_report(lf.char_poly((0, 0, 1), (1, 0, 0), (0, 1, 0), m, cs))["mult"]
            dn = lf.root_report(lf.char_poly((0, 0, -1), (1, 0, 0), (0, 1, 0), m, cs))["mult"]
            self.assertEqual((up[1], up[-1], dn[1], dn[-1]), (0, 2, 2, 0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
