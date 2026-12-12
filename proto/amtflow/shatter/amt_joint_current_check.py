"""Exact checks for AMT-JOINT-CURRENT.md. Standard library only, no tolerance."""
from fractions import Fraction as Q
from hashlib import sha1
from math import isqrt
from pathlib import Path
import unittest

import amt_channels as a
import amt_joint_current as j
import amt_wave_current as w
from amt_channels_check import PINS, boost

M, PC, ALPHA, KAPPA = j.M, j.PC, j.ALPHA, j.KAPPA
ELL = Q(M.c*M.tp)
REST = (1, 0, 0, 0)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
N2, P2 = (Q(2, 3), Q(1, 3), Q(2, 3)), (Q(1, 3), Q(2, 3), Q(-2, 3))
FLAT = (0, 0, 0)
DELTA = Q(1, 1000)
NORMAL, OBLIQUE = (1, 0), (Q(4, 5), Q(3, 5))
H = 1-Q(1, 2**20)
IMPEDANCES = (Q(1, 100), 1, 100)

PP = "AsymmetricTensor/Asymmetric Tensor Preprint.tex"
CM = "Cavitation Mechanics/Cavitation Mechanics.tex"
NG = "Nuclear Geometry/Nuclear Geometry.tex"
LINES = {
    (PP, 159): "micropolar Cosserat continuum",
    (PP, 269): r"\Sigma_{\mu\nu}^{(vac)} = -P_c \eta_{\mu\nu}",
    (PP, 1004): "internal Clebsch spin tensor",
    (PP, 1854): r"targets the 4D spacetime divergence of the antisymmetric matrix ($\partial_\mu A^{\mu i} = 0$)",
    (CM, 142): r"static confinement pressure $P_c$",
    (CM, 1145): r"K_{local}(r) = 2 P_{static}(r)",
    (NG, 637): r"Maxwell--vorticity stress",
    (NG, 639): r"-P_c\sqrt{1 - \frac{\Delta P(\boldsymbol{\xi}_\tau, \mathbf{v})}{P_c}}\,\mathbf{I}",
    (NG, 650): r"\Phi\Big|_{\Gamma_a} = V_{0,a} + \Phi_{\mathrm{mot},a}",
    (NG, 651): r"\boldsymbol{\sigma}_{\mathrm{tot}}\cdot\hat{\mathbf{n}}_{\mathrm{out}}\Big|_{\Gamma_a} = \mathbf{0}",
    (NG, 1585): r"isotropic static tension $\mathbb{T}_c = -P_c$",
}


def clebsch(n, pol, right, left):
    z, dz = w.plane(M, n, pol, right, left)
    return w.jets(M, z, dz)


def superpose(*states):
    return w.add(*(s[0] for s in states)), tuple(w.add(*(s[1][k] for s in states)) for k in range(4))


JETS = {
    "right": clebsch(X, Y, w.scale(DELTA, (1, 2, 2)), FLAT),
    "left": clebsch(X, Y, FLAT, w.scale(DELTA, (1, 3, 6))),
    "counter skew": clebsch(N2, P2, w.scale(DELTA, (1, 2, 2)), w.scale(DELTA, (1, 3, 6))),
    "crossing": superpose(clebsch(X, Y, w.scale(DELTA, (1, 2, 2)), FLAT),
                          clebsch(Y, Z, FLAT, w.scale(DELTA, (1, 3, 6)))),
}


def observer(h):
    return REST if h is None else tuple(row[0] for row in boost(h))


def causal(jt, xi):
    if any(isinstance(v, float) for row in jt for v in row) or any(isinstance(v, float) for v in xi):
        raise TypeError("float leaked into an exact check")
    return (w.future_causal(w.observer_current(jt, xi))
            and w.future_causal(w.observer_density(jt, xi)))


def conversion(z_a, z):
    return 4*z_a*z/(z_a+z)**2


