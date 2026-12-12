"""Exact checks for AMT-TOPOLOGY.md. Standard library only, no tolerance."""
from fractions import Fraction as Q
from hashlib import sha1
from pathlib import Path
import unittest

import amt_channels as a
import amt_topology as t
from amt_channels_check import PINS, boost, determinant
from amt_topology import G, X, Y, Z, GAUSS

M = a.Medium(c=3, rho=2, alpha=Q(1, 137), tp=2)
C, ALPHA, TP = M.c, M.alpha, M.tp
D = Q(1, 1000)
ZERO = (0, 0, 0)

PP = "AsymmetricTensor/Asymmetric Tensor Preprint.tex"
CM = "Cavitation Mechanics/Cavitation Mechanics.tex"
LINES = {
    (PP, 101): "In order to capture the dynamics of topological defects and rotational shear",
    (PP, 105): r"\mathbf{v}(\mathbf{x}, t) = dh + \mathbf{v}_{\perp} + \lambda_\Omega d\beta_\Omega",
    (PP, 112): r"\boldsymbol{\Omega} &= d\lambda_\Omega \wedge d\beta_\Omega",
    (PP, 151): r"|\lambda_\Omega d\beta_\Omega|^2",
    (PP, 518): "The metric cavitates, generating a phase defect.",
    (PP, 575): "the incompatibility dissolves",
    (PP, 729): "In an unperturbed vacuum, the Clebsch vorticity is zero",
    (PP, 731): "The generation of discrete mass corresponds to the formation of a rotational Clebsch vortex.",
    (PP, 1024): r"\lambda_\Omega^g = \lambda_\Omega, \qquad \beta_\Omega^g = \beta_\Omega",
    (PP, 1534): "Charge polarity operates as the topological winding number of this boundary.",
    (PP, 2307): r"are defined on the subcritical domain $\alpha_s \in (0, 1]$",
    (CM, 809): "unit Clebsch spinor director",
}

# Rest jets (v0, L, V, λ, dλ, dβ) at a point: every channel loaded, rest, Ω-only.
JETS = [
    a.Fields(D, (D, 0, 0), t.scale(D, (1, 2, 3)), D, t.scale(D, (2, -1, 1)), (1, 3, 1)),
    a.Fields(0, ZERO, t.scale(D, (0, -2, 1)), 3*D, (0, 0, 5), (2, 0, 1)),
    a.Fields(0, ZERO, ZERO, 0, (7, 0, 0), (0, 1, 0)),          # q = 1, Ω_xy ≠ 0, R = 0
    a.Fields(0, ZERO, ZERO, 0, ZERO, ZERO),
]
PATH = [Q(0), Q(1, 7), Q(1, 2), Q(9, 10), Q(1)]


def lab(u, h):
    return a.transform(a.transform(a.ETA, boost(h)), u)


def zero_field(v):
    return all(x == 0 for x in v)


