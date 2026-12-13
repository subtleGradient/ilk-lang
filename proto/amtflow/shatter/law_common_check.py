"""Exact checks for LAW-COMMON.md (freeze 9b023e9). Fractions only, no tolerance.

Units: c = ρ_τ = n₀ = 1, P_c = 1/2, α = 1/137. SC-1: e = m s + s²/2, p = s²/2, μ = α s²,
inertia w = e + p = s(m+s) at isotropic rest (SC1-RELAX §4).
"""
from fractions import Fraction as Q
import unittest

import amt_spin_flux_gauge as g

ALPHA = Q(1, 137)
MASSES = (Q(1, 2), Q(1))


def speeds(s, m, heat=0):
    s, m = Q(s), Q(m)
    w = s*(m + heat + s)
    mu = ALPHA*s*s
    return mu/w, (s*s + 4*mu/3)/w          # c_T², c_L² (R1 rest, isotropic memory)


def bernoulli_s(m, root):
    """Steady fluid-limit SC-1 from rest: (m+s)/√(1−v²) = m+1, given root = √(1−v²)."""
    return (m + 1)*root - m


class CommonStateAudit(unittest.TestCase):
    def test_k1_one_transverse_speed(self):
        for m in MASSES:
            cT2, cL2 = speeds(1, m)
            self.assertEqual(cT2, ALPHA/(m + 1))
            self.assertTrue(cT2 < ALPHA < 1)             # neither CM's √α c nor the photon's c
            self.assertTrue(cL2 < 1)                     # no rest mode at c at all
            self.assertNotEqual(cL2, 1)
            # Isotropic rest: acoustic tensor c_L² nn + c_T²(I − nn); both transverse
            # polarizations share c_T². CM needs c²/v_s² = 1/α = 137 from one modulus.
            self.assertEqual(Q(1)/ALPHA, 137)
            # Speed cannot reach c at any density: c_T² = αs/(m+s) < 1.
            for s in (Q(1, 8), Q(1), Q(4), Q(1000)):
                self.assertLess(speeds(s, m)[0], 1)
        # R1 transverse phase speed ≤ c_T: k c_T/ω = a − ib, (a − ib)² = 1 − iy, y = 1/(ωτ) > 0.
        for y, a2, b2 in ((Q(3, 4), Q(9, 8), Q(1, 8)), (Q(12, 5), Q(9, 5), Q(4, 5))):
            self.assertEqual(a2 - b2, 1)
            self.assertEqual(4*a2*b2, y*y)               # (2ab)² = y²
            self.assertGreaterEqual(a2, 1)               # phase speed² = c_T²/a² ≤ c_T²

    def test_k1_handoff_shared_modulus_field(self):
        # Outside this lane (gradient coupling): a transverse micro-field with CM inertia αρ,
        # ρ = rest-mass density s, and the material's own μ = αs² has speed² = s.
        for s in (Q(1, 2), Q(1), Q(3, 2)):
            sp2 = ALPHA*s*s/(ALPHA*s)
            self.assertEqual(sp2, s)
        self.assertGreater(Q(3, 2), 1)                   # compression → superluminal unless I ≥ αs²
        # With relativistic inertia α s(m+s) instead: speed² = s/(m+s) < 1 at s = 1 (2/3, 1/2).
        self.assertEqual([Q(1)/(m + 1) for m in MASSES], [Q(2, 3), Q(1, 2)])

    def test_k2_comoving_readings(self):
        # Parity: Q = −I fixes every symmetric tensor, so a polar vector f(B, γ) = −f(B, γ) = 0.
        # The commutator two-form K = Bγ − γB is parity even (an axial object): Ω candidate only.
        z = g.Z
        one, zero = g.Poly.const(1), g.ZERO
        B = ((one, z, zero), (z, one, zero), (zero, zero, one))      # smooth, symmetric, = I at z = 0
        G = tuple(tuple(g.Poly.const(v) for v in row) for row in ((1, 0, 0), (0, 2, 0), (0, 0, 3)))

        def mul(a, b):
            return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(3)), zero) for j in range(3))
                         for i in range(3))
        BG, GB = mul(B, G), mul(G, B)
        K = tuple(tuple(BG[i][j] - GB[i][j] for j in range(3)) for i in range(3))
        for i in range(3):
            for j in range(3):
                self.assertEqual(K[i][j], -K[j][i])
        b = (K[1][2], K[2][0], K[0][1])                   # dual vector of the two-form
        self.assertEqual(b, (zero, zero, z))
        self.assertEqual(g.div(b), one)                   # dΩ ≠ 0: not closed, not dR, not Faraday-compatible
        # A prefactor f(invariants): all joint invariants are even in z (conjugate by diag(-1,1,1)),
        # and ∂_z(z f) = 0 with f even and smooth forces f ≡ 0. Spot-check evenness of tr(B²γ).
        B2G = mul(mul(B, B), G)
        tr = B2G[0][0] + B2G[1][1] + B2G[2][2]
        self.assertTrue(all(k[3] % 2 == 0 for k in tr))
        # Vorticity reading with comoving R: R = 0 pointwise in each comoving frame, so dR = 0 ≠ ω.

    def test_k3_bernoulli_and_signs(self):
        for m in MASSES:
            h = lambda s: m + s                           # (e + p)/n
            self.assertEqual(h(Q(3)) - h(Q(2)), 1)        # dh/ds = 1 = (dp/ds)/s with p = s²/2
            # p/P_c = s². d(s²)/d(v²) at rest: s ≈ 1 − (m+1)v²/2 ⇒ −(m+1); PP 10.2: −1.
            # With r = √(1−v²): d(s²)/d(v²) = 2s(m+1)·dr/d(v²) = −s(m+1)/r; at rest s = r = 1.
            slope = lambda r: -bernoulli_s(m, r)*(m + 1)/r
            self.assertEqual(slope(Q(1)), -(m + 1))
            self.assertNotEqual(slope(Q(1)), -1)
            # Secant on a rational point: r = 3/5 (v = 4/5): s = (m+1)3/5 − m.
            r = Q(3, 5)
            self.assertLess(bernoulli_s(m, r)**2, r*r)    # SC-1 pressure below PP's 1 − v² there
            # Fluid-limit cavitation: s = 0 at √(1−v²) = m/(m+1); PP: P_static = 0 only at v = c.
            root = m/(m + 1)
            self.assertEqual(bernoulli_s(m, root), 0)
            self.assertEqual(1 - root*root, {Q(1, 2): Q(8, 9), Q(1): Q(3, 4)}[m])
        # Linear acoustic wave at s = 1: δp = s δs flips sign with phase; the BG reading
        # δq = −v² (L load) is second order and never positive.
        for ds in (Q(1, 1000), Q(-1, 1000)):
            dp = 1*ds
            cL2 = speeds(1, Q(1, 2))[1]
            v2 = cL2*ds*ds                                # simple wave: v = c_L δs/s
            dq = -v2
            self.assertLessEqual(dq, 0)
            self.assertEqual(dp > 0, ds > 0)
        # In the compression phase the reading's P_static = P_c q falls while p rises.

    def test_k4_background_frame(self):
        v = Q(123, 100000)                                # Earth vs CMB, ≈ 1.23e-3 c
        q_L = 1 - v*v
        q_V = 1 - v*v/ALPHA
        self.assertEqual(1 - q_L, Q(15129, 10**10))       # 1.51e-6
        self.assertEqual(1 - q_V, Q(15129*137, 10**10))   # 2.07e-4
        # Passive boost of η keeps U₀₀ = −1; PP 10.2's −(1 − v²) is therefore an active load.
        self.assertNotEqual(-(1 - v*v), -1)

    def test_k5_split_not_fixed(self):
        # Material velocity relative to b: v = (y, z, x); div v = 0, v·curl v = −(x+y+z).
        X, Y, Z = g.X, g.Y, g.Z
        v = (Y, Z, X)
        self.assertEqual(g.div(v), g.ZERO)
        cv = g.curl(v)
        self.assertEqual(g.dot(v, cv), -(X + Y + Z))
        # Found, contrary to the frozen K5 plan: a gradient restores R∧dR = 0 locally.
        S = X + Y + Z
        phi = S*S*Q(-1, 6)
        R = tuple(a + b for a, b in zip(v, g.grad(phi)))
        self.assertEqual(g.dot(R, g.curl(R)), g.ZERO)
        L = tuple(-x for x in g.grad(phi))
        self.assertEqual(g.curl(L), (g.ZERO,)*3)
        # Two admissible readings of the same v: (L, V, R) = (0, v, 0) and (L, 0, R).
        d1 = g.dot(v, v)*(1/ALPHA)
        d2 = g.dot(L, L) + g.dot(R, R)*(1/ALPHA)
        pt = (0, 1, 2, 3)
        self.assertNotEqual(d1.at(pt), d2.at(pt))         # q differs: the split is extra data
        self.assertNotEqual(g.curl(R), (g.ZERO,)*3)       # Ω = dR ≠ 0 in reading 2, Ω = 0 in reading 1


if __name__ == "__main__":
    unittest.main(verbosity=2)
