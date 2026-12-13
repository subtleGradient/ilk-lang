"""Exact controls for AMT-LOCALIZE.md. Rationals only; no trajectories or tolerances.

Signature -+++, c = 1. Currents are conserved on their FIRST index, d_mu J^{mu nu} = 0,
so J^{00} is energy density, J^{0i} momentum density and J^{i0} energy flux.
The scalar trace is tau = eta_{mu nu} J^{mu nu} = -J^{00} + tr3 J.
"""
from fractions import Fraction as F
import unittest

import numpy as np

from amt_channels_check import boost
from sc1_relax_check import ALPHA, ETA, GAMMA, I, P, State, ZERO, spatial

MASSES = (F(1, 2), F(1))                  # SC-1a, SC-1b
EPS = np.zeros((3, 3, 3), dtype=object)
for (i, j, k), sgn in {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1,
                       (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}.items():
    EPS[i, j, k] = F(sgn)


def mat(rows):
    return np.array([[F(x) for x in r] for r in rows], dtype=object)


def tau_of(upper):
    """eta_{mu nu} J^{mu nu} for a current with both indices upper."""
    return np.trace(upper @ ETA)


def sc1_trace(a):
    """Predicted deviation of the scalar trace from the s=1, cold, relaxed rest state."""
    phi = (np.trace(a.Y) - 3)/2
    s = a.s
    return (s-1)*(s+1-a.m) + 2*ALPHA*s**2*phi - a.heat*s


class Localize(unittest.TestCase):
    def same(self, x, y):
        self.assertTrue(np.array_equal(np.asarray(x, dtype=object), np.asarray(y, dtype=object)), (x, y))

    # ------------------------------------------------------------------ L1
    def test_traveling_identity(self):
        """Lab identities only (no new exclusion; AMT-SCALE covers any inertial frame).
        Rigid integrable profile f(x - v t) K: conservation forces K^{j nu} = v^j K^{0 nu},
        K = U k^T, U = (1, v). Then int tau = v.P - E and, for a covariant tensor current,
        = -E'/gamma. k is arbitrary: the current need not be symmetric."""
        for h in ((F(1, 3), 0, 0), (F(1, 5), F(-1, 4), F(1, 7))):
            lam = mat(boost(h))                        # comoving -> lab
            gam = lam[0, 0]
            v = lam[1:, 0]/gam
            U = np.array([F(1), *v], dtype=object)
            for k in ((1, 0, 0, 0), (2, F(1, 3), -1, F(1, 2)), (F(1, 9), 5, 0, -2)):
                k = np.array([F(x) for x in k], dtype=object)
                K = np.outer(U, k)                     # per unit integral of f in the lab slice
                # conservation of f(x - v t) K for every profile f
                for j in range(3):
                    self.same(K[1+j, :], v[j]*K[0, :])
                E, Pm = K[0, 0], K[0, 1:]
                self.assertEqual(np.trace(K[1:, 1:]), v @ Pm)          # int tr3 J = v.P
                self.same(K[1:, 0], v*E)                                 # int energy flux = v E
                self.assertEqual(tau_of(K), v @ Pm - E)
                inv = ETA @ lam.T @ ETA                                  # lab -> comoving
                Kc = inv @ K @ inv.T                                     # same events, same f
                self.same(Kc[1:, :], 0*Kc[1:, :])                        # stationary there
                self.assertEqual(tau_of(Kc), tau_of(K))                  # scalar
                # comoving integral of f is gamma times the lab one (no contraction there)
                E_rest = gam*Kc[0, 0]
                self.assertEqual(tau_of(K), -E_rest/gam)
                # symmetric special case: P = v E and int tau = -E/gamma^2
                if np.array_equal(K, K.T):
                    self.assertEqual(tau_of(K), -E/gam**2)
                elif k[0] != 0 and any(k[1:]):
                    # planted control: the symmetric shortcut fails with hidden momentum
                    self.assertNotEqual(tau_of(K), -E/gam**2)
            # symmetric: dust/heat carried rigidly, k = U
            K = np.outer(U, U)
            self.assertEqual(tau_of(K), -K[0, 0]/gam**2)
            # spread identity for symmetric rigid motion: d2(E sigma^2)/dt2 = 2(int tau + M^2/E) = 0
            E, Pm = K[0, 0], K[0, 1:]
            self.assertEqual(tau_of(K) + (E*E - Pm @ Pm)/E, 0)

    # ------------------------------------------------------------------ L2
    def test_pp_trace_inventory(self):
        """PP constitutive current P_c(U - eta), rest frame of u: tau = P_c (1-q)(3-q)/q,
        nonnegative only on admissible loads 0 < q <= 1 (the samples). The modular
        FieldCalculus hyperelastic term chi(U eta U - eta) adds chi[q^2+3/q^2-4+2|e|^2-2|b|^2],
        negative where the wedge field dominates."""
        pc = F(1, 2)
        for q in (F(1), F(3, 4), F(1, 5)):
            for e in ((0, 0, 0), (F(1, 10), 0, F(-1, 20))):
                for b in ((0, 0, 0), (0, F(1, 3), 0), (F(2), F(-1), F(1, 2))):
                    e_, b_ = (np.array([F(x) for x in t], dtype=object) for t in (e, b))
                    U = np.diag([-q, 1/q, 1/q, 1/q]).astype(object)
                    U[0, 1:] = -e_
                    U[1:, 0] = e_
                    U[1:, 1:] += -np.einsum('ijk,k->ij', EPS, b_)
                    self.same(U.T + U, 2*np.diag([-q, 1/q, 1/q, 1/q]))    # skew part is A
                    for chi in (F(0), F(1, 4)):
                        J = pc*(U - ETA) + chi*(U @ ETA @ U - ETA)          # lower indices
                        tau = np.trace(ETA @ J)
                        expect = pc*(1-q)*(3-q)/q + chi*(q*q + 3/q**2 - 4 + 2*(e_ @ e_) - 2*(b_ @ b_))
                        self.assertEqual(tau, expect)
                        if chi == 0:
                            self.assertGreaterEqual(tau, 0)
        # a negative-trace point of the modular variant: weak load, strong wedge
        q, chi, b2 = F(99, 100), F(1, 4), F(4)
        neg = pc*(1-q)*(3-q)/q + chi*(q*q + 3/q**2 - 4 - 2*b2)
        self.assertLess(neg, 0)

    def test_pp_momentum_row_not_dominated(self):
        """Why the static exclusions do not become a decay-rate (Morawetz-type) bound for PP:
        |J^{0i}| can exceed J^{00}. Symmetric part with a moving metric rest frame."""
        pc, q = F(1, 2), F(1, 4)
        # v = 1/2 exactly: h = gamma beta/(gamma+1) is irrational, so build u directly
        g2, v = F(4, 3), F(1, 2)                      # gamma^2 = 1/(1-v^2)
        uu = np.zeros((4, 4), dtype=object)
        u = [F(1), v, F(0), F(0)]                       # u / gamma
        for i in range(4):
            for j in range(4):
                uu[i, j] = g2*u[i]*u[j]
        S_up = ETA/q + (1/q - q)*uu                    # upper indices
        J = pc*(S_up - ETA)
        self.assertEqual(J[0, 0], 2*pc)
        self.assertEqual(J[0, 1], F(5, 2)*pc)
        self.assertGreater(J[0, 1], J[0, 0])           # ratio (1+q)/(2 sqrt q) = 5/4
        self.assertEqual(tau_of(J), pc*(1-q)*(3-q)/q)  # trace unchanged by motion
        # slip channel at rest: |e| = alpha|V|, D >= |V|^2/alpha, so |e|/D = alpha^2/|V|
        alpha, V = F(1, 137), F(1, 137**3)
        D = V*V/alpha
        self.assertGreater(alpha*V, D)

    # ------------------------------------------------------------------ L3
    def test_sc1_trace(self):
        """tau - tau_0 = (s-1)(s+1-m) + 2 alpha s^2 Phi - chi s on the R1 state domain, any frame."""
        lam = mat(boost((F(1, 3), F(-1, 4), 0)))
        for m in MASSES:
            for heat in (F(0), F(1, 7)):
                for root in (F(1), F(1, 2), F(3, 2)):
                    for gamma in (I, GAMMA):
                        a = State(spatial(root*P), gamma, m, heat, root)
                        tau0 = 1 - m
                        self.assertEqual(tau_of(a.T) - tau0, sc1_trace(a))
                        moved = State(a.psi @ ETA @ lam.T @ ETA, gamma, m, heat, root)
                        self.assertEqual(tau_of(moved.T) - tau0, sc1_trace(a))
        # negative-trace resources: rarefaction and heat; compression and shear are positive
        for m in MASSES:
            self.assertLess((F(1, 2)-1)*(F(1, 2)+1-m), 0)
            self.assertGreater((F(3, 2)-1)*(F(3, 2)+1-m), 0)

    def test_heat_spot(self):
        """s = 1, at rest, relaxed memory, arbitrary chi(x) >= 0: an exact static solution.
        Only T^{00} depends on chi, so d_j T^{j nu} = 0 and d_t T^{0 nu} = 0. No relaxation.
        Says nothing about whether generic disturbances end here, or about uniqueness."""
        for m in MASSES:
            cold = State(spatial(I), I, m, F(0), F(1))
            for heat in (F(1, 7), F(3)):
                hot = State(spatial(I), I, m, heat, F(1))
                dev = hot.T - cold.T
                expect = np.zeros((4, 4), dtype=object)
                expect[0, 0] = heat
                self.same(dev, expect)
                self.same(hot.rate, 0*I)
                self.assertEqual(hot.loss, 0)
                # first variation in chi alone: no stress or momentum gradient
                for dx in (F(1), F(-2, 5)):
                    dt, _, ds, _ = hot.jet(ZERO, 0*I, dx)
                    expect[0, 0] = dx
                    self.same(dt, expect)
                    self.assertEqual(ds, 0)
                # trace ratio -tau/J00 = 1 exactly: rest mass of heat, zero stress
                self.assertEqual(tau_of(dev), -heat)
                # inertia w = e + p rises by chi at fixed moduli (frozen local statement only)
                w0, w = cold.e + cold.b, hot.e + hot.b
                self.assertEqual(w - w0, heat)

    # ------------------------------------------------------------------ L4
    def test_viscoelastic_transverse(self):
        """Per-mode linear rates (SC1-RELAX section 4): lambda^2 + lambda/tau + c^2 k^2 = 0.
        Real roots iff k <= 1/(2 c tau); slow rate in [nu k^2, 2 nu k^2], nu = c^2 tau; repeated
        root at k = k* (secular t e^{-t/2tau}); oscillating modes have Re lambda = -1/(2 tau).
        Not a lifetime bound for a general lump."""
        for tau in (F(1), F(3)):
            for c in (F(1, 10), F(1, 4)):
                kstar = 1/(2*c*tau)
                nu = c*c*tau
                for frac in (F(0), F(3, 5), F(4, 5), F(1)):   # k/k*, disc = 1 - frac^2
                    k = frac*kstar
                    disc = 1 - frac*frac
                    root = {F(0): F(1), F(3, 5): F(4, 5), F(4, 5): F(3, 5), F(1): F(0)}[frac]
                    self.assertEqual(root*root, disc)
                    slow = (1 - root)/(2*tau)
                    fast = (1 + root)/(2*tau)
                    for om in (slow, fast):                 # omega = -i Omega
                        self.assertEqual(om*om - om/tau + k*k*c*c, 0)
                    self.assertLessEqual(nu*k*k, slow)
                    self.assertLessEqual(slow, 2*nu*k*k)
                    if frac == 1:
                        self.assertEqual(slow, fast)           # critical repeated root
                # beyond k*: Re omega^2 = k^2c^2 - 1/(4tau^2) > 0, Im omega = -1/(2tau)
                k = 2*kstar
                self.assertGreater(k*k*c*c - 1/(4*tau*tau), 0)

    def test_impulse_split(self):
        """k -> 0 direction average of k k^T = I/3 (any spherical 2-design; six axes suffice).
        A property of that limit only, not the propagated impulse fraction of a general
        neutral disturbance: longitudinal and transverse |x|^-3 tails cancel outside the support."""
        acc = np.zeros((3, 3), dtype=object)
        for i in range(3):
            for sgn in (1, -1):
                n = np.zeros(3, dtype=object)
                n[i] = F(sgn)
                acc = acc + np.outer(n, n)
        self.same(acc/6, I/3)
        self.same(I - acc/6, 2*I/3)

    def test_thin_ring_hamiltonian(self):
        """Classical incompressible inviscid thin ring (conditional transfer to SC-1 + R1),
        conserved core volume a^2 R: dE/dI = U and dU/dI < 0 once
        ln(8R/a) > 7/4. Forward-mode jets with L = ln(8R/a) carried exactly, dL/dR = 3/(2R).
        rho = Gamma = 1; pi enters I and U only as the common factor 4 pi, kept symbolic."""
        for R in (F(1), F(5, 2)):
            for L in (F(2), F(7)):
                dL = F(3, 2)/R
                E, dE = (L - F(7, 4))*R/2, ((L - F(7, 4)) + R*dL)/2
                I_over_pi, dI_over_pi = R*R, 2*R
                U_times_4pi = (L - F(1, 4))/R
                self.assertEqual(dE/(dI_over_pi), U_times_4pi/4)     # dE/dI = U with I = pi R^2
                dU_times_4pi = dL/R - (L - F(1, 4))/R**2
                self.assertEqual(dU_times_4pi, (F(7, 4) - L)/R**2)
                self.assertLess(dU_times_4pi, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
