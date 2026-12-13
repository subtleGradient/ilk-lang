"""Exact local controls for AST-HEAT; no time stepping."""
from fractions import Fraction as Q
import unittest

import numpy as np

from ast_heat import ALPHA, ETA, I, TAU, Parcel, vector
from sc1_relax_check import MASSES, inv

ZERO = vector(0, 0, 0)
HOT = Q(5, 4)


def sample(mass, relabel=False):
    # Rational shear and volume: V²=A³+Aχ shear².
    A, u = 1+HOT, Q(1, 1000)
    shear = 2*A*u/(HOT-u*u)
    P = I.copy()
    P[0, 1] = shear
    R = I.copy()
    if relabel:
        R[1, 2] = Q(1, 3)
    return Parcel(R @ P, inv(R).T @ inv(R), mass, HOT, Q(1), Q(3, 2)*(A+u*shear),
                  vector(0, 0, Q(1, 5)), vector(1, -1, 0))


class Heat(unittest.TestCase):
    def test_reciprocity(self):
        for mass in MASSES:
            p, rel = sample(mass), sample(mass, True)
            self.assertTrue(np.array_equal(p.total, rel.total))
            self.assertEqual(p.den, rel.den)
            self.assertEqual(p.rates()[1], rel.rates()[1])
            for state in (p, rel):
                s = state.body
                self.assertGreater(state.den, 0)
                self.assertLess(state.power(s.rate), 0)  # old R1 would cool
                self.assertNotEqual(state.fixed_flux_energy(s.rate, s.loss/s.s), 0)
                dg, dx = state.rates()
                self.assertTrue(np.array_equal(dg, dg.T))
                self.assertEqual(np.trace(s.g @ dg), 0)
                self.assertGreater(dx, 0)
                self.assertEqual(dx*state.den, 2*np.trace(state.force @ state.force)/(TAU*s.mu))
                self.assertEqual(state.fixed_flux_energy(dg, dx), 0)
                self.assertEqual(state.fixed_flux_energy(s.rate, Q(1)), state.den-state.power(s.rate))

    def test_current_and_shift(self):
        p = sample(MASSES[0], True)
        s = p.body
        for mu, k in enumerate(np.eye(4, dtype=object)):
            for nu in range(4):
                # Gauge-improved Noether current from both Ψ and field gradients.
                jet = p.field_jet(k, s.psi[:, nu], shift=False)
                mixed = int(mu == nu)*jet.c-jet.g[0]-jet.g[1:] @ p.F[nu]
                self.assertEqual(mixed, p.T[mu, nu]*ETA[nu, nu])
        z = vector(2, -1, 1)
        for k in (vector(-1, 1, 2, 3), vector(0, 2, -1, 3), vector(1, 0, 0, 0)):
            shifted = p.field_jet(k, z)
            self.assertEqual(shifted.H[0][1:], [0]*4)
            self.assertEqual(shifted.H[0][0], p.correction(k, z))
            bare = p.field_jet(k, z, shift=False)
            self.assertTrue(any(bare.H[0][1:]))
            if any(k[1:]):
                self.assertGreater(shifted.H[1][1], 0)
                self.assertEqual(sum(a*b for a, b in zip(bare.H[0][1:], k)), 0)

    def test_cold_start(self):
        for mass in MASSES:
            P = I.copy()
            P[0, 1] = Q(1, 4)
            held = Parcel(P, I, mass, Q(0), Q(1), Q(1), ZERO, ZERO)
            dg, dx = held.rates()
            self.assertGreater(dx, 0)
            self.assertTrue(np.array_equal(dg, held.body.rate))
            self.assertEqual(dx, held.body.loss)
            final_heat = held.body.b-Q(1, 2)
            self.assertEqual(final_heat, ALPHA/32)
            self.assertTrue(np.array_equal(P.T @ held.body.C @ P, I))
            for lam in (Q(9, 10), Q(1), Q(11, 10)):
                iso = Parcel(I*lam, I, mass, Q(0), lam, Q(1), ZERO, ZERO)
                self.assertEqual(iso.rates()[1], 0)
                self.assertTrue(np.array_equal(iso.M, I))

    def test_physical_null_and_static_blocks(self):
        # M=(3/2)²I. A crossed field makes Gauss and the Poynting term nontrivial.
        k = vector(Q(-2, 3), 1, 0, 0)
        z = vector(1, 1, 0)
        for mass in MASSES:
            p = Parcel(I, I, mass, HOT, Q(1), Q(27, 8), vector(1, 1, 0), vector(0, 0, 1))
            self.assertEqual(k @ p.g @ k, 0)
            self.assertGreater(p.den, 0)
            self.assertNotEqual(p.T[0, 1], 0)
            self.assertGreater((mass+HOT+1)*Q(4, 9)-(1+4*ALPHA/3), 0)
            self.assertGreater(ALPHA-p.T[0, 0]*HOT/(1+HOT)**2, 0)
            for wave in (k, vector(0, 1, 0, 0)):
                raw = p.field_jet(wave, z, shift=False).H
                shifted = p.field_jet(wave, z).H
                self.assertGreater(raw[1][1], 0)
                self.assertNotEqual(raw[0][1], 0)
                self.assertEqual(shifted[0][1:], [0]*4)
                self.assertEqual(shifted[0][0], p.correction(wave, z))
                # In Coulomb gauge discard a_x and eliminate a_0.
                reduced = [[raw[i][j]-raw[i][1]*raw[1][j]/raw[1][1]
                            for j in (0, 3, 4)] for i in (0, 3, 4)]
                if wave[0]:
                    self.assertEqual(reduced[0], [shifted[0][0], 0, 0])
                    self.assertGreater(reduced[0][0], 0)
                    self.assertEqual(reduced[1:], [[0]*3]*2)
                else:
                    self.assertLess(reduced[1][1], 0)
                    self.assertLess(reduced[2][2], 0)

    def test_exits(self):
        for mass in MASSES:
            for b in (vector(22, 8, 0), vector(24, 0, 0)):
                p = Parcel(I, I, mass, Q(0), Q(1), Q(1), ZERO, b)
                self.assertEqual(p.den, 1-ALPHA*(b @ b)/4)
                with self.assertRaises(ValueError):
                    p.rates()
            # Perpendicular magnetic pressure destroys transverse stiffness first.
            k, z = vector(0, 1, 0, 0), vector(0, 1, 0)
            for b in (3, 4):
                p = Parcel(I, I, mass, HOT, Q(1), Q(27, 8), ZERO, vector(0, 0, b))
                self.assertGreater(p.den, 0)
                Qeff = ALPHA-p.field_jet(k, z).H[0][0]
                self.assertEqual(Qeff, ALPHA-p.correction(k, z))
                self.assertEqual(Qeff > 0, b == 3)
            limit = 3*mass/(4*ALPHA)-1
            for delta in (-1, 0, 1):
                heat = limit+delta
                gap = (mass+heat+1)/(1+heat)-(1+4*ALPHA/3)
                self.assertEqual(gap, -delta*4*ALPHA/(3*(1+heat)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
