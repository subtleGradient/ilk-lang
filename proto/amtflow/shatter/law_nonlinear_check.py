"""Exact checks for LAW-NONLINEAR.md (freeze 54f5513). No tolerance."""
from fractions import Fraction as Q
import unittest

import law_nonlinear as ln

A_ = ln.ALPHA
MASSES = (Q(1, 2), Q(1))
EPS = Q(1, 10**4)
DIRS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, -1), (Q(3, 5), Q(4, 5), 0), (0, Q(3, 5), Q(4, 5)),
        (Q(4, 5), 0, Q(3, 5)), (Q(2, 7), Q(3, 7), Q(6, 7)), (Q(-2, 3), Q(1, 3), Q(2, 3)),
        (Q(6, 7), Q(-2, 7), Q(3, 7)), (Q(-3, 5), 0, Q(-4, 5))]


def backgrounds(e):
    return {
        "magnetic": ((0, 0, 0), (0, 0, e)),
        "electric": ((e, 0, 0), (0, 0, 0)),
        "crossed null": ((e, 0, 0), (0, e, 0)),
        "generic oblique": ((e, 2*e, 0), (2*e, 0, e)),
    }


def basis6(k):
    t1, t2 = ln.transverse_basis(k)
    vecs = [(1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0) + tuple(k),
            (0, 0, 0) + tuple(t1), (0, 0, 0) + tuple(t2)]
    return [tuple(Q(x) for x in v) for v in vecs], (t1, t2)


def congruent(P, vecs):
    return [[sum(a*P[i][j]*b for i, a in enumerate(u) for j, b in enumerate(w)) for w in vecs] for u in vecs]


def schur2(P, vecs):
    """Exact Schur complement of the first four basis directions, on the two transverse ones."""
    R = congruent(P, vecs)
    Pbb = [r[:4] for r in R[:4]]
    db = ln.det(Pbb)
    S = [[ln.det([r[:4] + [r[4 + j]] for r in R[:4]] + [R[4 + i][:4] + [R[4 + i][4 + j]]])/db
          for j in range(2)] for i in range(2)]
    return S


def pred2(k, E0, B0, pols, m, cFF, cFG, cGG):
    n = ln.need(m)
    ls = [ln.ells(k, E0, B0, p) for p in pols]
    return [[(cFF - n)*ls[i][0]*ls[j][0] + cFG*(ls[i][0]*ls[j][1] + ls[i][1]*ls[j][0]) + cGG*ls[i][1]*ls[j][1]
             for j in range(2)] for i in range(2)]


