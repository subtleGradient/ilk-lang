"""Exact checks for AMT-SPIN-FLUX.md. Standard library only, no tolerance."""
from fractions import Fraction as Q
from hashlib import sha1
from pathlib import Path
import unittest

import amt_channels as a
import amt_joint_current as jc
import amt_spin_flux as sf
import amt_wave_current as w
from amt_channels_check import PINS

M, PC, ALPHA, KAPPA, ELL, TP = sf.M, sf.PC, sf.ALPHA, sf.KAPPA, sf.ELL, sf.TP
R4 = sf.R4
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
N2, P2 = (Q(2, 3), Q(1, 3), Q(2, 3)), (Q(1, 3), Q(2, 3), Q(-2, 3))
COS, SIN = Q(4, 5), Q(3, 5)
DELTA = Q(1, 1000)
E_IN = DELTA*ALPHA
ZT = 1

PP = "AsymmetricTensor/Asymmetric Tensor Preprint.tex"
L6 = "AsymmetricTensor/Asymmetric Tensor v6.1.lean"
FC = "AsymmetricTensor/FieldCalculus.lean"
LINES = {
    (PP, 275): r"P_c (4\pi l_p^2) = \frac{c^4}{G}",
    (PP, 511): "transferring macroscopic deviatoric shear into the internal spin",
    (PP, 669): "action is extracted via the Lorentzian trace contraction",
    (PP, 701): r"$-\frac{1}{4}A_{\mu\nu}A^{\mu\nu} = \frac{1}{2}(E^2 - B^2)$ recovers the Maxwell Lagrangian",
    (PP, 991): r"J^\mu = \frac{\partial \mathcal{L}_{metric}}{\partial (\partial_\mu \hat{U}_{\alpha\beta})}",
    (PP, 997): "the Lie derivative yields zero gradient",
    (PP, 1004): "internal Clebsch spin tensor",
    (PP, 1008): "the internal spin divergence balances the antisymmetric shear torque",
    (PP, 1798): r"T^\lambda_{\mu\nu} = \nabla^\lambda A_{\mu\nu}",
    (PP, 1805): r"s^\lambda_{\mu\nu} = \frac{c^4}{8\pi G} T^\lambda_{\mu\nu}",
    (PP, 1813): r"T^\lambda_{\mu\nu}(r) = T^\lambda_{0,\mu\nu} e^{-r/r_c}",
    (L6, 1331): "dyn_state.conservation x",
    (L6, 2398): "noether_current_density dL_dU_grad L_xi_U xi_mu L_metric = - xi_mu * L_metric",
    (L6, 2421): "(h_spin_balance : div_L + div_Sigma = rot_residual)",
    (L6, 4614): "(c^4 / (8 * Real.pi * G)) * T_torsion x lam μ ν",
    (FC, 1149): "(h_spin_balance : div_L + div_Sigma = rot_residual)",
}


def face_waves(R, l0=(DELTA, 2*DELTA), tails=((Q(3, 1000), Q(5, 1000)), (Q(-2, 1000), Q(7, 1000)))):
    """Incident and reflected TE right movers along (±cos, 0, sin), pol ŷ, with
    e = Eŷ and Rŷ at the face point (e = -(α/c) f′ pol for a right mover)."""
    return [((COS, 0, SIN), 1, (l0[0], -E_IN/ALPHA, *tails[0])),
            ((-COS, 0, SIN), 1, (l0[1], -R/ALPHA, *tails[1]))]


def counter_waves():
    return [(X, 1, w.scale(DELTA, (1, 2, 2, 3))), (X, -1, w.scale(DELTA, (1, 3, 6, -4)))]


def law_states():
    out = {}
    for law in ("A-traction-free", "no-slip", "PEC"):
        R = jc.te_face(law, E_IN, COS, SIN, ZT, linear=True)["R"]
        out[law] = face_waves(R)
    return out


def derivs(f, maker):
    return [maker(sf.shift(f, r)) for r in R4]


def r_squared(f):
    """|R|² and ∂_y|R|² at the point, R = -a/(α t_p): the q-relevant Clebsch speed."""
    k = ALPHA*TP
    R = [-f.a[i]/k for i in (1, 2, 3)]
    dR = [-f.da[i][2]/k for i in (1, 2, 3)]
    return sum(x*x for x in R), 2*sum(a*b for a, b in zip(R, dR))


def skew(t):
    return sf.tensor(2, lambda m, n: t[m][n] - t[n][m])


