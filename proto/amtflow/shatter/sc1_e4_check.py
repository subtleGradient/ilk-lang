"""Exact E4 local controls, including witnesses against a single load/energy q.

Run with Python 3, no simulations. See SC1-E4-PREREG.md and SC1-E4.md.
"""
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path
import unittest

import amt_channels as a
import amt_wave_current as wave
from amt_channels_check import PINS, boost, zero


alpha, pc = F(1, 137), F(1, 2)
medium = a.Medium(1, 1, alpha, 2)
W = (F(3, 2), F(2))
rest = (1, 0, 0, 0)


def relative(t, n, b, w):
    """Return density and four-current in an arbitrary chart. Both T indices up."""
    energy = wave.observer_current(t, b)
    j = tuple(x-w*y+pc*z for x, y, z in zip(energy, n, b))
    return -wave.minkowski(b, j), j


def plane_ray(w, k, b, d):
    """Coefficients of e through order 3 on (U_x,V_x) = t (b,d), speed² k.

    det h = z = 1 + x t + y t²; tr(h^-1) = 1 + (z + 1 + d² t²)/z.
    """
    x, y = -2*b, (1-k)*b*b-k*d*d

    def power(r):
        return r*x, r*y+r*(r-1)*x*x/2, r*(r-1)*(x*y+(r-2)*x**3/6)

    s1, s2, s3 = power(pc)
    c1, c2, c3 = power(F(1, 3))
    h1, h2, h3 = power(F(-2, 3))
    phi1 = c1+h1/2
    if phi1:
        raise ArithmeticError("linear isochoric energy")
    phi2, phi3 = c2+(h2+d*d)/2, c3+(h3+d*d*h1)/2
    # e_s=w, e_ss=1, e_sss=-2, e_Φ=α, e_sΦ=0 at reference.
    e2 = w*s2+s1*s1/2+alpha*phi2
    e3 = w*s3+s1*s2-s1**3/3+alpha*phi3
    return e2, e3


def normal_flux(w, k, b):
    """Coefficient of d² in T^xx - sqrt(k) T^0x with U_x=b d².

    Independent stress route. For L=η Ψᵀ h⁻¹, form B=s^(2/3) L Lᵀ.
    At this order L^x_2 has zero linear term; L^x_1 starts at 1.
    """
    z2 = -2*b-k
    ds = z2/2
    h_inv11 = 1-k-z2                  # h_22 / det h, quadratic coefficient
    lx1 = h_inv11-b-1                 # Ψ_1x=1-b d², Ψ_2x=-d, h^(-1)_12~d
    lt1 = -k*(b+1)                    # sqrt(k) L^0_1
    avg = (z2 + h_inv11 + (-2*b-z2))/3  # s^(2/3) tr(h^-1) / 3
    dev = z2/3 + 2*lx1-lt1 - (avg+k*b)
    dp = ds - alpha*3*avg/2
    return dp + w*k*b - alpha*dev


