"""Exact checks for AMT-WAVE-CURRENT.md. Python 3 standard library, no tolerance."""
from fractions import Fraction as Q
from hashlib import sha1
from pathlib import Path
import unittest

import amt_channels as a
import amt_wave_current as w
from amt_channels_check import PINS, boost, delta, m, packet

c, pc, alpha, ell = m.c, m.pc, m.alpha, Q(m.c*m.tp)
K = pc/(alpha*c**2)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
N1, P1 = (Q(3, 5), Q(4, 5), 0), (Q(-4, 5), Q(3, 5), 0)
N2, P2 = (Q(2, 3), Q(1, 3), Q(2, 3)), (Q(1, 3), Q(2, 3), Q(-2, 3))
FLAT = (0, 0, 0)
R_JET = w.scale(delta, (1, 2, 2))   # p = δ z² at z = 1 (AMT-CHANNELS C2)
L_JET = w.scale(delta, (1, 3, 6))   # g = δ w³ at w = 1
ORIGIN = a.matrix(lambda i, j: 0)
KAPPAS = w.kappas(m)
W2, CM, W1 = KAPPAS["AC-W2 PP stress work"], KAPPAS["CM photon inertia"], KAPPAS["AC-W1 PP ledger"]
H = 1-Q(1, 2**20)

PP = "AsymmetricTensor/Asymmetric Tensor Preprint.tex"
CMT = "Cavitation Mechanics/Cavitation Mechanics.tex"
L6 = "AsymmetricTensor/Asymmetric Tensor v6.1.lean"
LINES = {
    (PP, 131): "the sum of remaining static pressure",
    (PP, 191): "temporal rate of transverse displacement",
    (PP, 232): r"\hat{T}_{\mu\nu} = P_c \Big( \hat{U}_{\mu\nu} - \eta_{\mu\nu} \Big)",
    (PP, 269): r"\Sigma_{\mu\nu}^{(vac)} = -P_c \eta_{\mu\nu}",
    (PP, 701): r"A_{\mu\nu} A^{\mu\nu} = 2\alpha^2(t_p^2\Omega^2 - v_\perp^2/c^2)",
    (PP, 1854): r"targets the 4D spacetime divergence of the antisymmetric matrix ($\partial_\mu A^{\mu i} = 0$)",
    (PP, 2264): r"S^i \propto A^{0j}A_j^{\phantom{j}i}",
    (CMT, 144): r"2\mu_s \varepsilon'_{ij}",
    (CMT, 152): r"\mu_s = 2\Pi_{shear}",
    (CMT, 167): r"dynamic shear inertia $\rho_{dyn} = \alpha\rho_\tau$",
    (L6, 5893): "theorem poynting_vector_convection",
}


def clebsch(n, pol, right, left):
    z, dz = w.plane(m, n, pol, right, left)
    x, dx = w.jets(m, z, dz)
    return x, dx, z


def superpose(*states):
    """Linear sum of field jets. Two Clebsch pairs: q of the sum stays unknown."""
    return (w.add(*(s[0] for s in states)),
            tuple(w.add(*(s[1][k] for s in states)) for k in range(4)), None)


def scaled(k, jet):
    return w.scale(k, jet)


STATES = {
    "right +x": clebsch(X, Y, R_JET, FLAT),
    "left -x": clebsch(X, Y, FLAT, L_JET),
    "counter x": clebsch(X, Y, R_JET, L_JET),
    "right skew": clebsch(N2, P2, R_JET, FLAT),
    "counter oblique": clebsch(N1, P1, R_JET, L_JET),
    "counter skew": clebsch(N2, P2, R_JET, L_JET),
    "counter z-pol": clebsch(X, Z, R_JET, L_JET),
    "control": clebsch(X, Y, w.scale(delta/5, (3, 4, -3)), FLAT),
    "crossed pol": superpose(clebsch(X, Y, R_JET, FLAT),
                             clebsch(X, Z, w.scale(delta, (0, 1, -1)), FLAT)),
    "crossing beams": superpose(clebsch(X, Y, R_JET, FLAT), clebsch(Y, Z, FLAT, L_JET)),
}
SINGLE = {"right +x": (X, 1), "left -x": (X, -1), "right skew": (N2, 1), "control": (X, 1)}
OBSERVERS = [None, (Q(1, 3), 0, 0), (-Q(1, 2), 0, 0), (Q(1, 4), -Q(1, 6), Q(1, 3)),
             (-H, 0, 0), (0, H, 0), w.scale(-H, N2), w.scale(H, N1)]


