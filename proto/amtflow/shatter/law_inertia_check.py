"""I1: exact source, stress, spectrum and covariant solid controls."""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
import unittest

from law_gradient_check import Jet


root = Path(__file__).resolve().parents[3]/"repos/asymmetric-tensor"
pins = {
    "AsymmetricTensor/Asymmetric Tensor Preprint.tex": "03763aebdefad695680bbf4619936bdbfe4d0572",
    "AsymmetricTensor/Asymmetric Tensor v6.1.lean": "34f36f42af1ebccc5096e3d94111782e340b14fc",
    "AsymmetricTensor/FieldCalculus.lean": "e03526a7e008ec069641a4bd58e4aab27bcab5db",
    "AsymmetricTensor/Model.lean": "85324abb14dab1ded15f8cf51ab87a14e3124ce1",
    "AsymmetricTensor.lean": "60caf99e178f50672b4fa911d21158b955680268",
    "Cavitation Mechanics/Cavitation Mechanics.tex": "47f8eb0ef90a773e2dd4dbacdae79758ca5af074",
    "Nuclear Geometry/Nuclear Geometry.tex": "6fb210e54f7fbbb2439cbecc021977f9052f53aa",
    "Continuum Mechanics/Cheat Sheet - Condensed.tex": "6ad25ed5eef31139bf19bfaa30f57ee93388b47b",
}
alpha, pc = F(1, 137), F(1, 2)
excess = 4*alpha/3
variants = ((1+excess, alpha), (1/(1-excess), alpha/(1-excess)))
axes = [[F(i == j) for i in range(3)] for j in range(3)]
zero = [F(0)]*3
oblique = [F(2, 3), F(-1, 3), F(2, 3)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mv(a, v):
    return [dot(row, v) for row in a]


def cross(x, y):
    return [x[i]*y[j]+(-1)*x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1))]


def trace(a):
    return sum(a[i][i] for i in range(3))


def invariants(h):
    return (dot(h[0], cross(h[1], h[2])), trace(h),
            (trace(h)*trace(h)+(-1)*sum(dot(row, row) for row in h))*pc)


def weights(w, mu):
    return w/2-5*mu/6, mu/6, mu/3


def energy(P, v, n, time, coeff):
    # Direct Lorentzian Gram matrix of a compatible label perturbation.
    R = [[Jet(x, a*b) for x, b in zip(row, n)] for row, a in zip(P, v)]
    u = [Jet(0, a*time) for a in v]
    h = [[dot(x, y)+(-1)*a*b for x, a in zip(R, u)] for y, b in zip(R, u)]
    return dot(coeff, invariants(h))


def spatial_stress_derivative(coeff, a, n):
    # Physical displacement gradient a n^T; inverse map varies with opposite sign.
    R = [[Jet(x, -u*v) for x, v in zip(row, n)] for row, u in zip(axes, a)]
    cols = list(zip(*R))
    h = [[dot(x, y) for y in cols] for x in cols]
    det, tr, _ = invariants(h)
    A, B, C = coeff
    e = dot(coeff, invariants(h))
    # Principal pressure: 2A det + 2B h + 2C(tr h h - h²) - e.
    stress = [[(2*A*det+(-1)*e)*(i == j)+2*B*h[i][j]
               +2*C*(tr*h[i][j]+(-1)*dot(h[i], h[j])) for j in range(3)]
              for i in range(3)]
    return [[-x.dx for x in row] for row in stress]


def modulus(relaxed, arms, freq):
    real, loss = relaxed, F(0)
    for weight, tau in arms:
        d = freq*tau
        real += weight*d*d/(1+d*d)
        loss += weight*d/(1+d*d)
    return real, loss


