"""Exact checks for LAW-COINCIDENT.md (freeze cb285f7). No tolerance."""
from fractions import Fraction as Q
import unittest

import law_coincident as lc
import law_edge as le
import law_finite as lf
import law_nonlinear as ln

A_ = lc.ALPHA
ROWS = ("I-A", "I-B")
KAFF = (A_, A_, 0)                                    # κ = αt about t0 = 1 (CM-like, affine)
BIG = Q(10**6)
CSETS = {"none": ((0, 0, 0), (0, 0, 0)), "unit": ((1, 0, 0), (1, 0, 0)),
         "huge with t-curvature": ((BIG, BIG, BIG), (BIG, BIG, BIG))}


def bgs(e):
    return {"magnetic": le.iso(1, (0, 0, 0), (0, 0, e)), "electric": le.iso(1, (0, e, 0), (0, 0, 0)),
            "crossed null": le.iso(1, (0, e, 0), (0, 0, e))}


def strained():
    return {"identity": le.iso(1), "compressed": le.iso(Q(11, 10)), "sheared": le.shear(Q(1, 10))}


class Coincident(unittest.TestCase):
    def test_x1_luminal_longitudinal_material(self):
        for row in ROWS:
            for name, bg in strained().items():
                for k in ((1, 0, 0), (Q(3, 5), Q(4, 5), 0), (Q(2, 7), Q(3, 7), Q(6, 7))):
                    Dm, _, _ = lc.null_block(k, bg, row, (0, 1, 0), kappa=(1, 0, 0))
                    self.assertEqual(Dm, 0, (row, name, k))
                    # A transverse label direction has positive null form.
                    M = lc.P(1, k, bg, row, kappa=(1, 0, 0))
                    t1, _ = ln.transverse_basis(k)
                    P0 = [r[1:4] for r in bg.Psi0]
                    zt = [sum(P0[A][i]*Q(t1[i]) for i in range(3)) for A in range(3)] + [Q(0)]*4
                    self.assertGreater(lc.congruent(M, zt, zt), 0)

    def test_x2_universal_obstruction(self):
        for row in ROWS:
            for cname, (cFF, cGG) in CSETS.items():
                for e in (Q(1, 10**6), Q(1, 10**3)):
                    for bname, bg in bgs(e).items():
                        dets = []
                        for k in ((1, 0, 0), (-1, 0, 0)):
                            Dm, X, Df = lc.null_block(k, bg, row, (0, 1, 0), kappa=KAFF, cFF=cFF, cGG=cGG)
                            dets.append(Dm*Df - X*X)
                        # ε = 10⁻⁶ is inside the asymptotic regime for every c-set.
                        if e == Q(1, 10**6) or cname != "huge with t-curvature":
                            self.assertLess(min(dets), 0, (row, cname, e, bname, dets))
                            M = le.temporal(lc.P(1, (1, 0, 0), bg, row, kappa=KAFF, cFF=cFF, cGG=cGG))
                            self.assertFalse(ln.psd(M))
            # A census sample: a real root above 1.
            r = lc.census((1, 0, 0), bgs(Q(1, 10))["magnetic"], row, kappa=KAFF, cFF=(1, 0, 0), cGG=(1, 0, 0))
            self.assertTrue(r["above"] >= 1 or r["below"] >= 1, r)

    def test_x2_window_report(self):
        """Not frozen as a prediction: report whether large c's open a finite-field window.
        Slope-free curvature (c_t = 0, c_tt ≫ 0) does; a large t-slope adds to the mixing and does not.
        Weak fields fail in both."""
        e_big, e_small = Q(1, 10), Q(1, 10**6)
        flat = ((BIG, 0, BIG), (BIG, 0, BIG))
        sloped = CSETS["huge with t-curvature"]
        val = {}
        for name, (cFF, cGG) in (("flat", flat), ("sloped", sloped)):
            for e in (e_big, e_small):
                Dm, X, Df = lc.null_block((1, 0, 0), bgs(e)["magnetic"], "I-A", (0, 1, 0),
                                          kappa=KAFF, cFF=cFF, cGG=cGG)
                val[name, e] = Dm*Df - X*X
        self.assertGreater(val["flat", e_big], 0)
        self.assertLess(val["flat", e_small], 0)
        self.assertLess(val["sloped", e_big], 0)
        self.assertLess(val["sloped", e_small], 0)

    def test_x3_curvature_sign_flip(self):
        kap = (A_, 0, A_*4)                                      # κ_t = 0, κ_tt = 4α at t0 = 1
        for row in ROWS:
            e = Q(1, 100)
            dm = {n: lc.null_block((1, 0, 0), bg, row, (0, 1, 0), kappa=kap)[0]
                  for n, bg in bgs(e).items() if n != "crossed null"}
            self.assertTrue(dm["magnetic"] < 0 < dm["electric"], dm)
            M = le.temporal(lc.P(1, (1, 0, 0), bgs(e)["magnetic"], row, kappa=kap))
            self.assertFalse(ln.psd(M))
            # Analytic: D_m = −4t0²κ_tt F0 + O(F0²), F0 = ±e²/2.
            self.assertEqual(dm["magnetic"], -4*kap[2]*e*e/2)
            self.assertEqual(dm["electric"], 4*kap[2]*e*e/2)

    def test_x4_axion_cannot_cancel(self):
        for row in ROWS:
            for th in ((0, A_, 0), (0, -A_, 0), (0, 5*A_, 0)):
                for bname, bg in bgs(Q(1, 10**3)).items():
                    M = le.temporal(lc.P(1, (1, 0, 0), bg, row, kappa=KAFF, theta=th))
                    M2 = le.temporal(lc.P(1, (-1, 0, 0), bg, row, kappa=KAFF, theta=th))
                    self.assertFalse(ln.psd(M) and ln.psd(M2), (row, th, bname))

    def test_x5_decoupled_escape(self):
        bgf = ((0, Q(1, 10), 0), (0, 0, Q(1, 5)))            # F0 = 3/200, G0 = 0
        F0 = Q(3, 200)
        for row in ROWS:
            for name, bg0 in strained().items():
                bg = bg0.with_field(*bgf)
                # Admissible field theory needs f_F = −κ + c_FF F0 < 0; take c's of order α.
                for cFF, cGG in (((0, 0, 0), (0, 0, 0)), ((A_, 0, 0), (3*A_, 0, 0))):
                    kw = dict(kappa=(A_, 0, 0), cFF=cFF, cGG=cGG)
                    for k in ((1, 0, 0), (Q(3, 5), Q(4, 5), 0)):
                        self.assertTrue(ln.psd(le.temporal(lc.P(1, k, bg, row, **kw))), (row, name, k))
                        r = lc.census(k, bg, row, **kw)
                        self.assertEqual((r["above"], r["below"]), (0, 0), (row, name, k))
                        self.assertGreaterEqual(r["mult"][1], 1)       # the luminal material front remains
            # Diagnosis of the first run: c_FF = 1 makes f_F > 0 here. The failure sits in the
            # decoupled field block (longitudinal potential entry κ − c_FF F0 < 0), not in the material.
            M = lc.P(1, (1, 0, 0), le.iso(1).with_field(*bgf), row, kappa=(A_, 0, 0), cFF=(1, 0, 0), cGG=(1, 0, 0))
            self.assertEqual(M[3][3], A_ - 1*F0)
            self.assertLess(M[3][3], 0)
            self.assertTrue(all(M[i][j] == 0 for i in range(3) for j in range(3, 7)))   # decoupled
            self.assertTrue(ln.psd([r[0:3] for r in M[0:3]]))

    def test_x6_split_collapses(self):
        I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        scal = lambda c: [[c*x for x in r] for r in I3]
        axes = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
        # ε = ν = κI: every axis and an oblique direction have two luminal polarizations (rank 1).
        for k in axes + ((Q(3, 5), Q(4, 5), 0),):
            self.assertEqual(lf.rank(lc.dispersion(scal(Q(2)), scal(Q(2)), k, 1)), 1)
        # Coaxial but unequal: some axis loses a luminal polarization.
        for eps, nu in (([2, 2, 2], [2, 2, 3]), ([1, 2, 3], [3, 2, 1]), ([2, 2, 3], [2, 2, 3])):
            E = [[eps[i] if i == j else 0 for j in range(3)] for i in range(3)]
            N = [[nu[i] if i == j else 0 for j in range(3)] for i in range(3)]
            self.assertTrue(any(lf.rank(lc.dispersion(E, N, k, 1)) > 1 for k in axes), (eps, nu))
        # Paper: per axis the two speeds² are ν_c/ε_b and ν_b/ε_c (b, c the other axes);
        # all six equal to 1 force ε₁ = ε₂ = ε₃ = ν₁ = ν₂ = ν₃.


if __name__ == "__main__":
    unittest.main(verbosity=2)
