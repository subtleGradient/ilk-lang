"""Exact isotropic controls for SC1-ENERGY.md. No trajectories or tolerances."""
from fractions import Fraction as Q
from hashlib import sha1
from pathlib import Path
import unittest

import amt_channels as a
from amt_channels_check import PINS, boost


# Same decimal for 1/alpha as causal_material.py; c = rho_tau = n0 = 1.
alpha = 1 / Q("137.035999084")
medium = a.Medium(1, 1, alpha, 1)
pc = medium.pc
variants = (Q(1, 2), Q(1))  # dilute energy per label: SC-1a, SC-1b
sheet = "Continuum Mechanics/Cheat Sheet - Condensed.tex"


def thermo(energy, s):
    """Recover e, p, K for a quadratic in s. Exact interpolation at positive s."""
    if s <= 0:
        raise ValueError("positive proper density required")
    lo, e, hi = energy(s/2), energy(s), energy(3*s/2)
    # For quadratics these are s e' and s² e'' exactly, not small-step limits.
    return e, hi-lo-e, 4*(hi-2*e+lo)


def state(m, s, background=0):
    return thermo(lambda r: m*r + pc*r*r + background, s)


def current(m, s, h, background=0):
    """Boost diag(e,p,p,p) along x; h = tanh(rapidity/2)."""
    e, p, _ = state(m, s, background)
    rest = a.matrix(lambda i, j: (e if i == 0 else p) if i == j else 0)
    l = boost((h, 0, 0))
    return l[0][0], l[1][0]/l[0][0], a.transform(l, rest)


class EnergyAudit(unittest.TestCase):
    def test_sources(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in {**PINS, sheet: "6ad25ed5eef31139bf19bfaa30f57ee93388b47b"}.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)

    def test_normalization_and_pressure(self):
        for m in (Q(0), *variants):
            for s in (Q(1, 8), Q(1), Q(3)):
                e, p, k = state(m, s)
                self.assertEqual((p, k, e/s-pc*s), (pc*s*s, s*s, m))
                self.assertEqual((e*e-p*p)/s**2, m*m + m*s)
                self.assertEqual(2*p*(e+p-k)/s**3, m)
                # PP's deficit, even plus a conserved mass term, has the wrong pressure.
                _, bad_p, bad_k = thermo(lambda r: m*r + pc*(1-r*r), s)
                self.assertEqual((bad_p, bad_k), (-pc-p, -k))
        self.assertEqual(state(variants[1], Q(1))[0], Q(3, 2))
        self.assertEqual(state(variants[0], Q(1))[0], 1)

    def test_speed_constraints(self):
        def speeds(m, s):
            e, p, k = state(m, s)
            mu = 2*alpha*p
            return (k+4*mu/3)/(e+p), mu/(e+p)

        self.assertEqual(speeds(0, Q(1)), (1+4*alpha/3, alpha))
        for m in variants:
            edge = 3*m/(4*alpha)
            self.assertLess(speeds(m, edge/2)[0], 1)
            self.assertEqual(speeds(m, edge)[0], 1)
            self.assertGreater(speeds(m, 2*edge)[0], 1)
            longitudinal, transverse = speeds(m, Q(1))
            self.assertEqual(longitudinal/transverse, (1+4*alpha/3)/alpha)
            self.assertEqual(1-transverse/alpha, m/(1+m))  # reserve at v = c_T

    def test_longitudinal_ledger(self):
        for h in (Q(-1, 3), Q(2, 3)):
            gamma, v, _ = current(0, Q(1), h)
            s = 1/gamma
            zero = (0, 0, 0)
            z = a.forward(medium, a.Fields(0, (v, 0, 0), zero, 0, zero, zero))
            pp = a.current(medium, a.lower(medium, z))
            self.assertEqual(z.q, s*s)
            for m in (Q(0), *variants):
                _, _, t = current(m, s, h)
                self.assertEqual(t[0][0]-(m+pc)-pp[0][0], m*(gamma-1))
                self.assertEqual(t[1][0]-pp[1][0], (m*gamma+1)*v)
                self.assertNotEqual(t[1][0], pp[1][0])

    def test_face_and_vacuum_offset(self):
        for s in (Q(1, 4), Q(1), Q(2)):
            for m in variants:
                for b in (Q(0), pc*s*s, pc):
                    gamma, v, t = current(m, s, Q(1, 3), b)
                    flux = a.face(medium, t, (1, 0, 0), v)
                    p = pc*s*s
                    self.assertEqual(flux, ((p-b)*v, p-b, 0, 0))
                    self.assertEqual((t[0][0]+p-b)/gamma**2, s*(m+s))
                    other = a.face(medium, a.combine(0, t, -b, a.ETA), (1, 0, 0), v)
                    self.assertEqual(tuple(x-y for x, y in zip(flux, other)), (p*v, p, 0, 0))

    def test_layer_work(self):
        for h in (Q(1), Q(1, 8), Q(1, 2**64)):
            d = Q(3, 5)
            s = h/(h+d)
            for m in variants:
                e, p, _ = state(m, s)
                change = (h+d)*e-h*(m+pc)
                self.assertEqual(change, -pc*h*d/(h+d))
                self.assertEqual(change+pc*d, pc*d*d/(h+d))
                self.assertEqual(p, pc*h*h/(h+d)**2)
                self.assertLess(-change, pc*h)

    def test_fixed_volume_cost(self):
        # One empty quarter, occupied labels averaging D = 4/3. No vacuum velocity.
        f = Q(1, 4)
        for m in variants:
            for h, split in ((Q(0), Q(0)), (Q(1, 2), Q(1, 6))):
                gamma, _, _ = current(m, Q(1), h)
                total = Q(0)
                for d in (1/(1-f)-split, 1/(1-f)+split):
                    _, v, t = current(m, d/gamma, h)
                    relative = t[0][0]-(m+1)*d+pc
                    self.assertEqual(relative, pc*(d-1)**2 + m*d*(gamma-1) + pc*(d*v)**2)
                    total += (1-f)*t[0][0]/2
                excess = total-(m+pc)-pc*f/(1-f)
                if h:
                    self.assertGreater(excess, 0)
                else:
                    self.assertEqual(excess, 0)

    def test_fluid_release(self):
        # H = 2 atanh(a): check (H')² = a²/s² and tanh(H(1))² without radicals.
        for m, threshold2 in zip(variants, (Q(24, 25), Q(8, 9))):
            for s in (Q(1, 17), Q(1)):
                e, p, k = state(m, s)
                a2 = k/(e+p)
                da2 = (2*s*(e+p)-k*(m+2*s))/(e+p)**2
                self.assertGreater(da2, 0)
                self.assertEqual(da2**2/(a2*(1-a2)**2), a2/s**2)
                if s == 1:
                    self.assertEqual(4*a2/(1+a2)**2, threshold2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
