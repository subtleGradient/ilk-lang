"""Exact local jets for SC1-RELAX.md. Object arrays contain rationals only."""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
import unittest

import numpy as np

from amt_channels_check import PINS, boost, determinant
from sc1_energy_check import sheet


ALPHA, TAU = F(1, 137), F(3)
MASSES, HEATS, ROOTS = (F(1, 2), F(1)), (F(0), F(1, 7)), (F(1), F(1, 2))
I = F(1)*np.eye(3, dtype=object)
ETA = np.diag([F(-1), F(1), F(1), F(1)])
ZERO = np.zeros((3, 4), dtype=object)
P = I.copy()
P[0, 1] = F(1, 4)
G = I.copy()
G[1, 2] = F(1, 5)
GAMMA = G.T @ G
BOOST = np.array(boost((F(1, 3), F(-1, 4), 0)), dtype=object)


def spatial(p):
    return np.column_stack((ZERO[:, 0], p))


def dev(a):
    return a - np.trace(a)*F(1, 3)*I


def det(a):
    return determinant(a.tolist())


def inv(a):
    """Cayley-Hamilton, 3 by 3."""
    t, square = np.trace(a), a @ a
    return (square - t*a + F(1, 2)*(t*t-np.trace(square))*I)*F(1, det(a))


class State:
    """psi[A,mu] = ∂_mu ψ^A. Supply the exact positive cube root of s."""
    def __init__(self, psi, gamma, m, heat, root):
        self.psi, self.gamma, self.root = psi, gamma, root
        h = psi @ ETA @ psi.T
        for a in (h, gamma):
            if not np.array_equal(a.T, a) or any(det(a[:i, :i]) <= 0 for i in (1, 2, 3)):
                raise ValueError("positive definite metrics required")
        if root <= 0 or det(h) != root**6 or det(gamma) != 1 or heat < 0:
            raise ValueError("outside the stated domain")
        self.H, self.g = inv(h), inv(gamma)
        self.C = root**2*self.H
        self.Y = self.g @ self.C
        self.s = root**3
        self.mu = ALPHA*self.s**2
        self.m, self.heat = m, heat
        self.mass = (m+heat)*self.s
        self.b = self.s**2/2 + self.mu*(np.trace(self.Y)-3)/2
        self.e = self.mass + self.b
        self.rate = (self.C - F(1, 3)*np.trace(self.Y)*gamma)/TAU
        self.loss = self.mu*np.trace(dev(self.Y) @ dev(self.Y))/(2*TAU)
        # W = 2 ∂e/∂h, Pi[A,mu] = ∂e/∂psi[A,mu], T both indices upper.
        self.W = self.H @ ((self.mass + 2*self.b)*I - self.mu*dev(self.Y))
        self.R = psi @ ETA
        self.Pi = self.W @ self.R
        self.T = self.R.T @ self.Pi - self.e*ETA

    def jet(self, dp, dg, dx=F(0)):
        """First variation of the full current. No equations of motion imposed."""
        if np.trace(self.g @ dg) != 0:
            raise ValueError("not tangent to det gamma = 1")
        dr = dp @ ETA
        dh = dr @ self.psi.T + self.R @ dp.T
        z = np.trace(self.H @ dh)/2  # ds/s
        dH = -self.H @ dh @ self.H
        dC = F(2, 3)*z*self.C + self.root**2*dH
        dY = self.g @ (dC - dg @ self.Y)
        dmass = self.mass*z + self.s*dx
        db = 2*self.b*z + self.mu*np.trace(dY)/2
        dW = dH @ ((self.mass + 2*self.b)*I - self.mu*dev(self.Y))
        dW += self.H @ ((dmass+2*db)*I - self.mu*dev(dY+2*z*self.Y))
        dpi = dW @ self.R + self.W @ dr
        dt = dr.T @ self.Pi + self.R.T @ dpi - (dmass+db)*ETA
        df = (dC - F(1, 3)*(np.trace(dY)*self.gamma + np.trace(self.Y)*dg))/TAU
        return dt, dpi, self.s*z, df