class E4Audit(unittest.TestCase):
    def test_sources(self):
        src = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for name, expected in PINS.items():
            data = (src/name).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data)+data).hexdigest(), expected, name)
        for name, line, phrase in (
            ("AsymmetricTensor/Asymmetric Tensor Preprint.tex", 155, r"\frac{P_{shear}}{\Pi_{shear}}"),
            ("AsymmetricTensor/Asymmetric Tensor v6.1.lean", 559, "P_shear_components"),
            ("AsymmetricTensor/FieldCalculus.lean", 78, "P_dyn_components"),
            ("Cavitation Mechanics/Cavitation Mechanics.tex", 1145, r"2\alpha P_{static}"),
        ):
            self.assertIn(phrase, (src/name).read_text().splitlines()[line-1])

    def test_volume_and_mixed_derivatives(self):
        # Derivatives of Re[(1+i/√7) exp((1+i√7)x/2)] at x=ln s=0.
        # Represent a+i b/√7 by (a,b); multiply by the exponent each time.
        real = imag = F(1)
        q = []
        for _ in range(9):
            q.append(real)
            real, imag = (real-imag)/2, (7*real+imag)/2
        self.assertEqual(q[:4], [1, 0, -2, -2])
        for w in W:
            for j in range(4):  # j shape derivatives
                g = (-2*alpha)**j
                e = [(w if j == 0 else 0) - pc*g*r for r in q]
                p = [y-x for x, y in zip(e, e[1:])]
                self.assertEqual(p[1:], [g*r for r in q[:-2]])  # K = p_x, not p_x-p
                if j:
                    mu = [alpha*(-2*alpha)**(j-1)*r for r in q]
                    self.assertEqual(e, mu)
                    self.assertEqual([mu[i+2]-mu[i+1] for i in range(len(mu)-2)],
                                     [g*r for r in q[:-2]])  # ∂Φ K = s² ∂ss μ
                if j == 0:
                    self.assertEqual((e[0], e[1], p[:4]), (w-pc, w, [pc, 1, 0, -2]))
                    self.assertNotEqual(p[2], 4*pc)  # retaining p=P_c s²
                    self.assertNotEqual(e[1], 0)      # uncorrected energy has a linear load
                    self.assertEqual(e[3]-3*e[2]+2*e[1], -2)
                elif j == 1:
                    self.assertEqual((e[1], p[0]), (0, -alpha))

    def test_reservoir_and_heat(self):
        lam = boost((F(1, 3), -F(1, 4), 0))

        def move(v):
            return tuple(a.dot(row, v) for row in lam)

        b = tuple(row[0] for row in boost((F(1, 10), 0, 0)))
        for w in W:
            for heat in (F(0), F(1, 17)):
                t = a.matrix(lambda i, j: ((w-pc+heat) if not i else pc) if i == j else 0)
                e0, _ = relative(t, rest, rest, w)
                self.assertEqual(e0, heat)
                energy, j = relative(t, rest, b, w)
                self.assertEqual(energy, w*b[0]*(b[0]-1)+heat*b[0]**2)
                self.assertTrue(e0 < energy < pc)
                self.assertEqual(relative(a.transform(lam, t), move(rest), move(b), w),
                                 (energy, move(j)))
                # The intrinsic moduli at this one state are K=1, μ=α.
                self.assertNotEqual(1-energy/pc, 1)
                if heat:
                    self.assertNotEqual(alpha*(1-e0/pc), alpha)
                    self.assertNotEqual(1-e0/pc, 1)

    def test_steady(self):
        # Differentiate Γ e_s(s)=w at v²=0. The perturbation current has
        # zero spatial flux along the resulting relaxed streamline.
        for w in W:
            dg = pc
            ds = -w*dg  # e_ss(1)=1
            dp, de = ds, w*ds
            dt00 = de+dp+2*w*dg-dp
            dn0 = ds+dg
            self.assertEqual(de+dp+2*w*dg-w*dn0, 0)  # derivative of J^x/v
            self.assertEqual((dt00-w*dn0)/pc, -dp/pc)
            self.assertEqual(-dp/pc, w)
            self.assertNotEqual(w, 1)
            self.assertEqual(1+(de-w*ds)/pc, 1)  # PP longitudinal load + D

    def test_plane_action_and_stress(self):
        for w in W:
            for b, d, stiffness in ((1, 0, 1+4*alpha/3), (0, 1, alpha)):
                static = 2*plane_ray(w, F(0), b, d)[0]
                inertia = static - 2*plane_ray(w, F(1), b, d)[0]
                self.assertEqual((static, inertia), (stiffness, w))
                self.assertTrue(0 < static/inertia < 1)
                self.assertNotEqual(inertia, w-pc)
            k = alpha/w
            a2, a3 = plane_ray(w, k, 1, 0)
            cross = plane_ray(w, k, 1, 1)[1]-a3
            bound = -cross/(2*a2)
            self.assertEqual(normal_flux(w, k, bound), 0)
            self.assertNotEqual(normal_flux(w, k, 0), 0)
            beta = -bound-k/2
            self.assertEqual(beta, k*(w+3*alpha)/(6+2*alpha))
            self.assertTrue(bound < 0 < beta)
            self.assertEqual(beta+k/2, -bound)  # lab labels, not proper density
            # The original μ=αs² adds a cubic -α b d² and flips the result.
            self.assertGreater(-(cross-alpha)/(2*a2), 0)

    def test_nonuniform_r1(self):
        # Rest jet s=1, P=I, B=γ⁻¹ diagonal. Factor out G=exp(-2αΦ)>0:
        # every suffix _g is the coefficient of G, never an evaluation at G=1.
        y = F(5, 4)
        b = (y, 1/y, F(1))
        dev = tuple(x-sum(b)/3 for x in b)
        tau = F(3)
        rate = tuple(d/(tau*x) for x, d in zip(b, dev))
        self.assertEqual(a.dot(b, rate), 0)
        loss_g = alpha*a.dot(dev, dev)/(2*tau)
        self.assertGreater(loss_g, 0)
        # Dγ alone, then including a compressive diagonal velocity gradient.
        for l in (zero, (F(-1, 3), F(1, 4), F(-1, 7))):
            theta = F(sum(l))
            db = tuple(2*(v-theta/3)*x-x*x*r for x, v, r in zip(b, l, rate))
            dq_g = -alpha*sum(db)  # q_s(1,Φ)=0
            heat_g = alpha*dev[0]  # χ=G α dev B_xx makes the x inertia w
            de_g = -heat_g*theta - pc*dq_g + loss_g
            div_flux_g = sum((heat_g-alpha*d)*v for d, v in zip(dev, l))
            self.assertEqual(de_g+div_flux_g, 0)  # constant terms ±w θ cancel
            self.assertNotEqual(de_g-loss_g+div_flux_g, 0)
            if not theta:
                self.assertEqual(pc*dq_g, loss_g)  # frozen total cost at held strain
        # ∂x ln y=1, ∂xχ=G/9, ∂x s=0. Differentiate the full pressure
        # s e_s - e and the deviator, and solve momentum from S_xx directly.
        grad = (y, -1/y, 0)
        dxq_g = -alpha*sum(grad)
        dxx = grad[0]-sum(grad)/3
        force_g = -dxq_g*(pc-alpha*dev[0])+alpha*dxx
        self.assertNotEqual(force_g, 0)
        for w in W:
            acc_g = force_g/w
            dx_heat = F(1, 9)
            dp_g = dx_heat-(dx_heat-pc*dxq_g)
            dsxx_g = dp_g-alpha*(dxq_g*dev[0]+dxx)
            self.assertEqual(w*acc_g+dsxx_g, 0)
            self.assertNotEqual((w-pc)*acc_g+dsxx_g, 0)
            self.assertNotEqual(w*acc_g+dsxx_g-dp_g, 0)

    def test_pp_wave_witnesses(self):
        n, pol = (1, 0, 0), (0, 1, 0)
        h = F(1, 50)
        ell = medium.c*medium.tp
        # Two x-uniform patches require incompatible single integration modes.
        required = []
        for slope in (h, -h):
            z, dz = wave.plane(medium, n, pol, (h, -slope, 0), (h, slope, 0))
            x, dx = wave.jets(medium, z, dz)
            self.assertEqual(z.omega, zero)
            self.assertTrue(all(d.q == 0 and d.slip == d.omega == zero for d in dz[1:]))
            self.assertNotEqual(dz[0].q, 0)
            required.append(dz[0].q*alpha/(4*h))
            self.assertEqual(required[-1], -z.slip[1]/ell)
            self.assertEqual(wave.divergence(tuple(wave.wave(medium, x, j) for j in dx)),
                             (0, 0, 0, 0))
        self.assertNotEqual(*required)
        for left in (zero, (0, h, 0)):
            z, dz = wave.plane(medium, n, pol, (0, h, 0), left)
            x, _ = wave.jets(medium, z, dz)
            ew = wave.energy(wave.wave(medium, x))
            load = wave.ledger_load(medium, z)
            self.assertNotEqual(ew, load)
            self.assertGreater(ew, 0)
            if left == zero:
                self.assertEqual(ew, alpha**2*load)
            else:
                self.assertEqual((load, z.q), (0, 1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