class JointCurrentAudit(unittest.TestCase):
    def test_sources(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in PINS.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)
        for (path, line), text in LINES.items():
            lines = (root / path).read_text(encoding="utf-8").splitlines()
            self.assertIn(text, lines[line-1], (path, line))

    def test_one_background(self):
        # SC-1 = dilute part m s plus a stiff part with e = p = P_c s².
        # At s = 1 the stiff part is PP 269 read with NG's Cauchy sign.
        for m in j.DILUTE.values():
            for h in ((0, 0, 0), (Q(1, 3), 0, 0), (Q(1, 4), -Q(1, 6), Q(1, 3))):
                u = j.four_velocity(h)
                for s in (Q(1, 20), 1, 2):
                    e, p, _ = j.sc1(m, s)
                    self.assertEqual(j.fluid(e, p, u),
                                     w.add(j.fluid(m*s, 0, u), j.fluid(PC*s*s, PC*s*s, u)))
                e, p, _ = j.sc1(m, 1)
                self.assertEqual(j.fluid(e, p, u), w.add(j.fluid(m, 0, u), j.cauchy_offset(u)))
                # The two readings of PP 269 differ by a pure pressure 2P_c.
                diff = w.add(j.cauchy_offset(u), w.times(-1, j.lambda_offset()))
                self.assertEqual(diff, w.times(2*PC, w.add(a.ETA, a.matrix(lambda r, c: u[r]*u[c]))))
        # Rest (e, p): one count with NG/CM's sign, or P_c counted twice.
        for m in j.DILUTE.values():
            e, p, _ = j.sc1(m, 1)
            self.assertEqual((e, p), (m+PC, PC))
            both = w.add(j.fluid(e, p, REST), j.lambda_offset())
            self.assertEqual((both[0][0], both[1][1]), (m+2*PC, 0))
        self.assertEqual((j.lambda_offset()[0][0], j.lambda_offset()[1][1]), (PC, -PC))
        self.assertEqual((j.cauchy_offset(REST)[0][0], j.cauchy_offset(REST)[1][1]), (PC, PC))

    def test_t1_prime(self):
        # Threshold: only the dilute part pays for P_c A.
        for name, m in j.DILUTE.items():
            star = ALPHA*PC/m
            self.assertEqual(j.margin(*j.sc1(m, star)[:2]), 0, name)
            self.assertGreater(j.margin(*j.sc1(m, 2*star)[:2]), 0)
            self.assertLess(j.margin(*j.sc1(m, star/2)[:2]), 0)
            e, p, _ = j.sc1(m, Q(1, 7))
            self.assertEqual(j.margin(e+PC, p-PC), j.margin(e, p) + 2*KAPPA*PC)
        self.assertEqual(j.margin(PC, -PC, kappa=PC/2), 0)          # AC-W2 T1 recovered
        self.assertLess(j.margin(*j.sc1(0, 1)[:2]), 0)              # m = 0: no linear term
        # Algebraic witness: e′ = αŷ (x = a/κ), b′ = 0, material moving at
        # 4/5 along -ŷ, i.e. along the linear flux.
        x_alg = w.from_eb((0, ALPHA, 0), FLAT)
        u_alg = j.four_velocity((0, -Q(1, 2), 0))
        beta = Q(4, 5)
        for s, ok in ((Q(1, 200), False), (Q(1, 100), True)):
            e, p, _ = j.sc1(PC, s)
            jt = j.joint(e, p, u_alg, x_alg, linear=True)
            flow = w.observer_current(jt, REST)
            gap = flow[0] + flow[2]                  # flux is along -ŷ only
            self.assertEqual((flow[1], flow[3]), (0, 0))
            self.assertEqual(gap, (e+p)/(1+beta) - p - PC**2/(2*KAPPA))
            self.assertEqual(causal(jt, REST), ok, s)
            self.assertTrue(causal(j.joint(e, p, u_alg, x_alg, linear=False), REST))
        # Admissible witness: the metric-frame right mover e = εŷ, ε = αV with
        # V = 1/1000, seen by an observer moving into it with Doppler 4000/3.
        eps = ALPHA*DELTA
        self.assertLess(DELTA**2, ALPHA)
        h = Q(3997, 4003)
        x_obs = a.transform(boost((-h, 0, 0)), w.from_eb((0, eps, 0), (0, 0, -eps)))
        xx = 4*ALPHA/3
        self.assertEqual(x_obs, w.from_eb((0, xx, 0), (0, 0, -xx)))
        u_adm = j.four_velocity((Q(2, 5), -Q(3, 10), 0))
        for s, ok in ((Q(1, 200), False), (Q(1, 100), True)):
            e, p, _ = j.sc1(PC, s)
            self.assertEqual(causal(j.joint(e, p, u_adm, x_obs, linear=True), REST), ok, s)
            self.assertTrue(causal(j.joint(e, p, u_adm, x_obs, linear=False), REST))
            self.assertTrue(causal(j.joint(e, p, u_adm, x_obs, linear=True,
                                           offset=j.lambda_offset()), REST))
        # The stiff part alone (PP 269, Cauchy sign) cannot carry P_c A.
        u_fast = j.four_velocity((0, -(1-Q(1, 2**10)), 0))
        self.assertFalse(causal(w.add(j.cauchy_offset(u_fast), j.field(x_alg, True)), REST))
        # Inside the window: causal for fast material, fast observers, all fields.
        fields = [x_alg, x_obs] + [jet[0] for jet in JETS.values()]
        for m, s in ((PC, Q(1, 100)), (PC, 1), (2*PC, 1), (2*PC, Q(1, 50))):
            e, p, _ = j.sc1(m, s)
            self.assertGreater(j.margin(e, p), 0)
            for hu in ((0, 0, 0), (0, -H, 0), (H, 0, 0), w.scale(H, P2)):
                u = j.four_velocity(hu)
                for x in fields:
                    for linear in (True, False):
                        jt = j.joint(e, p, u, x, linear)
                        for ho in (None, (-H, 0, 0), w.scale(H, N2)):
                            self.assertTrue(causal(jt, observer(ho)), (m, s, hu, ho))

    def test_bulk_momentum_and_slip_versus_material(self):
        # Uniform moving SC-1 plus field jets: the joint divergence vanishes,
        # both directions, superposed and crossing, with or without P_c A.
        u = j.four_velocity((Q(1, 3), -Q(1, 4), 0))
        e, p, _ = j.sc1(PC, 1)
        for name, (x, dx) in JETS.items():
            for linear in (True, False):
                self.assertEqual(w.divergence(tuple(j.field(x, linear, dx=d) for d in dx)),
                                 (0, 0, 0, 0), name)
            self.assertTrue(causal(j.joint(e, p, u, x, True), REST))
        # Slip cannot be the material velocity: the transverse speeds differ.
        for m in j.DILUTE.values():
            for s in (Q(1, 20), 1, 2):
                e, p, mu = j.sc1(m, s)
                self.assertEqual(mu/(e+p), ALPHA*s/(m+s))
                self.assertLess(mu/(e+p), 1)
        # Distinct inertias: slip momentum αρ/2 · V (with P_c A) versus w v.
        x = JETS["right"][0]
        self.assertEqual(w.momentum(M, w.linear(M, x)), w.scale(ALPHA/2, w.slip(M, x)))
        twice = w.times(2, x)
        self.assertEqual(j.field(twice, False), w.times(4, j.field(x, False)))
        # Slip is a frame-dependent reading of A; the field current is not.
        b_only = w.from_eb(FLAT, (0, 0, ALPHA*DELTA))
        drift = j.four_velocity((0, Q(1, 3), 0))
        self.assertEqual(j.material_slip(b_only, REST), (0, 0, 0, 0))
        self.assertNotEqual(j.material_slip(b_only, drift), (0, 0, 0, 0))
        self.assertEqual(j.material_slip(b_only, drift)[1], -drift[2]*ALPHA*DELTA)
        # A metric-frame no-slip law turns uniform tangential drift into slip;
        # a material-frame PEC face is satisfied by A = 0.
        u_drift = j.four_velocity((0, Q(1, 21), 0))
        wy = u_drift[2]/u_drift[0]
        self.assertEqual(wy, Q(21, 221))
        zero = w.from_eb(FLAT, FLAT)
        self.assertEqual(j.LAWS["no-slip"](zero, wy), -wy)
        self.assertEqual(j.material_slip(zero, u_drift), (0, 0, 0, 0))
        held = w.from_eb((0, ALPHA*wy, 0), FLAT)
        self.assertEqual(j.LAWS["no-slip"](held, wy), 0)
        self.assertEqual(w.energy(j.field(held, False)), PC*ALPHA*wy**2/2)
        seen = j.material_slip(held, u_drift)
        self.assertEqual(w.minkowski(seen), (ALPHA*wy)**2)   # slip w in the material frame

    def test_void_face_energy(self):
        za = PC*ALPHA
        for cos, sin in (NORMAL, OBLIQUE):
            for zt in IMPEDANCES:
                for law in ("A-traction-free", "no-slip", "PEC"):
                    f = j.te_face(law, DELTA*ALPHA, cos, sin, zt, linear=True)
                    self.assertEqual(f["traction_A"], zt*f["v"])
                    self.assertEqual(f["D_s"], f["traction_A"]*(f["slip"]-f["v"]))
                    self.assertEqual(f["power_A"], f["traction_A"]*f["slip"])
                    self.assertEqual(f["D_s"] == 0, law != "PEC", (law, zt))
                pec = j.te_face("PEC", DELTA*ALPHA, cos, sin, zt, linear=True)
                self.assertEqual(pec["D_s"], -(2*PC*cos*DELTA*ALPHA)**2/zt)
                for zeta in (Q(1, 10), 1, 10):
                    f = j.te_face(j.friction(zeta), DELTA*ALPHA, cos, sin, zt, linear=True)
                    self.assertEqual(f["D_s"], zeta*(f["slip"]-f["v"])**2)
                    self.assertGreater(f["D_s"], 0)
                # No-slip conversion: incident = reflected + material.
                e_in = DELTA*ALPHA
                f = j.te_face("no-slip", e_in, cos, sin, zt, linear=True)
                incident = KAPPA*cos*e_in**2
                self.assertEqual(incident, -f["power_mat"] + KAPPA*cos*f["R"]**2)
                self.assertEqual(-f["power_mat"]/incident, conversion(za*cos, zt))
        # SC-1 rest shear impedance √(μw): bracket the no-slip conversion.
        expected = {"SC-1a": (Q(1302, 10000), Q(1304, 10000)), "SC-1b": (Q(1137, 10000), Q(1140, 10000))}
        for name, m in j.DILUTE.items():
            e, p, mu = j.sc1(m, 1)
            z2 = mu*(e+p)
            scale = 10**12
            lo = Q(isqrt(z2.numerator*scale**2//z2.denominator), scale)
            hi = lo + Q(1, scale)
            self.assertTrue(lo**2 <= z2 < hi**2)
            low, high = expected[name]
            self.assertTrue(low < conversion(za, hi) < conversion(za, lo) < high, name)

    def test_void_face_angular_momentum(self):
        e_in = DELTA*ALPHA
        cos, sin = OBLIQUE
        for zt in IMPEDANCES:
            laws = ["A-traction-free", "no-slip", "PEC"] + [j.friction(z) for z in (Q(1, 10), 1, 10)]
            for law in laws:
                f = j.te_face(law, e_in, cos, sin, zt, linear=True)
                self.assertEqual(f["b_n"], sin*(e_in+f["R"]))
                # b_n = 0 only for the PEC face, whose D_s is negative.
                self.assertEqual(f["b_n"] == 0, f["D_s"] < 0, (law, zt))
            for law in laws:
                f = j.te_face(law, e_in, 1, 0, zt, linear=True)
                self.assertEqual(f["b_n"], 0)
        # Static witness: uniform Clebsch vorticity b_z in a unit cube bounded
        # by void. With P_c A the material gains angular momentum while the
        # field's momentum density is zero; JC-1 gives no torque.
        bz = ALPHA*DELTA
        x = w.from_eb(FLAT, (0, 0, bz))
        self.assertEqual(w.momentum(M, j.field(x, True)), (0, 0, 0))
        self.assertEqual(j.box_torque(x, True), (0, 0, 2*PC*x[1][2]))
        self.assertEqual(j.box_torque(x, True), (0, 0, -2*PC*bz))
        self.assertEqual(j.box_torque(x, False), (0, 0, 0))
        # ∫b dV = ∮ x (b·n) dA on the cube: only the z faces carry b_n.
        self.assertEqual(Q(1, 2)*bz - Q(1, 2)*(-bz), bz)
        # PP 7.4's Clebsch localization: a = -α t_p λ dβ has da = A on the jets;
        # shifting λ by a constant leaves A, moves the face couple n∧a.
        right, left = w.scale(DELTA, (1, 2, 2)), w.scale(DELTA, (1, 3, 6))
        x, _ = clebsch(N2, P2, right, left)
        lam = right[0] + left[0]
        grad = w.scale((right[1]+left[1])/ELL, N2)
        for shift in (0, Q(1, 7)):
            pot = w.scale(-ALPHA*M.tp*(lam+shift), P2)
            dpot = [[-ALPHA*M.tp*grad[k]*P2[i] for i in range(3)] for k in range(3)]
            for r in range(3):
                for c in range(3):
                    self.assertEqual(dpot[r][c] - dpot[c][r], x[r+1][c+1])
            couple = tuple(-2*PC*(X[r]*pot[c] - X[c]*pot[r]) for r, c in ((1, 2), (2, 0), (0, 1)))
            if shift:
                self.assertNotEqual(couple, base)
            base = couple

    def test_jc1_faces_and_moving_mirror(self):
        e_in = DELTA*ALPHA
        for cos, sin in (NORMAL, OBLIQUE):
            for zt in IMPEDANCES:
                for law in ("PEC", "PMC"):
                    f = j.te_face(law, e_in, cos, sin, zt, linear=False)
                    self.assertEqual((f["v"], f["D_s"], f["traction_A"]), (0, 0, 0))
                    self.assertEqual(f["R"], -e_in if law == "PEC" else e_in)
                pec = j.te_face("PEC", e_in, cos, sin, zt, linear=False)
                self.assertEqual((pec["b_n"], pec["shear_xz"]), (0, 0))
                self.assertEqual(pec["normal_A"], 2*KAPPA*cos**2*e_in**2)
            # TM at the PEC face: no tangential radiation traction either.
            tm = j.field(j.tm_plane(e_in, e_in, cos, sin), False)
            self.assertEqual(w.eb(j.tm_plane(e_in, e_in, cos, sin))[0][2], 0)
            self.assertEqual((tm[1][2], tm[1][3]), (0, 0))
        # A PEC void face cannot hold SC-1's pressure with admissible slip:
        # p + κ(b_t² - e_n²)/2 = 0 needs |e_n|² ≥ 2αs², above α³ when s² > α²/2.
        for s, admissible in ((1, False), (ALPHA, False), (ALPHA/2, True)):
            e, p, _ = j.sc1(PC, s)
            need = 2*p/KAPPA
            self.assertEqual(need, 2*ALPHA*s*s)
            self.assertEqual(need <= ALPHA**3, admissible, s)
            en, bt = (Q(1, 3), Q(1, 5))
            pec_field = j.field(w.from_eb((en, 0, 0), (0, 0, bt)), False)
            self.assertEqual(pec_field[1][1], KAPPA*(bt**2-en**2)/2)
        # Moving PEC mirror: no energy flux in its frame; in the lab the field
        # power through the moving face equals radiation force times speed.
        x_m = j.te_plane(e_in, -e_in, 1, 0)
        jm = j.field(x_m, False)
        self.assertEqual(jm[1][0], 0)
        for h in (Q(1, 3), -Q(1, 2), Q(3, 5)):
            l = boost((h, 0, 0))
            lab = a.transform(l, jm)
            u = tuple(row[0] for row in l)
            n = tuple(x/l[1][1] for x in (-l[1][0], l[1][1], l[1][2], l[1][3]))
            speed = u[1]/u[0]
            self.assertEqual(n[0], -speed)
            power = sum(n[r]*lab[r][0] for r in range(4))
            force = sum(n[r]*lab[r][1] for r in range(4))
            self.assertNotEqual(force, 0)
            self.assertEqual(power, speed*force)
            ul = w.lower_vector(u)
            self.assertEqual(sum(n[r]*lab[r][c]*ul[c] for r in range(4) for c in range(4)), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
