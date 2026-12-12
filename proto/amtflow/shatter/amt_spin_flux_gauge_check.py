"""Exact checks for AMT-SPIN-FLUX §Same A, same U, same stored state. No tolerance."""
from fractions import Fraction as Q
import unittest

import amt_spin_flux as sf
import amt_spin_flux_gauge as g
from amt_spin_flux_check import law_states

ALPHA, PC, TP, KAPPA = sf.ALPHA, sf.PC, sf.TP, sf.KAPPA
P = (0, Q(1, 2), Q(1, 3), 0)          # t, x, y, z
DELTA = Q(1, 1000)
X3, Y3, Z3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def couple(f, n):
    return sf.spatial(sf.flux(n, 0, sf.potential_spin(f.a)))


def spin_density(f):
    sc = sf.canonical(f)[1]
    return tuple(sc[0][i][j] for i in (1, 2, 3) for j in (1, 2, 3))


def same_u(test, s1, s2, point):
    """Everything U sees agrees as polynomials: q, V, Ω (u and v₀ are shared)."""
    test.assertEqual(g.q_poly(s1), g.q_poly(s2))
    test.assertEqual(s1["V"], s2["V"])
    test.assertEqual(g.curl(s1["R"]), g.curl(s2["R"]))
    for s in (s1, s2):
        # Differential constraints on the lift and Faraday-consistent potential.
        test.assertEqual(g.dot(s["R"], g.curl(s["R"])), g.ZERO)        # R∧dR = 0
        test.assertEqual(g.div(s["V"]), g.ZERO)
        test.assertEqual(g.curl(s["L"]), (g.ZERO,)*3)
        test.assertEqual(g.a_tensor(s), g.intended_a(s))
        q = g.q_poly(s).at(point)
        test.assertTrue(0 < q < 1, q)
    test.assertEqual(g.a_tensor(s1), g.a_tensor(s2))