def samples():
    for m in MASSES:
        for heat in HEATS:
            for root in ROOTS:
                yield State(spatial(root*P), GAMMA, m, heat, root)


class RelaxationAudit(unittest.TestCase):
    def same(self, a, b):
        self.assertTrue(np.array_equal(a, b), (a, b))
        self.assertTrue(all(isinstance(x, (int, F)) for x in a.flat))

    def test_pins(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        pins = {**PINS, sheet: "6ad25ed5eef31139bf19bfaa30f57ee93388b47b",
                "AsymmetricTensor/FutureTargets.lean": "e035002eee61167372137c2d9643d5a249bac7d2"}
        for path, expected in pins.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)

    def test_relaxation(self):
        for a in samples():
            self.assertFalse(np.array_equal(a.Y, a.Y.T))  # noncommuting
            self.same(a.rate, a.rate.T)
            self.assertEqual(np.trace(a.g @ a.rate), 0)
            self.assertNotEqual(np.trace(a.g @ (a.C-a.gamma)), 0)  # omitted projection
            self.assertGreater(a.loss, 0)
            self.assertEqual(a.jet(ZERO, a.rate)[0][0, 0], -a.loss)
            self.assertGreater(a.jet(ZERO, -a.rate)[0][0, 0], 0)
            self.assertEqual(a.jet(ZERO, a.rate, a.loss/a.s)[0][0, 0], 0)
            stress = -dev(a.T[1:, 1:])
            self.assertEqual(np.trace(stress @ stress), 2*a.mu*TAU*a.loss)
            self.assertEqual(np.trace(a.T[1:, 1:]), 3*a.b)
            # Same h, now fully relaxed. All initial shear energy is retained.
            chi_end = a.heat + a.mu*(np.trace(a.Y)-3)/(2*a.s)
            end = State(a.psi, a.C, a.m, chi_end, a.root)
            self.same(end.rate, 0*I)
            self.same(end.T[1:, 1:], (a.s**2/2)*I)
            self.assertEqual((end.loss, end.e), (0, a.e))

    def test_objectivity(self):
        rot = np.array([[3, -4, 0], [4, 3, 0], [0, 0, 5]], dtype=object)*F(1, 5)
        r = ETA @ ETA
        r[1:, 1:] = rot
        lam = BOOST @ r
        relabel = P.T @ G
        pull = inv(relabel)
        for a in samples():
            other = State(relabel @ a.psi @ ETA @ lam.T @ ETA,
                          pull.T @ a.gamma @ pull, a.m, a.heat, a.root)
            self.same(other.T, lam @ a.T @ lam.T)
            self.same(other.rate, pull.T @ a.rate @ pull)
            self.assertEqual((other.loss, other.e), (a.loss, a.e))

    def test_maxwell(self):
        strain = I.copy()
        strain[0, 1] = F(2, 3)
        strain[2, 2] = F(-2)
        rate = P.T - 2*I
        memory = dev(G + G.T)
        for m in MASSES:
            for root in ROOTS:
                a = State(spatial(root*I), I, m, F(0), root)

                def linear(e, z):
                    dt, _, _, df = a.jet(spatial(-root*e), 2*z)
                    return -dev(dt[1:, 1:]), df*F(1, 2)

                stress, dz = linear(strain, memory)
                dstress, _ = linear(rate, dz)
                self.same(stress + TAU*dstress, a.mu*TAU*dev(rate+rate.T))
                self.same(linear(I, 0*I)[0], 0*I)
                # Solve harmonic memory in real/imaginary parts, exp(+i omega t).
                d = F(5, 4)
                z = dev(strain+strain.T)*F(1, 2)/(1+d*d)
                re, dr = linear(strain, z)
                im, di = linear(0*I, -d*z)
                self.same(TAU*dr, d*d*z)
                self.same(TAU*di, d*z)
                self.same(re, a.mu*d*d*dev(strain+strain.T)/(1+d*d))
                self.same(im, a.mu*d*dev(strain+strain.T)/(1+d*d))

    def test_thermal_principal_terms(self):
        for cold in (a for a in samples() if a.heat == 0):
            x = HEATS[1]
            hot = State(cold.psi, cold.gamma, cold.m, x, cold.root)
            self.same(hot.T[1:, 1:], cold.T[1:, 1:])
            # Every independent spatial derivative, then unit velocity jets.
            for dp in np.eye(12, dtype=object).reshape(12, 3, 4):
                diff = hot.jet(dp, 0*I)[0] - cold.jet(dp, 0*I)[0]
                self.same(diff[1:, 1:], 0*I)
                dv = -inv(cold.psi[:, 1:]) @ dp[:, 0]
                self.same(diff[0, 1:], cold.s*x*dv)
                if any(dv):
                    self.assertTrue(any(diff[0, 1:]))  # unchanged inertia would fail

    def test_four_balance(self):
        # Rest jet: arbitrary velocity gradient, spatially uniform Ψ_i, varying γ,χ.
        for m in MASSES:
            for root in ROOTS:
                p = root*P
                a = State(spatial(p), GAMMA, m, HEATS[1], root)
                dshear = G.T @ dev(P + P.T) @ G
                dg = [a.rate, dshear, 2*dshear, -dshear]
                dx = [a.loss/a.s, F(1, 4), F(-1, 9), F(1, 7)]
                # Compute acceleration independently from the spatial elastic B.
                f = inv(p)
                db = -root**2*f @ a.g @ dshear @ a.g @ f.T
                dS = a.mu*(np.trace(db)/2*I - dev(db))
                force = -(dS[0]+2*dS[1]-dS[2])
                self.assertTrue(any(force))
                acc = inv(a.e*I+a.T[1:, 1:]) @ force
                dp = [ZERO.copy() for _ in range(4)]
                dp[0][:, 0] = -p @ acc
                dp[0][:, 1:] = -p @ (G-P-I)
                for i in range(1, 4):
                    dp[i][:, 0] = dp[0][:, i]  # mixed derivatives commute
                for lam in (ETA @ ETA, BOOST):
                    back = ETA @ lam.T @ ETA
                    b = State(a.psi @ back, GAMMA, m, HEATS[1], root)
                    u = lam[:, 0]
                    div, el, source = 0*u, 0*acc, 0*u
                    entropy, labels, temp = F(0), F(0), F(3, 2)
                    for i in range(4):
                        def pull(jets):
                            return sum(back[k, i]*jets[k] for k in range(4))
                        dpsi, dgamma, dchi = pull(dp) @ back, pull(dg), pull(dx)
                        dt, dpi, ds, _ = b.jet(dpsi, dgamma, dchi)
                        div += dt[i]
                        el += dpi[:, i]
                        source[i] = b.s*dchi - b.mu*np.trace(b.g @ dgamma @ b.Y)/2
                        du = -b.R.T @ b.H @ dpsi @ u
                        dn = ds*u[i]+b.s*du[i]
                        labels += dn
                        entropy += 2*dn+b.s*dchi*u[i]/temp
                    self.same(div, 0*u)
                    self.same(b.psi.T @ el, source)
                    self.assertTrue(any(source))  # naive homogeneous EL is wrong
                    self.assertEqual((labels, entropy), (0, b.loss/temp))
                    # Omit proper heat production, retaining the mechanical rate.
                    missing = b.jet(ZERO, 0*I, -b.loss/b.s)[0]
                    self.same(div - (ETA @ u) @ missing, -b.loss*u)


if __name__ == "__main__":
    unittest.main(verbosity=2)