class NonlinearRescue(unittest.TestCase):
    def test_n1_structure(self):
        for m in MASSES:
            for name, (E0, B0) in backgrounds(Q(1, 10)).items():
                for k in DIRS[:8]:
                    for v in (Q(1), Q(1, 3), Q(-2)):
                        P = ln.principal_form(v, k, E0, B0, m, 3, 1, 2)
                        n = [0, 0, 0] + list(map(Q, k)) + [-v]          # a_μ ∝ k_μ
                        self.assertTrue(all(sum(P[i][j]*n[j] for j in range(7)) == 0 for i in range(7)))
                        X = [row[3:7] for row in P[0:3]]                 # material × field (incl. a₀)
                        for c in range(4):
                            col = [X[r][c] for r in range(3)]
                            self.assertEqual(ln.cross(col, k), (0, 0, 0), (name, k, v))   # image ∥ k̂: rank one
                        # Gauss: ζ_L couples to a_L iff k̂·E0 ≠ 0 (v ≠ 0).
                        kE = sum(Q(a)*Q(b) for a, b in zip(k, E0))
                        cLL = sum(Q(k[i])*X[i][j]*Q(k[j]) for i in range(3) for j in range(3))
                        self.assertEqual(cLL != 0, kE != 0, (name, k, v))
                    P0 = ln.temporal(ln.principal_form(0, k, E0, B0, m, 3, 1, 2))
                    self.assertEqual(ln.det(P0), 0)
            P = ln.principal_form(Q(1, 2), (1, 0, 0), (0, 0, 0), (0, 0, 0), m)
            self.assertEqual(P[0][0], (m + 1)/4 - (1 + 4*A_/3))
            self.assertEqual(P[1][1], (m + 1)/4 - A_)
            self.assertEqual(P[3][3], A_/4)                       # longitudinal potential: K v², no gradient term
            self.assertEqual(P[4][4], A_/4 - A_)                  # transverse light: K(v² − 1)

    def test_n2_threshold_switching(self):
        for m in MASSES:
            n = ln.need(m)
            for name, (E0, B0) in backgrounds(EPS).items():
                ok = all(ln.psd(ln.temporal(ln.principal_form(1, k, E0, B0, m, n*Q(101, 100), 0, n)))
                         for k in DIRS)
                self.assertTrue(ok, (m, name))
                for cFF, cFG, cGG in ((n*Q(99, 100), 0, n), (2*n, 0, -n), (2*n, 2*n, n)):
                    bad = [k for k in DIRS
                           if not ln.psd(ln.temporal(ln.principal_form(1, k, E0, B0, m, cFF, cFG, cGG)))]
                    self.assertTrue(bad, (m, name, cFF, cFG, cGG))

    def test_n2_schur_matches_leading_order(self):
        m = Q(1, 2)
        n = ln.need(m)
        cs = (2*n, n/4, n)
        for name, bg in backgrounds(1).items():
            for k in (DIRS[4], DIRS[7], DIRS[8]):
                err = []
                for e in (Q(1, 10**3), Q(1, 10**4)):
                    E0 = tuple(Q(x)*e for x in bg[0])
                    B0 = tuple(Q(x)*e for x in bg[1])
                    vecs, pols = basis6(k)
                    S = schur2(ln.temporal(ln.principal_form(1, k, E0, B0, m, *cs)), vecs)
                    Sp = pred2(k, E0, B0, pols, m, *cs)
                    err.append(max(abs(S[i][j] - Sp[i][j]) for i in range(2) for j in range(2))/(e*e))
                # Residual is O(ε³): relative to ε², it falls by at least 5× per decade.
                self.assertLess(err[1]*5, err[0] + Q(1, 10**30), (name, k, err))

    def test_n3_certified_no_superluminal_root(self):
        for m in MASSES:
            n = ln.need(m)
            cs = (2*n, n/4, n)
            for name, (E0, B0) in backgrounds(EPS).items():
                for k in DIRS:
                    Pp = ln.temporal(ln.principal_form(1, k, E0, B0, m, *cs))
                    Pm = ln.temporal(ln.principal_form(-1, k, E0, B0, m, *cs))
                    P0 = ln.temporal(ln.principal_form(0, k, E0, B0, m, *cs))
                    M, J = ln.split(P0, Pp, Pm)
                    self.assertTrue(ln.psd(Pp) and ln.psd(Pm), (m, name, k))
                    self.assertTrue(ln.pd([[2*M[i][j] + J[i][j] for j in range(6)] for i in range(6)]))
                    self.assertTrue(ln.pd([[2*M[i][j] - J[i][j] for j in range(6)] for i in range(6)]))
            # The unrepaired shared modulus fails somewhere in every background.
            for name, (E0, B0) in backgrounds(EPS).items():
                self.assertTrue(any(not ln.psd(ln.temporal(ln.principal_form(1, k, E0, B0, m)))
                                    for k in DIRS), name)

    def test_n4_euler_heisenberg_control(self):
        xi = Q(1, 1000)
        cFF, cGG = 8*xi, 14*xi                         # ξ[(E²−B²)² + 7(E·B)²] = ½(8ξ)F² + ½(14ξ)G²
        e = Q(1, 100)
        k = (0, 0, 1)
        # Electric background along x: δe ∥ E0 (pol x) gets c_FF, δe ⟂ E0 gets c_GG.
        P = ln.principal_form(1, k, (e, 0, 0), (0, 0, 0), Q(1, 2), cFF, 0, cGG, shared=False)
        self.assertEqual((P[3][3], P[4][4], P[3][4]), (cFF*e*e, cGG*e*e, 0))
        # Magnetic background along x: δe ∥ B0 gets c_GG (the "7"), δe ⟂ B0 gets c_FF (the "4").
        P = ln.principal_form(1, k, (0, 0, 0), (e, 0, 0), Q(1, 2), cFF, 0, cGG, shared=False)
        self.assertEqual((P[3][3], P[4][4]), (cGG*e*e, cFF*e*e))
        self.assertEqual(cFF/cGG, Q(4, 7))
        # Without s-dependence there is no material mixing at all.
        P = ln.principal_form(1, (Q(3, 5), Q(4, 5), 0), (e, 0, 0), (0, e, 0), Q(1, 2), cFF, 0, cGG, shared=False)
        self.assertTrue(all(P[i][j] == 0 for i in range(3) for j in range(3, 7)))

    def test_n5_normalization(self):
        # Canonical field Ã = √K A: f = −F̃ + ½(c/K²)F̃², so c̃ = c/K² with K(1) = α.
        for m in MASSES:
            ctilde = ln.need(m)/A_**2
            self.assertEqual(ctilde, 4/(m - 4*A_/3))            # per ρ_τc²
            per_pc = ctilde*Q(1, 2)                              # ρ_τc² = 2P_c ⇒ value per P_c halves
            self.assertEqual(per_pc, 2/(m - 4*A_/3))
            self.assertTrue((4 < per_pc < Q(41, 10)) if m == Q(1, 2) else (2 < per_pc < Q(21, 10)))
        self.assertEqual(round(float(4/(Q(1, 2) - 4*A_/3)), 2), 8.16)
        self.assertEqual(round(float(2/(Q(1, 2) - 4*A_/3)), 2), 4.08)


if __name__ == "__main__":
    unittest.main(verbosity=2)