class TopologyAudit(unittest.TestCase):
    def test_sources(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in PINS.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)
        for (path, line), text in LINES.items():
            lines = (root / path).read_text(encoding="utf-8").splitlines()
            self.assertIn(text, lines[line-1], (path, line))

    def test_tensor_target_contracts(self):
        # The field-level path (loads × s) induces S(u, q_s) + sA on the tensor,
        # stays admissible, never lowers q, and ends at η, in any rest frame.
        for f in JETS:
            z = a.forward(M, f)
            u = a.lower(M, z)
            for s in PATH:
                zs = a.forward(M, t.contract_fields(f, s))
                self.assertEqual(zs, t.contract_rest(z, s))
                self.assertEqual(1 - zs.q, s*s*(1 - z.q))
                self.assertGreaterEqual(zs.q, z.q)
                us = a.lower(M, zs)                     # raises outside the domain
                skew = a.matrix(lambda i, j: (us[i][j] - us[j][i])/2)
                full = a.matrix(lambda i, j: (u[i][j] - u[j][i])/2)
                self.assertEqual(skew, a.matrix(lambda i, j: s*full[i][j]))
                self.assertLess(determinant(us), 0)     # never meets det U = 0
                for h in ((Q(1, 3), 0, 0), (Q(1, 4), -Q(1, 6), Q(1, 3))):
                    self.assertEqual(a.reconstruct(M, a.transform(boost(h), lab(us, h))), zs)
            self.assertEqual(a.lower(M, t.contract_rest(z, 0)), a.ETA)
            self.assertEqual(a.lower(M, t.contract_rest(z, 1)), u)
        # On the q = 1 stratum u is invisible: Ω in the xy plane is unchanged by a
        # z boost, so two rest frames give one tensor and one path.
        z = a.forward(M, JETS[2])
        self.assertEqual(z.q, 1)
        for s in PATH:
            us = a.lower(M, t.contract_rest(z, s))
            self.assertEqual(lab(us, (0, 0, Q(1, 3))), us)
        # Continuity there: the u-dependent part of S(u, q_s) has coefficient
        # 1/q_s - q_s ≤ 2 s²(1-q)/q, uniformly small as q -> 1.
        for q in (Q(1, 2), Q(9, 10), Q(999, 1000)):
            for s in PATH:
                qs = 1 - s*s*(1 - q)
                self.assertLessEqual(1/qs - qs, 2*s*s*(1 - q)/q)

    def test_gauge_of_the_lift(self):
        # Infinitesimal: L_X(λ dβ) = 0 iff X = f(β)∂_β - λ f′(β)∂_λ.
        lam, beta = X, Y
        for f in (G.of(1), beta, 3 + beta - 2*beta*beta*beta):
            xl, xb = -lam*f.d(1), f
            self.assertEqual(t.liouville_drift(xl, xb), (G(), G()))
            self.assertEqual(t.area_drift(xl, xb), G())
        c4, c2 = Q(1, 3), Q(2, 5)
        # Generators of (λ, β + 2c₄λ) and (λ + c₂β, β): area-preserving, but
        # R moves by d(c₄λ²) and d(c₂β²/2).
        for (xl, xb), drift in (((G(), 2*c4*lam), (2*c4*lam, G())),
                                ((c2*beta, G()), (G(), c2*beta))):
            self.assertEqual(t.area_drift(xl, xb), G())
            self.assertEqual(t.liouville_drift(xl, xb), drift)
        # Finite reparametrization g(β) = β + β³ preserves R, Ω and hence q.
        f = JETS[0]
        b0 = Q(1, 2)
        g1, g2 = 1 + 3*b0**2, 6*b0
        l2, dl2, db2 = t.reparam(f.lam, f.dl, f.db, g1, g2)
        self.assertEqual(t.scale(l2, db2), t.scale(f.lam, f.db))
        self.assertEqual(a.wedge(dl2, db2), a.wedge(f.dl, f.db))
        self.assertEqual(a.forward(M, f._replace(lam=l2, dl=dl2, db=db2)), a.forward(M, f))
        # AMT-SPIN-FLUX's Ω-only remaps keep A but move q, with or without
        # compensating the longitudinal channel to keep v = L + V + R.
        z = a.forward(M, f)
        shear = lambda beta0: f._replace(lam=f.lam + c2*beta0, dl=t.plus(f.dl, t.scale(c2, f.db)))
        with self.assertRaisesRegex(ValueError, "subcritical"):
            a.forward(M, shear(b0))                               # same Ω, q < 0: out of the domain
        for new in (f._replace(db=t.plus(f.db, t.scale(2*c4, f.dl))), shear(D)):
            zn = a.forward(M, new)
            self.assertEqual(zn.omega, z.omega)
            self.assertNotEqual(zn.q, z.q)
            shift = tuple(x - y for x, y in zip(t.scale(new.lam, new.db), t.scale(f.lam, f.db)))
            kept = new._replace(longitudinal=tuple(x - y for x, y in zip(f.longitudinal, shift)))
            zk = a.forward(M, kept)
            self.assertEqual(zk.omega, z.omega)
            self.assertNotEqual(zk.q, z.q)
        # PP 1024's U(1) moves only between dh and bare slip: the dressed split is fixed.
        k, dh, bare, chi = (1, 2, 0), (D, 0, D), (0, D, 3*D), Q(5, 1000)
        self.assertEqual(a.split_mode(k, dh, bare),
                         a.split_mode(k, t.plus(dh, t.scale(chi, k)), t.plus(bare, t.scale(-chi, k))))

    def test_single_pair_forbids_helicity(self):
        # R·b = λ∇β·(∇λ×∇β) vanishes identically: Ω-helicity density is zero.
        pairs = [(D*GAUSS, Z), (D*X*GAUSS, Y + Z*Z), (D*(1 + X*Y)*GAUSS, X - 2*Z + Y*Z)]
        for lam, beta in pairs:
            R, b = t.clebsch(lam, beta)
            self.assertEqual(t.curl(R), b)
            self.assertEqual(t.div(b), G())
            self.assertEqual(t.dot(R, b), G())
            chi = X*Y*GAUSS                                       # a decaying gauge
            self.assertEqual(t.helicity(t.plus(R, t.grad(chi)), b), 0)
        # A tensor-admissible Ω with nonzero helicity: no single global pair lifts it.
        pot = t.times(D*GAUSS, (-Y, X, G.of(1)))
        b = t.curl(pot)
        self.assertEqual(b, t.times(D*GAUSS, (Z*X - Y, Z*Y + X, 2 - X*X - Y*Y)))
        self.assertEqual(t.div(b), G())
        self.assertEqual(t.dot(pot, b), 2*D*D*GAUSS*GAUSS)
        self.assertEqual(t.helicity(pot, b), 2*D*D)               # × π^(3/2)
        self.assertEqual(t.helicity(t.plus(pot, t.grad(Z*X*X*GAUSS)), b), 2*D*D)
        # Same state, budget obstruction: through the disk z = 0, s < ρ, the flux
        # is 2πD ρ² e^(-ρ²/2) since d/ds[s² e^(-s²/2)] = s(2 - s²) e^(-s²/2); a
        # lift would need ∮R ≠ 0 on its rim, impossible where q = 1 (R = 0).
        s2 = X*X*GAUSS
        self.assertEqual(s2.d(0), X*(2 - X*X)*GAUSS)
        self.assertEqual(b[2], D*(2 - X*X - Y*Y)*GAUSS)
        u = a.lower(M, a.Channels(1, ZERO, (D, D, D)))           # pointwise admissible at q = 1
        self.assertEqual(-u[0][0], 1)

    def test_faraday_leaves_the_lift(self):
        # Clebsch Ω (λ = D g, β = z) and a divergence-free slip with ∫V·b ≠ 0.
        eps = 3*D
        R, b = t.clebsch(D*GAUSS, Z)
        V = t.times(eps*GAUSS, (-Y, X, G.of(0)))
        self.assertEqual(t.div(V), G())
        self.assertEqual(t.dot(R, b), G())
        # Faraday (dA = 0): t_p ∂_t Ω = dV. Potential R + (τ/t_p)V; helicity
        # H(τ) = (τ/t_p)[∫R·curlV + ∫V·b] + (τ/t_p)²∫V·curlV.
        cv = t.curl(V)
        first = (t.helicity(R, cv), t.helicity(V, b))
        self.assertEqual(first, (D*eps, D*eps))                   # × π^(3/2), m = 2
        self.assertEqual(t.helicity(V, cv), 0)
        # dH/dt at τ = 0 is 2 D ε π^(3/2)/t_p ≠ 0: the lift fails at once.
        self.assertNotEqual(sum(first)/TP, 0)
        # At first order the advanced field is exactly the helical counterexample.
        tau = D/eps
        bh = t.curl(t.times(D*GAUSS, (-Y, X, G.of(1))))
        self.assertEqual(t.plus(b, t.times(tau, cv)), bh)
        # Initial data are pointwise admissible: sup |R|² ≤ D², sup |V|² ≤ ε²/e.
        self.assertLess((D**2 + eps**2)/(ALPHA*C**2), 1)

    def test_contraction_of_localized_state(self):
        # Field-level path on a Gaussian Clebsch state with slip: constraints,
        # liftability and support survive; the ledger density scales by s².
        lam, beta = D*X*GAUSS, Y + Z*Z
        V = t.times(D*GAUSS, (-Y, X, G.of(0)))
        R, b = t.clebsch(lam, beta)
        load = (t.dot(V, V) + t.dot(R, R))*Q(1, ALPHA*C**2)
        for s in PATH:
            Rs, bs = t.clebsch(s*lam, beta)
            Vs = t.times(s, V)
            self.assertEqual((Rs, bs), (t.times(s, R), t.times(s, b)))
            self.assertEqual(t.div(Vs), G())
            self.assertEqual(t.dot(Rs, bs), G())
            self.assertEqual((t.dot(Vs, Vs) + t.dot(Rs, Rs))*Q(1, ALPHA*C**2), s*s*load)
        # The radius rewrite's |Dλ| > 0 (L6 h_orth) fails for any decaying λ: it
        # has a critical point, here at (±1, 0, 0).
        for p in ((1, 0, 0), (-1, 0, 0)):
            self.assertTrue(zero_field([g.poly(p) for g in t.grad(lam)]))

    def test_slip_winding_pair_creation(self):
        # PP 1534 names the U_0i ∝ V direction's winding as charge. A smooth
        # divergence-free family creates a ± pair of zeros at ε = 0 (fold).
        for eps, zeros in ((Q(-1, 9), []), (Q(1, 9), [(Q(1, 3), 0, 0), (Q(-1, 3), 0, 0)])):
            V = (X*X - eps, Y, -Z - 2*X*Z)
            self.assertEqual(t.div(V), G())
            for p in zeros:
                self.assertTrue(zero_field([v.poly(p) for v in V]))
            if eps < 0:
                self.assertGreater(-eps, 0)                       # x² - ε ≥ -ε > 0: no zeros at all
            idx = [determinant([[v.d(j).poly(p) for j in range(3)] for v in V]) for p in zeros]
            self.assertEqual(idx, [Q(-10, 9), Q(2, 9)][:len(zeros)])
            self.assertEqual(sum((x > 0) - (x < 0) for x in idx), 0)

    def test_q_touch_throat(self):
        kappa, charge = 4, Q(1, 50)
        pts = [t.scale(Q(1, 100), p) for p in ((3, 4, 0), (2, 1, 2), (2, 3, 6))]
        for p in pts:
            r = t.rnorm(p)
            q = kappa*r*r
            # S geometry: g_ρρ = r²/q, sphere metric r²/q: both 1/κ (r = e^-ρ);
            # proper sphere area 4πr²/q = 4π/κ for every r.
            self.assertEqual(r*r/q, Q(1, kappa))
            # A bounded radial slip with S-covariant Gauss law ∂_i(V_i/q) = 0.
            V = t.scale(kappa*charge/r, p)
            self.assertEqual(t.radial_div(p, -3), 0)               # V/q ∝ x r^-3
            self.assertEqual(t.radial_div(p, -1), 2/r)             # flat div V ≠ 0
            self.assertEqual(sum(v*x for v, x in zip(V, p))/r/q*r*r, charge)    # S flux / 4π
            self.assertEqual(sum(v*x for v, x in zip(V, p))/r*r*r, kappa*charge*r*r)  # flat flux / 4π
            self.assertGreaterEqual(1 - q - a.dot(V, V)/(ALPHA*C**2), 0)   # v₀² ≥ 0 completes the ledger
            a.lower(M, a.Channels(q, V, ZERO))
        # AdS₂ factor: N = e^{-√κ σ} has N″/N = κ, so R₂ = -2κ, and R(S²) = 2κ.
        root = 2
        self.assertEqual(root*root, kappa)
        self.assertEqual(-2*root**2 + 2*kappa, 0)                 # Bertotti–Robinson: R = 0


if __name__ == "__main__":
    unittest.main(verbosity=2)
