"""Exact checks for AMT-STATE.md. Rational-function identities in (t, s, y, z); no tolerance."""
from fractions import Fraction as Q
import unittest

import amt_spin_flux as sf
import amt_spin_flux_gauge as g
import amt_state as st

ALPHA, PC, TP = sf.ALPHA, sf.PC, sf.TP
M_, K0, E0, E1 = Q(1), Q(1), Q(1, 1000), Q(1, 2000)
S0, Y0 = Q(2), Q(1, 3)
PT = (0, S0, Y0, 0)                       # t, s, y, z; x = x(s) is never needed
X3, Y3, Z3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def couple(f, n):
    return sf.spatial(sf.flux(n, 0, sf.potential_spin(f.a)))


def a_tensor(s):
    """A_μν = ∂_μ a_ν - ∂_ν a_μ with ∂_μ a₀ from grad_a0."""
    a = (None,) + st.potential(s)
    da = [[s["grad_a0"][n] for n in range(4)]] + [[a[m].d(n) for n in range(4)] for m in (1, 2, 3)]
    return [[da[n][m] - da[m][n] for n in range(4)] for m in range(4)]


class StateAudit(unittest.TestCase):
    def lifts(self, sign):
        return st.w3(M_, K0, E0, E1, sign)

    def test_w3_same_u_same_split(self):
        for sign in (1, -1):
            A, B, p = self.lifts(sign)
            self.assertTrue(st.q_of(A) == st.q_of(B))
            self.assertTrue(st.dot(A["R"], A["R"]) == st.dot(B["R"], B["R"]))   # shear load
            self.assertTrue(st.dot(A["L"], A["L"]) == st.dot(B["L"], B["L"]))   # bulk load
            self.assertTrue(A["V"] == B["V"])
            self.assertTrue(st.curl(A["R"]) == st.curl(B["R"]))                 # same Ω
            for s in (A, B):
                self.assertTrue(st.dot(s["R"], st.curl(s["R"])).is_zero())     # R∧dR = 0
                self.assertTrue(st.div(s["V"]).is_zero())
                self.assertTrue(all(c.is_zero() for c in st.curl(s["L"])))
                self.assertTrue(all(r.is_zero() for r in st.faraday_residual(s)))
                ga = s["grad_a0"]                                               # a₀ exists locally
                self.assertTrue(all(ga[i].d(j) == ga[j].d(i) for i in range(4) for j in range(4)))
                q = st.q_of(s).at(PT)
                self.assertTrue(0 < q < 1, q)
            tA, tB = a_tensor(A), a_tensor(B)
            self.assertTrue(all(tA[m][n] == tB[m][n] for m in range(4) for n in range(4)))
            # The lifts differ everywhere by ε d(χ₀), dχ₀ = (sign·m s, -m, 0): a pure potential change.
            d = tuple(b - a for a, b in zip(A["R"], B["R"]))
            self.assertTrue(d[0] == p["eps"]*p["P"] and d[1] == p["eps"]*(-M_) and d[2].is_zero())
            self.assertTrue(st.Rat(st.S*sign*M_).d(2).is_zero()
                            and st.Rat(-M_).d(1).is_zero())                     # dχ₀ closed
            ga = [b - a for a, b in zip(A["grad_a0"], B["grad_a0"])]
            self.assertTrue(ga[1] == p["P"]*(-ALPHA*TP*E1) and ga[2] == st.Rat(ALPHA*TP*E1*M_))

    def test_w3_both_pairs_orthogonal(self):
        for sign in (1, -1):
            A, B, p = self.lifts(sign)
            lam, db = A["pair"]
            self.assertTrue(tuple(lam*b for b in db) == A["R"])
            gl = tuple(lam.d(i) for i in (1, 2, 3))
            self.assertTrue(st.dot(gl, db).is_zero())
            self.assertNotEqual(gl[0].at(PT), 0)                                # |Dλ| > 0
            lam2, db2 = B["pair"]
            self.assertTrue(tuple(lam2*b for b in db2) == B["R"])
            self.assertTrue(all(c.is_zero() for c in st.curl(db2)))             # β′ exists locally
            gl2 = tuple(lam2.d(i) for i in (1, 2, 3))
            ratio = st.dot(gl2, db2)/(lam2*st.dot(db2, db2))
            self.assertTrue(ratio == st.Rat(p["kappa"]))                        # constant ⇒ reparametrizable
            # (λ′e^{-κβ′}, e^{κβ′}/κ): dλ̃·dβ̃ ∝ (dλ′ - κλ′dβ′)·dβ′ = 0, and its y-part -κλ′ ≠ 0.
            gt = tuple(a - lam2*b*p["kappa"] for a, b in zip(gl2, db2))
            self.assertTrue(st.dot(gt, db2).is_zero())
            self.assertNotEqual(gt[1].at(PT), 0)
            # PP 155's radius λ/|dλ| is the same on both orthogonal lifts (= |R|/|Ω|).
            self.assertTrue(lam2*lam2/st.dot(gt, gt) == lam*lam/st.dot(gl, gl))
            # The profile ODE Λ′P = κ₀Λ², and P² = 2mΛ - m² (k = -m).
            lh = p["lam_hat"]
            self.assertTrue(lh.d(1)*p["P"] == lh*lh*p["kappa"])
            self.assertTrue(p["P"]*p["P"] == lh*(2*M_) - M_*M_)

    def test_w3_branch_is_isolated_and_chart_fails(self):
        A, B, p = self.lifts(1)
        lh = p["lam_hat"]
        # Another shift k = -m/2: P² = -2kΛ - k²; (Λ′P/Λ²)² is not constant, so no orthogonal pair.
        k = -M_/2
        r2 = lh.d(1)*lh.d(1)*(lh*(-2*k) - k*k)/(lh*lh*lh*lh)
        self.assertFalse(r2.partial(1).is_zero())
        # Lift B's pair chart fails at s = 1 (λ′ = 0, dβ′ has a pole) where R′ = ε(m, 0) ≠ 0 and lift A is regular.
        one = (0, 1, Y0, 0)
        self.assertEqual(p["M"].at(one), 0)
        self.assertNotEqual(B["R"][0].at(one), 0)
        self.assertEqual(B["pair"][1][0].den.at(one), 0)
        self.assertNotEqual(B["pair"][1][0].num.at(one), 0)
        self.assertNotEqual(A["pair"][0].at(one), 0)
        self.assertTrue(st.q_of(A) == st.q_of(B))

    def test_w3_proposed_observables_move(self):
        for sign in (1, -1):
            A, B, p = self.lifts(sign)
            fA, fB = st.field_at(A, PT), st.field_at(B, PT)
            self.assertEqual(sf.A_low(fA), sf.A_low(fB))
            tA, tB = sf.belinfante_linear(fA.da), sf.belinfante_linear(fB.da)
            self.assertEqual(tB[1][0] - tA[1][0], 2*PC*ALPHA*TP*E1*sign*M_*S0)   # x-face power
            self.assertEqual(tB[2][0] - tA[2][0], -2*PC*ALPHA*TP*E1*M_)          # y-face power
            self.assertNotEqual(couple(fA, Z3), couple(fB, Z3))
            self.assertNotEqual(couple(fA, X3), couple(fB, X3))
            cA, cB = sf.canonical(fA)[0], sf.canonical(fB)[0]
            self.assertNotEqual([cA[i][j] for i in range(4) for j in range(4)],
                                [cB[i][j] for i in range(4) for j in range(4)])
            # Sourced readings: P_c(U - η) is a function of U; κM of A. Both agree.
            self.assertEqual(sf.w.wave(sf.M, sf.A_low(fA)), sf.w.wave(sf.M, sf.A_low(fB)))
            self.assertEqual(st.q_of(A).at(PT), st.q_of(B).at(PT))

    def test_first_order_rigidity_identity(self):
        # For an orthogonal pair, R × b = λ|∇β|²∇λ: a same-U, same-|R|, liftable first-order
        # variation ∇χ ⟂ R, b is ∥ ∇λ, hence χ = F(λ), a β-remap.
        beta = g.X*g.Y + g.Z
        gb = g.grad(beta)

        def rxb(lam):
            R = tuple(lam*c for c in gb)
            b = g.curl(R)
            return (R[1]*b[2] - R[2]*b[1], R[2]*b[0] - R[0]*b[2], R[0]*b[1] - R[1]*b[0])

        lam = g.X*g.X - g.Y*g.Y                               # ∇λ·∇(xy + z) = 0
        self.assertEqual(g.dot(g.grad(lam), gb), g.ZERO)
        self.assertEqual(rxb(lam), tuple(lam*g.dot(gb, gb)*c for c in g.grad(lam)))
        bad = lam + g.X                                       # control: not orthogonal
        self.assertNotEqual(g.dot(g.grad(bad), gb), g.ZERO)
        self.assertNotEqual(rxb(bad), tuple(bad*g.dot(gb, gb)*c for c in g.grad(bad)))

    def test_h1_matched_stress_different_future(self):
        k = Q(1, 3)
        heat = ALPHA*st.simple_shear_phi(k)       # s(χ - 0) = μ(Φ₀ - 0) at s = 1, full relaxation
        for m in (Q(1, 2), Q(1)):
            cold = st.r1_rest(1, 0, 0, m)
            hot = st.r1_rest(1, 0, heat, m)
            self.assertEqual(cold["b"], hot["b"])                 # same density, same isotropic stress
            self.assertEqual(hot["e"] - cold["e"], heat)
            self.assertEqual(hot["cT2"]/cold["cT2"], (m + 1)/(m + 1 + heat))
            self.assertEqual(hot["cL2"]/cold["cL2"], (m + 1)/(m + 1 + heat))
            self.assertLess(hot["cT2"], cold["cT2"])
            # Matched stress at any instant: stress uses (s, B) only, so heat is invisible to it.
            self.assertEqual(st.r1_rest(1, Q(1, 7), 0, m)["b"], st.r1_rest(1, Q(1, 7), heat, m)["b"])
        # An isotropic AMT rest reading carries one number: E = P_c(1-q), H = P_c(1/q-1).
        for q in (Q(1, 2), Q(3, 4)):
            H = PC*(1/q - 1)
            self.assertEqual(PC*(1 - 1/(1 + H/PC)), PC*(1 - q))  # matched H forces matched E


if __name__ == "__main__":
    unittest.main(verbosity=2)