class Inertia(unittest.TestCase):
    def test_pins(self):
        for name, pin in pins.items():
            data = (root/name).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data)+data).hexdigest(), pin, name)

    def test_boost_and_contact(self):
        for w, mu in variants:
            e0, K = w-pc, w-4*mu/3
            # T^0x and energy change at fixed laboratory number, to order v².
            beta = F(3, 5)
            gamma = F(5, 4)
            self.assertEqual(gamma*gamma*beta*e0+gamma*gamma*beta*pc, w*beta/(1-beta**2))
            v = Jet(0, 1)
            density = (1+(-1)*v*v)**F(1, 2)
            de = w*(density+(-1))
            dp = K*(density+(-1))
            lab = (w+de+dp)*density**(-2)+(-1)*(pc+dp)
            self.assertEqual(lab.ddx, w)
            self.assertNotEqual(e0, w)
            kb, gb = K-pc/3, mu+pc
            for n in axes+[oblique]:
                for a in axes+[n]:
                    z, norm = dot(a, n), dot(a, a)
                    # Green strain includes second variation H^T H.
                    geom = kb*z*z+gb*(norm+z*z/3)-pc*norm
                    self.assertEqual(geom, K*z*z+mu*(norm+z*z/3))
                    self.assertNotEqual(geom+pc*norm, geom)
        self.assertGreater(1+excess, 1)
        self.assertLess(alpha-pc, 0)

    def test_rest_stress_and_operator(self):
        for w, mu in variants:
            coeff = weights(w, mu)
            K = w-4*mu/3
            for n in axes+[oblique]:
                self.assertEqual(dot(n, n), 1)
                for a in axes+[n]:
                    t = energy(axes, a, zero, 1, coeff)
                    x = energy(axes, a, n, 0, coeff)
                    z = dot(a, n)
                    self.assertEqual(t.x+pc, w)
                    self.assertEqual(-t.ddx, w*dot(a, a))
                    self.assertEqual(x.dx, w*z)
                    hooke = spatial_stress_derivative(coeff, a, n)
                    self.assertEqual(trace(hooke), 3*K*z)
                    self.assertEqual(dot(a, mv(hooke, n)), x.ddx)
                    self.assertEqual(x.ddx, mu*dot(a, a)+(K+mu/3)*z*z)
            self.assertEqual((K+4*mu/3)/w, 1)
            self.assertTrue((mu == alpha) != (mu/w == alpha))

    def test_strained_cone(self):
        P = [[F(3, 2), F(1, 5), 0], [0, F(3, 4), F(1, 7)], [F(-1, 3), 0, F(5, 6)]]
        for w, mu in variants:
            A, B, C = coeff = weights(w, mu)
            self.assertGreater(min(coeff), 0)
            for n in axes+[oblique]:
                p = mv(P, n)
                for v in axes+[p, oblique]:
                    M = -energy(P, v, zero, 1, coeff).ddx
                    Q = energy(P, v, n, 0, coeff).ddx
                    area = cross(v, p)
                    minors = [dot(area, col) for col in zip(*P)]
                    self.assertEqual(M-Q, 2*C*dot(area, area)+2*A*dot(minors, minors))
                    self.assertGreaterEqual(Q, 2*B*dot(v, v))
                    self.assertEqual(M == Q, v == p)
                    self.assertEqual(energy(P, v, n, 1, coeff).ddx, Q-M)

    def test_memory_and_spectra(self):
        for w, mu in variants:
            A, B, C = coeff = weights(w, mu)
            for fraction in (alpha, F(1)):
                y = (F(2), F(1, 3), F(3, 2))
                b = [B*x+C*x*(sum(y)-x) for x in y]
                dev = [x-sum(b)/3 for x in b]
                rate = [-2*x/mu for x in dev]  # tau=1
                self.assertEqual(sum(rate), 0)
                diag = [[Jet(x, x*rate[i]) if i == j else Jet(0)
                         for j in range(3)] for i, x in enumerate(y)]
                release = -fraction*dot(coeff, invariants(diag)).dx
                self.assertEqual(release, 2*fraction*dot(dev, dev)/mu)
                self.assertGreater(release, 0)
        for relaxed, arms in ((0, [(alpha, 1)]),
                              (alpha, [(alpha/3, F(1, 5)), (alpha/7, F(4))]),
                              (1, [(4*alpha/3, F(3))])):
            peak = relaxed+sum(weight for weight, tau in arms)
            for freq in (F(1, 13), F(1), F(7), F(100)):
                x, y = modulus(relaxed, arms, freq)
                self.assertTrue(0 < x < peak and y > 0)
                self.assertLessEqual(x*x+y*y, peak*x)
        w, mu = variants[1]
        self.assertEqual((1+4*mu/3, mu/w), (w, alpha))
        self.assertEqual(mu*(1-excess), alpha)
        d2 = (1-excess)/excess
        self.assertEqual(mu*d2/(1+d2), alpha)
        # Positive oscillator energy, resonant response above the frozen modulus.
        self.assertTrue(1-F(1, 4) > 0)
        self.assertGreater(1-F(1, 4)/(1-4), 1)


if __name__ == "__main__":
    unittest.main()