def observer(h):
    if h is None:
        return (1, 0, 0, 0)
    return tuple(row[0] for row in boost(h))


def field_divergence(dx):
    return w.divergence(tuple(w.raise2(d) for d in dx))


def norm2(v):
    return a.dot(v, v)


class WaveCurrentAudit(unittest.TestCase):
    def test_sources(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in PINS.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)
        for (path, line), text in LINES.items():
            lines = (root / path).read_text(encoding="utf-8").splitlines()
            self.assertIn(text, lines[line-1], (path, line))

    def test_jets_solve_the_matrix_pair(self):
        # Same jets as the audited packet in AMT-CHANNELS, generalized to any n.
        z, dz = packet(1, R_JET, L_JET)
        self.assertEqual(w.plane(m, X, Y, R_JET, L_JET), (z, dz))
        for name, (x, dx, _) in STATES.items():
            self.assertEqual(field_divergence(dx), (0, 0, 0, 0), name)
            self.assertEqual(set(w.cyclic(dx)), {0}, name)
        for name, (n, sense) in SINGLE.items():
            e, b = w.eb(STATES[name][0])
            self.assertEqual(b, w.scale(-sense, a.wedge(n, e)), name)
        # PP's printed first-order signs (σ = -1) solve neither identity.
        z, dz = packet(-1, R_JET, L_JET)
        x, dx = w.jets(m, z, dz)
        self.assertNotEqual(field_divergence(dx), (0, 0, 0, 0))
        self.assertNotEqual(set(w.cyclic(dx)), {0})

    def test_currents_conserved_both_directions_and_superposed(self):
        for name, (x, dx, _) in STATES.items():
            self.assertEqual(w.divergence(tuple(w.linear(m, d) for d in dx)), (0,)*4, name)
            for kappa in (*KAPPAS.values(), pc/2):
                self.assertEqual(w.divergence(tuple(w.wave(m, x, d, kappa) for d in dx)),
                                 (0,)*4, name)
                self.assertEqual(w.divergence(tuple(w.total(m, x, kappa, d) for d in dx)),
                                 (0,)*4, name)
            # The audited AC-W1 object is exactly linear + ledger-coefficient Maxwell.
            self.assertEqual(a.proposed_wave1(m, x), w.add(w.linear(m, x), w.wave(m, x, kappa=W1)))
            self.assertEqual(a.proposed_wave1(m, x, dx[1]),
                             w.add(w.linear(m, dx[1]), w.wave(m, x, dx[1], W1)))
        # Wrong-sign control fails for the quadratic current too.
        x, dx = w.jets(m, *packet(-1, R_JET, L_JET))
        self.assertNotEqual(w.divergence(tuple(w.wave(m, x, d) for d in dx)), (0,)*4)
        # Superposition is linear in A, quadratic in the current.
        right, left, both = (STATES[k][0] for k in ("right +x", "left -x", "counter x"))
        self.assertEqual(both, w.add(right, left))
        cross = w.add(w.pair(right, left), w.pair(left, right))
        self.assertNotEqual(cross, ORIGIN)
        self.assertEqual(w.wave(m, both), w.add(w.wave(m, right), w.wave(m, left), w.times(W2, cross)))
        # Covariance: boost the field, or boost the current.
        for h in OBSERVERS[1:4]:
            l = boost(h)
            cov = a.transform(a.ETA, l)
            for x, _, _ in STATES.values():
                self.assertEqual(w.maxwell(a.transform(cov, x)), a.transform(l, w.maxwell(x)))

    def test_perturbation_causality_and_no_go(self):
        for name, (x, _, _) in STATES.items():
            e, b = w.eb(x)
            for kappa in (*KAPPAS.values(), pc/2):
                j = w.wave(m, x, kappa=kappa)
                flux = w.energy_flux(m, j)
                self.assertEqual(w.energy(j)**2 - norm2(flux)/c**2,
                                 kappa**2*((norm2(e)-norm2(b))**2/4 + a.dot(e, b)**2), name)
                for h in OBSERVERS:
                    self.assertTrue(w.future_causal(w.observer_current(j, observer(h))), (name, h))
                    self.assertTrue(w.future_causal(w.observer_density(j, observer(h))), (name, h))
        # Single movers carry energy at exactly c along their own direction.
        for name, (n, sense) in SINGLE.items():
            j = w.wave(m, STATES[name][0])
            self.assertEqual(w.energy_flux(m, j), w.scale(sense*c*w.energy(j), n), name)
            self.assertEqual(w.momentum(m, j), w.scale(sense*w.energy(j)/c, n), name)
        # N1: keep the linear skew column in a perturbation current. Squared
        # energy speed / c² is exactly A/s² + B at amplitude s, with B ≤ 1
        # (B = 1 for single movers), so it is spacelike below a finite
        # amplitude for every κ, both directions and their superposition.
        rest = (1, 0, 0, 0)
        for right, left in ((R_JET, FLAT), (FLAT, L_JET), (R_JET, L_JET)):
            for kappa in KAPPAS.values():
                x = clebsch(X, Y, right, left)[0]
                lin, quad = w.linear(m, x), w.wave(m, x, kappa=kappa)
                big_a = norm2(w.energy_flux(m, lin))/(c*w.energy(quad))**2
                big_b = norm2(w.energy_flux(m, quad))/(c*w.energy(quad))**2
                self.assertGreater(big_a, 0)
                self.assertLessEqual(big_b, 1)
                self.assertEqual(big_b == 1, FLAT in (right, left))
                for s in (1, Q(1, 10), Q(1, 100), Q(1, 1000)):
                    x = clebsch(X, Y, scaled(s, right), scaled(s, left))[0]
                    j = w.add(w.linear(m, x), w.wave(m, x, kappa=kappa))
                    flow, dens = w.observer_current(j, rest), w.observer_density(j, rest)
                    self.assertEqual(norm2(flow[1:])/flow[0]**2, big_a/s**2 + big_b)
                    self.assertEqual(norm2(dens[1:])/dens[0]**2, big_a/s**2 + big_b)
                self.assertGreater(w.minkowski(flow), 0)
                self.assertGreater(w.minkowski(dens), 0)
        # AC-W1's own constant-load control: spacelike only without the background.
        x = STATES["control"][0]
        v = w.slip(m, x)[1]
        j1 = a.proposed_wave1(m, x)
        self.assertEqual(norm2(w.energy_flux(m, j1)) - (c*w.energy(j1))**2, (pc*alpha*v)**2)
        self.assertTrue(w.future_causal(w.observer_current(w.add(w.background(m), j1), (1, 0, 0, 0))))
        self.assertEqual(w.minkowski(w.observer_current(w.wave(m, x, kappa=W1), (1, 0, 0, 0))), 0)

    def test_total_causality_threshold(self):
        # Σ_vac + P_c A + κ M is causal for every observer iff κ ≥ P_c/2.
        zero = clebsch(X, Y, FLAT, FLAT)[0]
        for kappa in (*KAPPAS.values(), pc/2):
            for name, (x, _, _) in {**STATES, "rest": (zero, None, None)}.items():
                j = w.total(m, x, kappa)
                for h in OBSERVERS:
                    xi = observer(h)
                    self.assertTrue(w.future_causal(w.observer_current(j, xi)), (kappa, name, h))
                    self.assertTrue(w.future_causal(w.observer_density(j, xi)), (kappa, name, h))
        # Below threshold: an admissible right mover, seen by an observer
        # moving into it, has spacelike total energy current.
        x = STATES["right +x"][0]
        e2 = norm2(w.eb(x)[0])
        h = 1-Q(1, 2**18)
        doppler2 = ((1+h)/(1-h))**2
        for kappa in (pc/4, pc/2, W2):
            j = w.total(m, x, kappa)
            for flow in (w.observer_current(j, observer((-h, 0, 0))),
                         w.observer_density(j, observer((-h, 0, 0)))):
                self.assertEqual(-w.minkowski(flow), pc**2 + doppler2*e2*pc*(2*kappa-pc))
                self.assertEqual(w.future_causal(flow), kappa >= pc/2)
        # Frame-free algebra: the worst field has e ⟂ b, |e|²-|b|² = 2P_c/κ,
        # where -j·j = |e|² P_c (2κ - P_c). Not admissible at rest; it is the
        # algebraic minimizer behind the iff, checked for both contractions.
        for kappa, (ex, bx) in ((pc/4, (3, 1)), (pc/2, (Q(5, 2), Q(3, 2))), (pc, (Q(3, 2), Q(1, 2)))):
            self.assertEqual(ex**2-bx**2, 2*pc/kappa)
            j = w.total(m, w.from_eb((0, ex, 0), (0, 0, bx)), kappa)
            for flow in (w.observer_current(j, (1, 0, 0, 0)), w.observer_density(j, (1, 0, 0, 0))):
                self.assertEqual(-w.minkowski(flow), ex**2*pc*(2*kappa-pc))
                self.assertEqual(w.future_causal(flow), kappa >= pc/2)
        self.assertEqual(w.eb(w.from_eb((1, 2, 3), (4, 5, 6))), ((1, 2, 3), (4, 5, 6)))
        self.assertEqual(w.from_eb(*w.eb(STATES["crossing beams"][0])), STATES["crossing beams"][0])

    def test_work_energy_selects_kappa(self):
        rho_w = alpha*m.rho/2  # P_c α / c²: inertia of PP's linear momentum column
        self.assertEqual(rho_w, pc*alpha/c**2)
        exercised = 0
        for name, (x, dx, _) in STATES.items():
            v = w.slip(m, x)
            e, b = w.eb(x)
            self.assertEqual(w.momentum(m, w.linear(m, x)), w.scale(rho_w, v), name)
            for n in (X, Y, Z, N1, N2):
                work = w.stress_work(m, x, n)
                for kappa in KAPPAS.values():
                    power = a.dot(n, w.energy_flux(m, w.wave(m, x, kappa=kappa)))
                    self.assertEqual(power, work*kappa*alpha/pc, (name, n))
                cm = a.dot(n, w.energy_flux(m, w.wave(m, x, kappa=CM)))
                self.assertEqual(cm, w.stress_work(m, x, n, weight=2), (name, n))
            # Kinetic half: (κ/2)|e|² = ½ g·V only for κ = P_c/α.
            for kappa in KAPPAS.values():
                self.assertEqual(kappa*norm2(e)/2 == rho_w*norm2(v)/2, kappa == W2 or norm2(v) == 0)
            # Stored half, dynamically: ∂_t (κ/2)|b|² = -Π_ji ∂_j V_i.
            db0 = w.eb(dx[0])[1]
            rate = w.stored_rate(m, x, dx)
            self.assertEqual(c*W2*a.dot(b, db0), rate, name)
            if a.dot(b, db0):
                exercised += 1
                for kappa in KAPPAS.values():
                    self.assertEqual(c*kappa*a.dot(b, db0) == rate, kappa == W2, name)
        self.assertGreaterEqual(exercised, 8)
        # The Lean contraction is AC-W2's Poynting entry up to cP_c/α.
        x = STATES["counter skew"][0]
        lean = sum(x[0][j]*x[j][1] for j in (2, 3))
        self.assertEqual(w.energy_flux(m, w.wave(m, x))[0], c*W2*lean)

    def test_budgets_and_stops(self):
        p = Q(1, 4)  # p²/(αc²) = 137/144: admissible, q = 7/144
        load = Q(137, 144)
        for right, left in (((0, p, 0), FLAT), (FLAT, (0, p, 0))):
            x, _, z = clebsch(X, Y, right, left)
            self.assertEqual(z.q, 1-load)
            self.assertEqual(w.energy(w.wave(m, x, kappa=W1)), 2*w.ledger_load(m, z))
            self.assertGreater(w.energy(w.wave(m, x, kappa=W1)), pc)
            self.assertEqual(w.energy(w.wave(m, x)), alpha**2*w.ledger_load(m, z))
        # Both packets admissible alone; at the shared λ-zero the ledger is empty.
        x, _, z = clebsch(X, Y, (0, p, 0), (0, p, 0))
        self.assertEqual((z.q, w.slip(m, x)), (1, (0, 0, 0)))
        self.assertEqual(w.energy(w.wave(m, x)), 2*alpha**2*pc*load)
        self.assertEqual(w.energy(w.wave(m, x, kappa=W1)), 4*pc*load)
        for kappa in (*KAPPAS.values(), pc/2):
            self.assertGreater(w.energy(w.wave(m, x, kappa=kappa)), w.ledger_load(m, z))
        # Peaks overlap: each packet admissible and field-free there, the sum
        # leaves the PP domain. The check stops rather than evaluating.
        top = (Q(1, 5), 0, 0)
        for right, left in ((top, FLAT), (FLAT, top)):
            x, _, z = clebsch(X, Y, right, left)
            self.assertEqual((z.q, x), (1-Q(137, 225), ORIGIN))
        with self.assertRaisesRegex(ValueError, "q="):
            w.plane(m, X, Y, top, top)
        # N2: two x-uniform patches with B = 0 and different V. Every local
        # flux has zero divergence there; one global mode f(t) cannot zero both.
        patches = []
        for wv, r in ((delta, delta), (2*delta, delta)):
            z, dz = w.plane(m, X, Y, (r, -wv, 0), (r, wv, 0))
            self.assertEqual(z.omega, (0, 0, 0))
            for d in dz[1:]:
                self.assertEqual((d.q, d.slip, d.omega), (0, (0, 0, 0), (0, 0, 0)))
            patches.append((2*r, w.slip(m, w.jets(m, z, dz)[0])[1], dz[0].q))
        (r1, v1, dq1), (r2, v2, dq2) = patches
        self.assertEqual(dq1, -2*r1*v1/(ell*alpha*c**2))
        f = -v1/ell  # ∂_0 λ += f(t) shifts ∂_0 q by -2 λ f/(αc²)
        self.assertEqual(dq1 - 2*r1*f/(alpha*c**2), 0)
        self.assertNotEqual(dq2 - 2*r2*f/(alpha*c**2), 0)

    def test_rest_limit_and_faces(self):
        zero = clebsch(X, Y, FLAT, FLAT)[0]
        self.assertEqual(zero, ORIGIN)
        self.assertEqual((w.wave(m, zero), w.linear(m, zero)), (ORIGIN, ORIGIN))
        self.assertEqual(w.total(m, zero), w.background(m))
        for h in OBSERVERS[1:]:
            self.assertEqual(a.transform(boost(h), w.background(m)), w.background(m))
        # Standing points: zero wave flux, positive energy, so a local rest frame.
        for right, left in (((0, delta, 0), (0, delta, 0)), ((0, delta, 0), (0, -delta, 0))):
            j = w.wave(m, clebsch(X, Y, right, left)[0])
            self.assertEqual(w.energy_flux(m, j), (0, 0, 0))
            self.assertGreater(w.energy(j), 0)
        j = w.wave(m, STATES["counter x"][0])
        self.assertLess(norm2(w.energy_flux(m, j)), (c*w.energy(j))**2)
        # Moving faces: no wave energy crosses a face that keeps up with it.
        for name, (n, sense) in SINGLE.items():
            j = w.wave(m, STATES[name][0])
            for s in (0, 1, -2):
                self.assertEqual(a.face(m, j, n, s)[0], (sense*c-s)*w.energy(j), (name, s))
        # The linear column has no density and a solenoidal flux in every state:
        # it moves no energy across any closed, even moving, face.
        for name, (x, dx, _) in STATES.items():
            self.assertEqual(w.linear(m, x)[0][0], 0)
            self.assertEqual(sum(m.c*w.linear(m, dx[k])[k][0] for k in (1, 2, 3)), 0, name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