class SpinFluxAudit(unittest.TestCase):
    def test_sources(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in PINS.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)
        for (path, line), text in LINES.items():
            lines = (root / path).read_text(encoding="utf-8").splitlines()
            self.assertIn(text, lines[line-1], (path, line))

    def test_potential_jets(self):
        # The Clebsch 4-potential reproduces the audited jets and face states.
        for n, pol in ((X, Y), (N2, P2)):
            right, left = w.scale(DELTA, (1, 2, 2)), w.scale(DELTA, (1, 3, 6))
            f = sf.field([(n, 1, (*right, 0)), (n, -1, (*left, 0))], pol)
            z, dz = w.plane(M, n, pol, right, left)
            x, dx = w.jets(M, z, dz)
            self.assertEqual(sf.A_low(f), x)
            self.assertEqual(tuple(sf.dA_low(f, r) for r in R4), dx)
        for law, waves in law_states().items():
            f = sf.field(waves, Y)
            R = jc.te_face(law, E_IN, COS, SIN, ZT, linear=True)["R"]
            self.assertEqual(sf.A_low(f), jc.te_plane(E_IN, R, COS, SIN), law)
        for waves in list(law_states().values()) + [counter_waves()]:
            f = sf.field(waves, Y)
            dx = [sf.dA_low(f, r) for r in R4]
            self.assertEqual(sf.div([sf.upper(d) for d in dx]), (0, 0, 0, 0))
            self.assertEqual(set(w.cyclic(dx)), {0})
            self.assertEqual(sf.box(f), sf.tensor(2, lambda m, n: 0))

    def test_formal_identities_are_not_charges(self):
        # PP 6.1's action U:U has no derivatives: its canonical current is -η L
        # (L6 2398), symmetric, so it carries no torque and needs no spin.
        f = sf.field(law_states()["no-slip"], Y)
        x = sf.A_low(f)
        u = w.add(a.ETA, x)
        lag = a.contract(u, u)
        noether = w.times(-lag, a.ETA)
        self.assertEqual(skew(noether), sf.tensor(2, lambda m, n: 0))
        self.assertEqual(skew(w.times(PC, w.raise2(w.add(u, w.times(-1, a.ETA))))),
                         w.times(2*PC, w.raise2(x)))
        self.assertNotEqual(x, sf.tensor(2, lambda m, n: 0))
        # One bulk identity, many spin currents: S_a and S_a + ∂Y both satisfy
        # ∂S = -2P_c A, with different densities and moving-face fluxes.
        sa = sf.potential_spin(f.a)
        div_sa = sf.div(derivs(f, lambda g: sf.potential_spin(g.a)))
        self.assertEqual(div_sa, w.times(-2*PC, w.raise2(x)))
        ys = sf.tensor(3, lambda l, p, q: sum(sf.y_spin(sf.shift(f, r).da)[r][l][p][q] for r in R4))
        # ∂_λ ∂_ρ Y^{ρλαβ} = 0 identically (third-order jets).
        dys = sf.tensor(2, lambda p, q: sum(
            sf.y_spin(sf.tensor(2, lambda m, n: f.ddda[m][n][r][l]))[r][l][p][q]
            for r in R4 for l in R4))
        self.assertEqual(dys, sf.tensor(2, lambda p, q: 0))
        self.assertEqual(tuple(sa[0][i][j] for i in (1, 2, 3) for j in (1, 2, 3)), (0,)*9)
        self.assertNotEqual(tuple(ys[0][i][j] for i in (1, 2, 3) for j in (1, 2, 3)), (0,)*9)
        both = sf.tensor(3, lambda l, p, q: sa[l][p][q] + ys[l][p][q])
        rot = lambda s, t: sf.spatial(sf.flux(X, s, t))
        for s in (0, Q(1, 3), -Q(1, 2)):
            self.assertEqual(rot(s, sa), rot(0, sa))      # no rotational density: speed-blind
        self.assertNotEqual(rot(Q(1, 3), both), rot(Q(1, 3), sa))
        self.assertNotEqual(rot(Q(1, 3), both), rot(0, both))
        self.assertNotEqual(sf.flux(X, Q(1, 3), sa), sf.flux(X, 0, sa))   # boost block has density

    def test_pp_spin_tensor(self):
        # PP 12.4 / L6 4613: s = (c⁴/8πG)∇A = (P_c ℓ²/2)∇A is conserved on its
        # own for free waves (both transport readings); the torque is not.
        self.assertEqual(2*PC/sf.CHI_PP, 4/ELL**2)
        for waves in list(law_states().values()) + [counter_waves()]:
            f = sf.field(waves, Y)
            x = sf.A_low(f)
            spin_div = sf.tensor(2, lambda m, n: sf.CHI_PP*sf.box(f)[m][n])
            alt = sf.tensor(2, lambda l, n: sf.CHI_PP*a.ETA[l][l]*sum(
                sf.upper(sf.ddA_low(f, l, r))[r][n] for r in R4))
            zero = sf.tensor(2, lambda m, n: 0)
            self.assertEqual((spin_div, alt), (zero, zero))
            self.assertNotEqual(w.times(-2*PC, w.raise2(x)), zero)
        # Balance χ□A = -2P_c A for A ∝ exp i(k·x - ωt) (□ → ω² - k²) forces
        # ω² = k² - 4/ℓ² (tachyonic); the opposite sign gives a Planck gap.
        for k2 in (0, Q(1, 100), 1, 100):
            for sign, omega2 in ((1, k2 - 4/ELL**2), (-1, k2 + 4/ELL**2)):
                self.assertEqual(sf.CHI_PP*(omega2-k2), -sign*2*PC)
                self.assertNotEqual(omega2, k2)

    def test_potential_spin_at_the_void_face(self):
        for law, waves in law_states().items():
            f = sf.field(waves, Y)
            x = sf.A_low(f)
            self.assertEqual(sf.div(derivs(f, lambda g: sf.potential_spin(g.a))),
                             w.times(-2*PC, w.raise2(x)))
            b_n = w.eb(x)[1][0]
            # Tangential curl of a on the face x = 0 is A_yz = -b_n: a nonzero
            # b_n means no representation makes the face couple vanish.
            self.assertEqual(f.da[3][2]-f.da[2][3], x[2][3])
            self.assertEqual(x[2][3], -b_n)
            self.assertEqual(b_n == 0, law == "PEC", law)
            couple = sf.spatial(sf.flux(X, 0, sf.potential_spin(f.a)))
            self.assertNotEqual(couple, sf.spatial(sf.tensor(2, lambda m, n: 0)))
            moved = sf.remap_lambda(f, waves, 1)
            self.assertEqual(sf.A_low(moved), x)
            moved_couple = sf.spatial(sf.flux(X, 0, sf.potential_spin(moved.a)))
            self.assertEqual(moved_couple != couple, law != "PEC", law)

    def test_belinfante_improvement_is_not_a_function_of_a(self):
        # Same-A remaps: they change |R|, hence q (AMT-TOPOLOGY). Same-U and
        # same-state witnesses are in amt_spin_flux_gauge_check.
        for law, waves in law_states().items():
            f = sf.field(waves, Y)
            tb = sf.belinfante_linear(f.da)
            self.assertEqual(tb, sf.tensor(2, lambda m, n: tb[n][m]))
            self.assertEqual(sf.div(derivs(f, lambda g: sf.belinfante_linear(g.da))), (0, 0, 0, 0))
            for moved in (sf.remap_lambda(f, waves, 1), sf.remap_lambda(f, waves, -3)):
                self.assertEqual(sf.A_low(moved), sf.A_low(f))
                self.assertNotEqual(r_squared(moved), r_squared(f))      # q moves: not same U
                self.assertEqual(sf.div(derivs(moved, lambda g: sf.belinfante_linear(g.da))),
                                 (0, 0, 0, 0))
                tm = sf.belinfante_linear(moved.da)
                self.assertEqual(tm, sf.tensor(2, lambda m, n: tm[n][m]))
                self.assertNotEqual(tm[0][0], tb[0][0], law)   # first-order energy density
                self.assertNotEqual(tm[1][0], tb[1][0], law)   # face power
                self.assertNotEqual(tm[1][3], tb[1][3], law)   # tangential (z) traction
                self.assertEqual(tm[1][2], tb[1][2], law)      # y traction: χ has no y-dependence here
            # Symplectic shear (λ + c₂β, β): only the trace part moves, by K = 2P_c α t_p c₂.
            sheared = sf.shear_beta(f, Y, Q(1, 7))
            self.assertEqual(r_squared(sheared)[0], r_squared(f)[0])      # equal at β = 0 ...
            self.assertNotEqual(r_squared(sheared)[1], r_squared(f)[1])   # ... not nearby
            k = 2*PC*ALPHA*TP*Q(1, 7)
            expect = {0: -k, 1: k, 2: 0, 3: k}
            self.assertEqual(w.add(sf.belinfante_linear(sheared.da), w.times(-1, tb)),
                             sf.tensor(2, lambda m, n: expect[m] if m == n else 0))
        # The dual-potential superpotential deletes P_c A instead (no skew left).
        waves = counter_waves()
        f = sf.field(waves, Y)
        (n0, s0, p), (n1, s1, g) = waves
        dual = sf.field([(n0, s0, tuple(-x for x in p)), (n1, s1, g)], a.wedge(X, Y))
        e, b = w.eb(sf.A_low(f))
        self.assertEqual(sf.A_low(dual), w.from_eb(b, w.scale(-1, e)))
        lin = sf.linear(sf.A_low(f))
        hits = [s for s in (1, -1) if sf.dual_superpotential(dual, s) == lin]
        self.assertEqual(len(hits), 1)

    def test_canonical_noether_pair(self):
        crossed = sf.add_fields(sf.field(law_states()["no-slip"], Y),
                                sf.field([(X, 1, w.scale(DELTA, (2, -1, 3, 1)))], Z))
        cases = [(k, sf.field(v, Y), v) for k, v in law_states().items()]
        cases += [("counter", sf.field(counter_waves(), Y), counter_waves()), ("crossed", crossed, None)]
        skews = {}
        for name, f, waves in cases:
            x = sf.A_low(f)
            xu = w.raise2(x)
            dx = [sf.dA_low(f, r) for r in R4]
            self.assertEqual(sf.div([sf.upper(d) for d in dx]), (0, 0, 0, 0), name)
            versions = [f]
            if waves is not None:
                versions.append(sf.remap_lambda(f, waves, 1))
            versions.append(sf.shear_beta(f, Y, 1))
            seen = []
            for g in versions:
                self.assertEqual(sf.A_low(g), x, name)
                tc, sc = sf.canonical(g)
                dts = [sf.canonical_derivative(g, r) for r in R4]
                # Spin balance, conservation, and the Belinfante identity are exact.
                self.assertEqual(sf.div([d[1] for d in dts]), w.times(-1, skew(tc)), name)
                self.assertEqual(sf.div([d[0] for d in dts]), (0, 0, 0, 0), name)
                gu = sf.up(g.a)
                sup = sf.tensor(2, lambda m, n: KAPPA*sum(
                    xu[m][al]*a.ETA[n][n]*g.da[n][al] for al in R4))
                self.assertEqual(w.add(tc, w.times(-1, w.wave(M, x))), sup, name)
                e = tuple(xu[0][i] for i in (1, 2, 3))
                self.assertEqual(tuple(sc[0][i][j] for i in (1, 2, 3) for j in (1, 2, 3)),
                                 tuple(KAPPA*(e[i]*gu[j+1]-e[j]*gu[i+1])
                                       for i in range(3) for j in range(3)), name)
                seen.append((tc, sc))
            # The skew/spin split moves between same-A remaps; κM does not.
            self.assertTrue(any(v != seen[0] for v in seen[1:]), name)
            skews[name] = [skew(t) != sf.tensor(2, lambda m, n: 0) for t, _ in seen]
        # One linear polarization in the temporal Clebsch pair: T_c is symmetric.
        # A same-A remap, or two polarizations, makes it skew. Same-U and same-state
        # versions of this are in amt_spin_flux_gauge_check.
        for name in ("A-traction-free", "no-slip", "PEC", "counter"):
            self.assertFalse(skews[name][0], name)
        self.assertTrue(all(skews[name][1] for name in ("A-traction-free", "no-slip")))
        self.assertTrue(skews["crossed"][0])
        # At the PEC void face the improved (JC-1) fluxes are the AMT-JOINT ones.
        f = sf.field(law_states()["PEC"], Y)
        jm = w.wave(M, sf.A_low(f))
        self.assertEqual((jm[1][0], jm[1][2], jm[1][3], jm[1][1]),
                         (0, 0, 0, 2*KAPPA*COS**2*E_IN**2))
        tc, sc = sf.canonical(f)
        tm, sm = sf.canonical(sf.remap_lambda(f, law_states()["PEC"], 1))
        self.assertNotEqual((tc[1], sf.flux(X, 0, sc)), (tm[1], sf.flux(X, 0, sm)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
