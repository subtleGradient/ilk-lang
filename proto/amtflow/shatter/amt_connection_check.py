"""Reproduce the AMT-CONNECTION tests. --fractions prints unrounded residuals."""
from fractions import Fraction as Q
from hashlib import sha1
from itertools import product
from pathlib import Path
import sys
import unittest

from amt_channels_check import PINS
from amt_connection import (
    EPS, ETA, I, K, Jet, closure_rows, connection, conservation_rows,
    divergence, quadratic, solve, torsion_rows, volume_rows,
)


LAWS = ("PP-S", "PP-eta", "Lean", "raised-partial")
CLOSURES = ("metric", "half")
ZEROS = (0,)*4
EXTRA_PINS = {
    "AsymmetricTensor/MatrixAlgebra.lean": "43268f9d9ec4f06ffbdeb3a4f2fa72ac4a34e1ba",
    "AsymmetricTensor/Applications/Geometry.lean": "a57edde099cfc03b29fbb44d461766871a772400",
    "AsymmetricTensor/Applications/WavesForces.lean": "c2ee838a16ffc012e808a0c4d0072948cdc3ca40",
}
PACKET_PINS = {
    "amt_channels.py": "8b1f13cd6cb03386761870d910d42623bafbe116",
    "amt_channels_check.py": "020ef201d046541516ce8fd2850331ef3175ecf4",
}


def derivative(profile, axis, value):
    """Exact on polynomials of degree ≤6 in ct/ℓ or x/ℓ, at z=w=1."""
    def sample(distance):
        z = 1-distance if axis == 0 else 1+distance
        return value(Jet(profile, 1, 1, z, 1+distance))

    h = Q(1, 4)
    return sum(weight*(sample(n*h)-sample(-n*h))
               for n, weight in enumerate((45, -9, 1), 1))/(60*h)


def verify_connection(test, p, law, closure, g):
    """Check the solved connection directly, including every reversed pair."""
    field, df = (p.a, p.da) if law.startswith("PP") else (p.w, p.dw)
    for r, i, j in product(I, repeat=3):
        t = g[r, i, j] - g[r, j, i]
        grad = df[r][i][j]
        if law.startswith("PP"):
            grad -= sum(g[b, r, i]*field[b][j] + g[b, r, j]*field[i][b] for b in I)
        if law != "Lean":
            grad *= p.inv[r] if law == "PP-S" else ETA[r]
        test.assertEqual(t, grad)
        k = g[r, i, j]-p.lc(r, i, j)
        if closure == "metric":
            test.assertEqual(p.s[r]*k, -p.s[j]*(g[j, i, r]-p.lc(j, i, r)))
        else:
            test.assertEqual(2*k, t)