class SameUAudit(unittest.TestCase):
    def test_published_remaps_change_q(self):
        lam = g.plane_state(DELTA)
        for c2 in (Q(1, 7), 1, -2):
            shift = g.shear_remap_q_shift(lam, c2)
            self.assertNotEqual(shift, g.ZERO)
            self.assertEqual(shift.get((0, 0, 2, 0)), c2*c2)       # y² term: zero only if c₂ = 0
            self.assertEqual(shift.at((0, 0, 0, 0)), 0)            # equal at β = 0 ...
            self.assertNotEqual(shift.d(2).at((0, 0, 0, 0)), 0)    # ... but not nearby
            # From L = 0 no longitudinal load can absorb it: |L′|² = -Δ/α < 0 on one side.
            h = Q(1, 10**4)
            self.assertTrue(max(shift.at((0, 0, h, 0)), shift.at((0, 0, -h, 0))) > 0)
        # AMT-TOPOLOGY: c₂ = 1 at β = 1/2 leaves the domain.
        q = 1 - (lam + g.Y*1).at((0, 0, Q(1, 2), 0))**2/ALPHA
        self.assertLess(q, 0)
        for c4 in (Q(1, 3), -1):
            shift = g.beta_remap_q_shift(lam, c4)
            dl = g.grad(lam)
            self.assertEqual(shift, lam*lam*g.dot(dl, dl)*(4*c4*c4))  # orthogonal pair: c₄ = 0 only
        # Both remaps keep Ω; the U-gauge (λ/g′, g(β)) of AMT-TOPOLOGY keeps R itself.
        R = (g.ZERO, lam, g.ZERO)
        self.assertEqual(g.curl((g.ZERO, lam + g.Y*Q(1, 7), g.ZERO)), g.curl(R))
        self.assertEqual(tuple(p*Q(1, 3) for p in (g.ZERO, lam*3, g.ZERO)), R)

    def test_w0_unstored_temporal_potential(self):
        # Same stored lift, same U: only a₀ → a₀ + F(t). AMT stores no a₀.
        f1, f2, f3 = Q(1, 5), Q(1, 3), Q(-2, 7)
        for law, waves in law_states().items():
            f = sf.field(waves, Y3)
            h = sf.gauge(f, (f1, 0, 0, 0),
                         sf.tensor(2, lambda m, n: f2 if m == n == 0 else 0),
                         sf.tensor(3, lambda m, n, r: f3 if m == n == r == 0 else 0))
            x = sf.A_low(f)
            self.assertEqual(sf.A_low(h), x)
            self.assertEqual(h.a[1:], f.a[1:])
            self.assertEqual([h.da[i][j] for i in (1, 2, 3) for j in (1, 2, 3)],
                             [f.da[i][j] for i in (1, 2, 3) for j in (1, 2, 3)])
            tb = sf.w.add(sf.belinfante_linear(h.da), sf.w.times(-1, sf.belinfante_linear(f.da)))
            self.assertEqual(tb, sf.tensor(2, lambda m, n: 2*PC*f2 if m == n != 0 else 0), law)
            xu = sf.upper(x)
            tc = sf.w.add(sf.canonical(h)[0], sf.w.times(-1, sf.canonical(f)[0]))
            self.assertEqual(tc, sf.tensor(2, lambda m, n: -KAPPA*xu[m][0]*f2 if n == 0 else 0), law)
            for n in (X3, Y3, Z3):
                self.assertEqual(couple(h, n), couple(f, n))
            self.assertEqual(spin_density(h), spin_density(f))
            skew = lambda t: sf.tensor(2, lambda m, n: t[m][n] - t[n][m])
            e_y = xu[0][2]
            self.assertEqual(skew(sf.canonical(h)[0])[2][0] - skew(sf.canonical(f)[0])[2][0],
                             -KAPPA*xu[2][0]*f2)
            self.assertEqual(e_y != 0, law != "PEC", law)

    def test_w1_same_u_rotated_lift(self):
        e0, e1 = DELTA, DELTA/2
        s1, s2 = g.w1(e0, e1)
        same_u(self, s1, s2, P)
        self.assertEqual(g.dot(s1["R"], s1["R"]), g.dot(s2["R"], s2["R"]))
        # Difference is a pure potential change dΛ, Λ = -α t_p ε(t)(x²/2 - y).
        lam_gauge = (e0 + e1*g.T)*(g.X*g.X*Q(1, 2) - g.Y)*(-ALPHA*TP)
        a1, a2 = g.potential(s1), g.potential(s2)
        self.assertEqual(tuple(p - q for p, q in zip(a2, a1)),
                         (lam_gauge.d(0), lam_gauge.d(1), lam_gauge.d(2), lam_gauge.d(3)))
        # First pair is orthogonal; the second admits no orthogonal pair near P.
        lam1, db1 = s1["pair"]
        self.assertEqual(g.dot(g.grad(lam1), db1), g.ZERO)
        x = P[1]
        lam2, db2 = g.w1_second_pair(e0, x)
        R2 = tuple(r.at(P) for r in s2["R"])
        self.assertEqual(tuple(lam2*b for b in db2), R2)
        dl2 = (e0*x, 0, 0)
        cross = sum(p*q for p, q in zip(dl2, db2))
        self.assertNotEqual(cross, 0)
        ratio = cross/(lam2*sum(b*b for b in db2))
        self.assertEqual(ratio, 4*x*x/(x*x+1)**2)
        self.assertNotEqual(8*x*(1-x*x)/(x*x+1)**3, 0)   # d ratio/dx along a β′ level (x-component 1)
        # Observables at P.
        f1, f2 = g.field_at(s1, P), g.field_at(s2, P)
        self.assertEqual(sf.A_low(f1), sf.A_low(f2))
        tb1, tb2 = sf.belinfante_linear(f1.da), sf.belinfante_linear(f2.da)
        self.assertNotEqual(tb1[1][0], tb2[1][0])          # face power, x-face
        self.assertNotEqual(tb1[2][0], tb2[2][0])          # face power, y-face
        self.assertEqual(tb2[1][0]-tb1[1][0], 2*PC*ALPHA*TP*e1*x)
        self.assertNotEqual(couple(f1, Z3), couple(f2, Z3))
        self.assertNotEqual(spin_density(f1), spin_density(f2))
        tc1, tc2 = sf.canonical(f1)[0], sf.canonical(f2)[0]
        self.assertNotEqual([tc1[i][j] for i in range(4) for j in (1, 2, 3)],
                            [tc2[i][j] for i in range(4) for j in (1, 2, 3)])
        sk = lambda t: [t[i][j] - t[j][i] for i in (1, 2, 3) for j in (1, 2, 3)]
        self.assertNotEqual(sk(tc1), sk(tc2))           # spatial skew part differs at same U
        # The gauge-invariant field current κM is identical.
        self.assertEqual(sf.w.wave(sf.M, sf.A_low(f1)), sf.w.wave(sf.M, sf.A_low(f2)))

    def test_w2_same_u_load_trade(self):
        c0, c1 = DELTA, DELTA/2
        s1, s2 = g.w2(c0, c1)
        same_u(self, s1, s2, P)
        for s in (s1, s2):
            lam, db = s["pair"]
            self.assertEqual(g.dot(g.grad(lam), db), g.ZERO)   # orthogonal pairs, both
            self.assertEqual(tuple(lam*b for b in db), s["R"])
        self.assertEqual(s1["L"], (g.ZERO,)*3)
        self.assertNotEqual(s2["L"], (g.ZERO,)*3)
        f1, f2 = g.field_at(s1, P), g.field_at(s2, P)
        self.assertEqual(sf.A_low(f1), sf.A_low(f2))
        tb1, tb2 = sf.belinfante_linear(f1.da), sf.belinfante_linear(f2.da)
        self.assertEqual(tb2[2][0]-tb1[2][0], -2*PC*ALPHA*TP*c1)   # face power, y-face
        self.assertEqual(tb2[1][0], tb1[1][0])                      # x-face power unchanged
        self.assertEqual([tb1[i][j] for i in (1, 2, 3) for j in (1, 2, 3) if i != j],
                         [tb2[i][j] for i in (1, 2, 3) for j in (1, 2, 3) if i != j])
        self.assertNotEqual(couple(f1, X3), couple(f2, X3))
        self.assertNotEqual(couple(f1, Z3), couple(f2, Z3))
        self.assertEqual(spin_density(f1), spin_density(f2))      # e ∥ δa here
        tc1, tc2 = sf.canonical(f1)[0], sf.canonical(f2)[0]
        self.assertNotEqual([tc1[i][j] for i in range(4) for j in (1, 2, 3)],
                            [tc2[i][j] for i in range(4) for j in (1, 2, 3)])
        self.assertEqual(sf.w.wave(sf.M, sf.A_low(f1)), sf.w.wave(sf.M, sf.A_low(f2)))

    def test_face_state_same_u_to_first_order(self):
        # The TE void-face state of AMT-JOINT: shift R → R - c(t) dy (orthogonal
        # pair kept) and restore q with a curl-free L built to first order at the
        # face point. Then compare the void-face observables.
        c0, c1 = DELTA, DELTA/3
        for law, waves in law_states().items():
            f = sf.field(waves, Y3)
            k = ALPHA*TP
            h = sf.gauge(f, (0, 0, k*c0, 0),
                         sf.tensor(2, lambda m, n: k*c1 if {m, n} == {0, 2} else 0),
                         sf.tensor(3, lambda m, n, r: 0))
            self.assertEqual(sf.A_low(h), sf.A_low(f))

            def r2(fl):
                R = [-fl.a[i]/k for i in (1, 2, 3)]
                dR = [[-fl.da[i][mu]/k for mu in range(4)] for i in (1, 2, 3)]
                return sum(x*x for x in R), [2*sum(R[i]*dR[i][mu] for i in range(3)) for mu in range(4)]

            (v0, d0), (v1, d1) = r2(f), r2(h)
            need = (v0 - v1)/ALPHA                       # |L|² that restores q
            dneed = [(a - b)/ALPHA for a, b in zip(d0, d1)]
            self.assertEqual(need, 685*DELTA**2)         # = (2c₀λ - c₀²)/α at λ = 3δ
            grad = (3*DELTA, 0, 26*DELTA)                # rational: 3² + 26² = 685
            g2 = sum(x*x for x in grad)
            self.assertEqual(g2, need)
            df = dneed[1:]
            fg = sum(a*b for a, b in zip(df, grad))
            hess = [[(df[i]*grad[j] + grad[i]*df[j])/(2*g2) - fg*grad[i]*grad[j]/(2*g2*g2)
                     for j in range(3)] for i in range(3)]
            dt_grad = [dneed[0]*x/(2*g2) for x in grad]
            self.assertEqual(hess, [list(r) for r in zip(*hess)])            # curl-free L
            for kk in range(3):                                              # eikonal, ∂_x..∂_z
                self.assertEqual(2*sum(grad[j]*hess[j][kk] for j in range(3)), df[kk])
            self.assertEqual(2*sum(a*b for a, b in zip(grad, dt_grad)), dneed[0])   # ∂_t
            # Void face x = 0: the S_a couple and the canonical face power move;
            # the improved current's face fluxes do not, under this witness.
            self.assertNotEqual(couple(h, X3), couple(f, X3), law)
            tc_f, tc_h = sf.canonical(f)[0], sf.canonical(h)[0]
            self.assertEqual(tc_h[1][0] - tc_f[1][0], -KAPPA*sf.upper(sf.A_low(f))[1][2]*k*c1, law)
            self.assertEqual(tc_h[1][0] != tc_f[1][0], law != "A-traction-free", law)
            self.assertEqual(sf.belinfante_linear(h.da)[1], sf.belinfante_linear(f.da)[1], law)


if __name__ == "__main__":
    unittest.main(verbosity=2)
