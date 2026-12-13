"""Exact checks for LAW-EDGE.md (freeze 027deb2). E1–E5 are frozen predictions. FOUND marks the
shear coefficient, which was read off a probe and is then verified to second order. No tolerance."""
from fractions import Fraction as Q
import unittest

import law_edge as le

A_ = le.ALPHA
MASSES = (Q(1, 2), Q(1))
KS = ((Q(3, 5), Q(4, 5), 0), (Q(-4, 5), Q(3, 5), 0), (0, 0, 1), (1, 0, 0), (0, 1, 0),
      (Q(2, 7), Q(3, 7), Q(6, 7)))


def kSk(k):
    return 2*Q(k[0])*Q(k[1])                    # S = e₁e₂ᵀ + e₂e₁ᵀ


class EdgeRobustness(unittest.TestCase):
    def test_e1_compression_rarefaction(self):
        for m in MASSES:
            f, f1, _ = le.need_iso(1, m)
            self.assertEqual(f1/f, 3 + (4*A_/3)/(m - 4*A_/3))
            for lam in (Q(9, 10), Q(1), Q(11, 10)):
                for k in KS[:3]:
                    self.assertEqual(le.need_dir(k, le.iso(lam), m)[0], le.need_iso(lam**3, m)[0])
            c = (f, 0, 0)
            for E0, B0 in (((0, 0, 0), (0, 0, Q(1, 10))), ((0, 0, Q(1, 10)), (0, 0, 0))):
                comp = le.census((1, 0, 0), le.iso(Q(11, 10), E0, B0), m, c)
                rare = le.census((1, 0, 0), le.iso(Q(9, 10), E0, B0), m, c)
                self.assertTrue(comp["hyperbolic"] and comp["above"] >= 1, (m, E0, B0, comp))
                # ℓ_F mode moves inside; the ℓ_G mode stays exactly luminal (c_GG = 0 in the ansatz).
                self.assertTrue(rare["hyperbolic"] and rare["above"] == 0 and rare["mult"][1] == 1, (m, rare))

    def test_e2_density_dependent_c(self):
        for m in MASSES:
            for lam in (Q(9, 10), Q(11, 10)):
                ct = le.need_iso(lam**3, m)
                for f in (Q(1, 10), Q(1)):
                    mag = le.census((1, 0, 0), le.iso(lam, (0, 0, 0), (0, 0, f)), m, ct)
                    ele = le.census((1, 0, 0), le.iso(lam, (0, 0, f), (0, 0, 0)), m, ct)
                    self.assertEqual((mag["mult"][1], mag["above"]), (1, 0), (m, lam, f))
                    self.assertEqual((ele["mult"][1], ele["above"]), (1, 1), (m, lam, f))
                    # Constant c = need(s0) is exactly luminal at that density only.
                    for bg in (le.iso(lam, (0, 0, 0), (0, 0, f)), le.iso(lam, (0, 0, f), (0, 0, 0))):
                        r = le.census((1, 0, 0), bg, m, (ct[0], 0, 0))
                        self.assertEqual((r["mult"][1], r["above"]), (2, 0))

    def test_e3_elastic_shear(self):
        for m in MASSES:
            n1 = le.need_iso(1, m)[0]
            a = (4*A_/3)/(m - 4*A_/3)                 # FOUND: δneed/need = a γ_s k̂ᵀSk̂ + O(γ²)
            for k in KS:
                errs = []
                for g in (Q(1, 100), Q(1, 200)):
                    d = (le.need_dir(k, le.shear(g), m)[0] - le.need_dir(k, le.shear(-g), m)[0])/(2*g)
                    errs.append(abs(d - n1*a*kSk(k)))
                self.assertTrue(errs[1]*3 <= errs[0], (m, k, errs))   # residual is O(γ²)
            # Traceless at first order: orthonormal triple sums to 3·need(1) + O(γ²).
            tri = KS[:3]
            sums = [sum(le.need_dir(k, le.shear(g), m)[0] for k in tri) - 3*n1 for g in (Q(1, 100), Q(1, 200))]
            self.assertTrue(abs(sums[1])*3 <= abs(sums[0]))
            # Each sign of γ_s has a direction above need(1); constant edge goes superluminal there.
            bf = (0, 0, Q(1, 10))
            for g, k in ((Q(1, 100), KS[0]), (Q(-1, 100), KS[1])):
                self.assertGreater(le.need_dir(k, le.shear(g), m)[0], n1)
                r = le.census(k, le.shear(g, B0=bf), m, (n1, 0, 0))
                self.assertTrue(r["above"] >= 1, (m, g, r))
                # Margin 2a|γ| restores causality in every tested direction.
                cm = n1*(1 + 2*a*abs(g))
                for kk in KS:
                    r = le.census(kk, le.shear(g, B0=bf), m, (cm, 0, 0))
                    self.assertTrue(r["hyperbolic"] and r["above"] == 0 and r["below"] == 0, (m, g, kk))

    def test_e4_relaxed_shear(self):
        for m in MASSES:
            n1 = le.need_iso(1, m)[0]
            for k in KS:
                self.assertEqual(le.need_dir(k, le.shear(Q(1, 10), relaxed=True), m)[0], n1)
            for k in KS[:2]:
                r = le.census(k, le.shear(Q(1, 10), relaxed=True, B0=(0, 0, Q(1, 10))), m, (n1, 0, 0))
                self.assertEqual((r["mult"][1], r["mult"][-1], r["above"], r["below"]), (2, 2, 0, 0))

    def test_e5_boosts(self):
        for m in MASSES:
            n1 = le.need_iso(1, m)[0]
            for E0, B0 in (((0, 0, 0), (0, 0, Q(1, 10))), ((0, Q(1, 10), 0), (0, 0, 0)),
                           ((0, Q(1, 10), 0), (0, 0, Q(1, 5)))):
                for k in ((1, 0, 0), (-1, 0, 0), (Q(3, 5), Q(4, 5), 0), (0, Q(3, 5), Q(4, 5))):
                    r = le.census(k, le.boosted(1, E0, B0), m, (n1, 0, 0))
                    self.assertEqual((r["mult"][1], r["mult"][-1], r["above"], r["below"]), (2, 2, 0, 0),
                                     (m, E0, B0, k, r))
            # Compression travels with the boost: some direction goes superluminal.
            bad = [k for k in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (Q(3, 5), Q(4, 5), 0))
                   if (lambda r: r["above"] or r["below"])(
                       le.census(k, le.boosted(Q(11, 10), (0, 0, 0), (0, 0, Q(1, 10))), m, (n1, 0, 0)))]
            self.assertTrue(bad, m)


if __name__ == "__main__":
    unittest.main(verbosity=2)