class FullConnection(unittest.TestCase):
    def test_pins(self):
        here = Path(__file__).resolve().parent
        source = here.parents[2] / "repos/asymmetric-tensor"
        for root, pins in ((source, {**PINS, **EXTRA_PINS}), (here, PACKET_PINS)):
            for path, expected in pins.items():
                data = (root / path).read_bytes()
                self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)

    def test_sign_and_index(self):
        for e, sign in product((1, -1), repeat=2):
            p = Jet("cross", e, sign)
            self.assertEqual(p.w[0][2], -e*sign*EPS)
            self.assertEqual(p.w[1][2], -e*sign*5*EPS)
            self.assertEqual(p.a[0][2], -EPS)
            self.assertEqual(p.a == p.w, e == sign)
            self.assertEqual(p.da == p.dw, e == sign)
            self.assertEqual(p.current()[1][2], 8*(1-e*sign)*EPS)
            self.assertEqual(p.current("raw", "U")[1], (20*K, 28*K/p.q**2, -8*(1+e*sign)*EPS, 0))
            cyclic = p.da[0][1][2]+p.da[1][2][0]+p.da[2][0][1]
            self.assertEqual(cyclic, 4*(1-e*sign)*EPS)
        # The two internally oriented representatives have the SAME matrices.
        self.assertEqual(vars(Jet("cross", 1, 1)), vars(Jet("cross", -1, -1)))
        p = Jet("cross", 1, 1)
        raw = connection(p, "Lean", "metric")
        raised = connection(p, "raised-partial", "metric")
        self.assertEqual(raw[0, 0, 2]-raw[0, 2, 0], -8*EPS)
        self.assertEqual(raised[0, 0, 2]-raised[0, 2, 0], 8*EPS)

    def test_vacuum_hypotheses(self):
        for profile, dq, box in (("cross", (-20*K, -28*K), 48*K), ("right", (12*K, -12*K), 0)):
            p = Jet(profile, 1, 1)
            self.assertEqual(p.q, 1-5*K)
            self.assertEqual(p.dq, (*dq, 0, 0))
            self.assertNotEqual(p.w[0][2], 0)  # dλ₀ ≠ 0
            self.assertNotEqual(p.w[1][2], 0)  # spatial dλ ≠ 0
            self.assertEqual(p.current()[1][2:], (0, 0))
            self.assertNotEqual(p.current("raw", "U")[1][2], 0)
            self.assertEqual(derivative(profile, 1, lambda t: t.dq[1])
                             - derivative(profile, 0, lambda t: t.dq[0]), box)
            for i in (0, 1):
                self.assertEqual(derivative(profile, 1, lambda t: t.da[1][i][2]),
                                 derivative(profile, 0, lambda t: t.da[0][i][2]))
            for closure in CLOSURES:
                g = connection(p, "Lean", closure)
                self.assertNotEqual(divergence(p, g, "raw", "U"), ZEROS)
                self.assertTrue(any(g[r, i, j] != g[r, j, i] for r, i, j in product(I, repeat=3)))

    def test_connection_conventions(self):
        for profile, law, closure in product(("cross", "right"), ("PP-S", "PP-eta"), CLOSURES):
            p = Jet(profile, 1, 1)
            g = connection(p, law, closure)
            # Restricting ∇A to xy differs from ∇ of the spatial projection
            # even when the latter's xy entry is exactly A_xy.
            self.assertNotEqual(g[0, 0, 1]*p.a[0][2], 0)
            self.assertNotEqual(g[0, 0, 2], g[0, 2, 0])  # T^0_0y ≠ 0
            self.assertFalse(solve((*torsion_rows(p, law), *torsion_rows(p, "Lean"),
                                    *closure_rows(p, closure)))[1])
            if closure == "metric":
                volume = tuple(sum(g[i, b, i] for i in I) for b in I)
                self.assertEqual(volume, tuple(-d/p.q for d in p.dq))
                self.assertNotEqual(volume, tuple(sum(g[i, i, b] for i in I) for b in I))

    def test_determined_and_free(self):
        for profile, law in product(("cross", "right"), LAWS):
            p = Jet(profile, 1, 1)
            rows = list(torsion_rows(p, law))
            self.assertEqual(solve(rows), (24, True, None))
            self.assertEqual(solve(rows+list(conservation_rows(p))), (28, True, None))
            self.assertEqual(solve((*rows, *conservation_rows(p), *volume_rows(p))), (32, True, None))
            self.assertEqual(solve(rows+list(closure_rows(p, "both"))), (64, False, None))

    def test_full_residuals(self):
        for profile, law, closure in product(("cross", "right"), LAWS, CLOSURES):
            p = Jet(profile, 1, 1)
            g = connection(p, law, closure)
            verify_connection(self, p, law, closure, g)
            for lift in ("eta", "S"):
                d = divergence(p, g, lift)
                self.assertTrue(all(isinstance(x, Q) for x in d))
                self.assertEqual(d[3], 0)
                # Exact inequalities, not an acceptance tolerance.
                self.assertGreater(d[1], 10*K)
                if profile == "cross":
                    self.assertGreater(d[0], 19*K)
                else:
                    self.assertLess(d[0], -10*K)
                self.assertEqual(solve((*torsion_rows(p, law), *closure_rows(p, closure),
                                        *conservation_rows(p, lift))), (64, False, None))

    def test_boundary_terms(self):
        # Affine in the frozen coefficient. A nonzero 2×2 minor rules
        # out cancellation for EVERY constant, without fitting one.
        for profile, law, closure, lift in product(("cross", "right"), LAWS, CLOSURES, ("eta", "S")):
            p = Jet(profile, 1, 1)
            g = connection(p, law, closure)
            d = divergence(p, g, lift)
            for part in ("PP", "modular"):
                h = divergence(p, g, lift, part)
                self.assertNotEqual(d[0]*h[1]-d[1]*h[0], 0, (profile, law, closure, lift, part))

    def test_literal_printed_pair(self):
        p = Jet("cross", 1, -1)
        for law, closure in product(LAWS, CLOSURES):
            g = connection(p, law, closure)
            verify_connection(self, p, law, closure, g)
            self.assertGreater(divergence(p, g)[2], 15*EPS)
            if law.startswith("PP"):
                # Reading §12.4 with the full spacetime wedge would now
                # prescribe a second, inconsistent torsion.
                rows = (*torsion_rows(p, law), *torsion_rows(p, law, wedge=True),
                        *closure_rows(p, closure))
                self.assertFalse(solve(rows)[1])

    def test_controls(self):
        for law, closure in product(LAWS, CLOSURES):
            rest = Jet("rest", 1, 1)
            g = connection(rest, law, closure)
            self.assertTrue(all(v == 0 for v in g.values()))
            self.assertEqual(divergence(rest, g), ZEROS)
            # Constant A need not give zero covariant torsion.
            p = Jet("affine", 1, 1)
            g = connection(p, law, closure)
            self.assertEqual(any(g[r, i, j] != g[r, j, i] for r, i, j in product(I, repeat=3)),
                             law.startswith("PP"))
            self.assertNotEqual(divergence(p, g)[0], 0)
        # Constant q passed in flat space. Holding q fixed does not make
        # the connection vanish or the wave null with respect to S.
        p = Jet("constant", 1, 1)
        self.assertEqual(p.current()[1], ZEROS)
        for law, closure in product(LAWS, CLOSURES):
            g = connection(p, law, closure)
            verify_connection(self, p, law, closure, g)
            self.assertTrue(any(g.values()))
            self.assertEqual(divergence(p, g) == ZEROS,
                             closure == "half" and law in ("PP-eta", "raised-partial"))

    def test_quadratic_compatibility(self):
        # Independent coefficient check. An unknown second-order skew
        # correction drops out under a second divergence.
        for profile, law, closure in product(("cross", "right"), LAWS, CLOSURES):
            lean = law == "Lean"
            kappa = 1 if closure == "metric" else Q(1, 2)
            if profile == "cross":
                energy, normal = (12+16*kappa, 36-80*kappa) if lean else (-12, 36)
                expected = (20*K+energy*EPS**2, 28*K+normal*EPS**2)
                obstruction = 300*K + (48*(1-kappa) if lean else 96)*EPS**2
            else:
                trace = -8*kappa*EPS**2 if lean else 0
                expected = (-12*K+trace, 12*K+trace)
                obstruction = 40*K
            self.assertEqual(quadratic(Jet(profile, 1, 1), law, closure), expected)

            # D₂ is polynomial of degree ≤5.
            second = sum(derivative(profile, r, lambda t: quadratic(t, law, closure)[r])
                         for r in (0, 1))
            self.assertIsInstance(second, Q)
            self.assertEqual(second, obstruction)
            self.assertGreater(second, 0)


def report(fractions):
    for profile, law, closure in product(("cross", "right"), LAWS, CLOSURES):
        p = Jet(profile, 1, 1)
        g = connection(p, law, closure)
        for lift in ("eta", "S"):
            d = divergence(p, g, lift)
            if fractions:
                print(profile, law, closure, lift, "D/k", *(x/K for x in d))
            else:
                print(profile, law, closure, lift, "floor(10^6 D/k)", *(x*10**6//K for x in d))


if __name__ == "__main__":
    if sys.argv[1:] in (["--fractions"], ["--bins"]):
        report(sys.argv[1] == "--fractions")
    else:
        unittest.main(verbosity=2)
