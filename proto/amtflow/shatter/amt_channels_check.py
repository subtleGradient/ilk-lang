"""Exact manufactured checks and counterexamples. Run with Python 3, no NumPy."""
from fractions import Fraction as Q
from hashlib import sha1
from pathlib import Path
import unittest

import amt_channels as a


PINS = {
    "AsymmetricTensor/Asymmetric Tensor Preprint.tex": "03763aebdefad695680bbf4619936bdbfe4d0572",
    "AsymmetricTensor/Asymmetric Tensor v6.1.lean": "34f36f42af1ebccc5096e3d94111782e340b14fc",
    "AsymmetricTensor.lean": "60caf99e178f50672b4fa911d21158b955680268",
    "AsymmetricTensor/FieldCalculus.lean": "e03526a7e008ec069641a4bd58e4aab27bcab5db",
    "Cavitation Mechanics/Cavitation Mechanics.tex": "47f8eb0ef90a773e2dd4dbacdae79758ca5af074",
    "Nuclear Geometry/Nuclear Geometry.tex": "6fb210e54f7fbbb2439cbecc021977f9052f53aa",
}

# Rational test units exercise the factors of c, t_p and P_c.
m = a.Medium(c=3, rho=2, alpha=Q(1, 137), tp=2)
c, pc, alpha, ell = m.c, m.pc, m.alpha, m.c*m.tp
zero = (0, 0, 0)
vacuum = a.Fields(0, zero, zero, 0, zero, zero)
origin = a.matrix(lambda i, j: 0)
delta = Q(1, 1000)


def scale(k, v):
    return tuple(k*x for x in v)


def plus(v, w):
    return tuple(x+y for x, y in zip(v, w))


def determinant(u):
    if len(u) == 1:
        return u[0][0]
    return sum((-1)**i*x*determinant(tuple(row[:i]+row[i+1:] for row in u[1:]))
               for i, x in enumerate(u[0]))


def boost(h):
    """Rest vectors -> lab vectors. h = γβ/(γ+1) keeps entries rational."""
    h2 = a.dot(h, h)
    if h2 >= 1:
        raise ValueError("non-timelike")
    v = (1, *h)
    return a.matrix(lambda i, j: a.ETA[i][j] + Q(2*v[i]*v[j], 1-h2))


def packet(sign, right, left):
    """Plane solution jets: right/left are profile, first and second derivatives
    in (x ∓ ct)/ell. β = y, λ = sign*(right + left), V = -right' + left'.
    """
    p, dp, ddp = right
    g, dg, ddg = left
    v = dg-dp
    f = a.Fields(0, zero, (0, v, 0), sign*(p+g), (sign*(dp+dg)/ell, 0, 0), (0, 1, 0))
    d0 = a.Fields(0, zero, (0, (ddp+ddg)/ell, 0), sign*v/ell,
                  (sign*(ddg-ddp)/ell**2, 0, 0), zero)
    dx = a.Fields(0, zero, (0, (ddg-ddp)/ell, 0), f.dl[0],
                  (sign*(ddg+ddp)/ell**2, 0, 0), zero)
    z = a.forward(m, f)
    return z, tuple(a.tangent(m, f, d) for d in (d0, dx, vacuum, vacuum))


def pp_balance(z, dz):
    return a.balance(m, tuple(a.transform(a.ETA, a.combine(pc, a.lower(m, z, d), 0, origin))
                              for d in dz))


class ChannelAudit(unittest.TestCase):
    def test_pinned_sources(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in PINS.items():
            data = (root / path).read_bytes()
            blob = b"blob %d\0" % len(data) + data
            self.assertEqual(sha1(blob).hexdigest(), expected, path)

    def test_dressing_and_clebsch(self):
        k = (2, 1, 2)
        l, v = scale(Q(1, 20), k), scale(Q(1, 40), (1, 2, -2))
        f = a.Fields(Q(3, 10), l, v, Q(1, 10), scale(Q(1, 50), (2, -1, 1)),
                     scale(Q(1, 5), (1, 3, 1)))
        for chi in (0, Q(7, 12), -11):
            split = a.split_mode(k, plus(l, scale(chi, k)), plus(v, scale(-chi, k)))
            self.assertEqual(split, (l, v))
        with self.assertRaises(ValueError):
            a.split_mode(zero, l, v)
        with self.assertRaises((TypeError, ValueError)):
            a.forward(m, f._replace(db=None))
        z = a.forward(m, f)
        self.assertEqual(z.omega, scale(Q(1, 250), (-4, -1, 7)))
        self.assertEqual(1-z.q, Q(1, 80) + 137*(Q(9, 1600)+Q(11, 2500))/9)
        self.assertEqual(f.lam**2*a.dot(z.omega, z.omega)/a.dot(f.dl, f.dl), Q(11, 2500))
        self.assertEqual(a.forward(m, f._replace(lam=2*f.lam, dl=scale(2, f.dl),
                                                db=scale(Q(1, 2), f.db))), z)
        # dλ = 0 need not imply λ dβ = 0. Opposite rotational velocities
        # can even give the identical U.
        r = a.forward(m, vacuum._replace(lam=Q(1, 20), db=(0, 1, 0)))
        self.assertEqual(r.omega, zero)
        self.assertEqual(1-r.q, Q(137, 3600))
        self.assertEqual(r, a.forward(m, vacuum._replace(lam=Q(-1, 20), db=(0, 1, 0))))
        # Same total velocity and same zero wedge, but now longitudinal.
        l_only = a.forward(m, vacuum._replace(longitudinal=(0, Q(1, 20), 0)))
        self.assertEqual(1-l_only.q, Q(1, 3600))
        tilted = a.forward(m, f._replace(dl=plus(f.dl, f.db)))
        self.assertEqual(tilted, z)  # parallel gradient is invisible to the wedge

    def test_frame_reconstruction_and_faces(self):
        # All six skew entries nonzero, including normal slip.
        f = a.Fields(0, (delta, 0, 0), scale(delta, (1, 2, 3)), delta,
                     scale(delta, (2, -1, 1)), (1, 3, 1))
        z = a.forward(m, f)
        u = a.lower(m, z)
        j = a.current(m, u)
        e = pc*(1-z.q)
        h = pc*(1/z.q-1)
        self.assertEqual(j[0][0], e)
        self.assertEqual(a.face(m, j, (1, 0, 0), 1), (
            -pc*alpha*delta-e, h-pc*alpha*delta/c**2,
            -pc*alpha*(m.tp*7*delta+2*delta/c**2),
            -pc*alpha*(m.tp*delta+3*delta/c**2)))
        self.assertEqual(a.reconstruct(m, u), z)
        with self.assertRaises(ValueError):
            a.reconstruct(m, a.combine(1, u, 1, a.ETA))
        with self.assertRaisesRegex(ValueError, "slip"):
            a.lower(m, z._replace(q=1))
        for hvec in ((Q(1, 3), 0, 0), (Q(1, 4), -Q(1, 6), Q(1, 3))):
            l = boost(hvec)
            self.assertEqual(a.transform(l, a.ETA), a.ETA)
            cov = a.transform(a.ETA, l)  # symmetric pure boost -> inverse transpose
            lab = a.transform(cov, u)
            # Independent assembly from lab covectors: remove nonzero rest-time
            # derivatives of the potentials with h_μ^ν before wedging.
            velocity = tuple(row[0] for row in l)
            lowered = (-velocity[0], *velocity[1:])

            def projected(v):
                lab_v = tuple(a.dot(row, v) for row in cov)
                return plus(lab_v, scale(a.dot(velocity, lab_v), lowered))

            dl = projected((2, *f.dl))
            db = projected((-1, *f.db))
            slip = projected((0, *f.slip))
            assembled = a.matrix(lambda i, k: a.ETA[i][k]/z.q + (1/z.q-z.q)*lowered[i]*lowered[k]
                                 + alpha/c*(lowered[i]*slip[k]-lowered[k]*slip[i])
                                 - alpha*m.tp*(dl[i]*db[k]-dl[k]*db[i]))
            self.assertEqual(lab, assembled)
            self.assertEqual(a.reconstruct(m, a.transform(l, lab)), z)
            self.assertEqual(a.contract(lab, lab), a.contract(u, u))
            self.assertEqual(a.current(m, lab), a.transform(l, j))
            self.assertNotEqual(-lab[0][0], z.q)
            self.assertNotEqual(lab[0][1:], u[0][1:])
            self.assertEqual(a.current(m, a.transform(cov, a.lower(m, a.forward(m, vacuum)))), origin)
        # Carry the plane too: the transformed conormal must be renormalized
        # to spatial length 1 for flux per lab coordinate area and time.
        l = boost((Q(1, 3), 0, 0))
        beta, gamma = Q(3, 5), Q(5, 4)
        for s in (0, 1, -2):
            energy, *mom = a.face(m, j, (1, 0, 0), s)
            transported = tuple(a.dot(row, (energy/c, *mom)) for row in l)
            norm = gamma*(1+beta*s/c)
            speed = (s+beta*c)/(1+beta*s/c)
            self.assertEqual(a.face(m, a.transform(l, j), (1, 0, 0), speed),
                             (c*transported[0]/norm, *scale(1/norm, transported[1:])))

    def test_first_order_signs_and_recoil(self):
        # p(z) = δ z², g(w) = δ w³, evaluated at x=ell, t=0.
        for sign in (-1, 1):
            z, dz = packet(sign, scale(delta, (1, 2, 2)), scale(delta, (1, 3, 6)))
            da = tuple(a.skew(m, d) for d in dz)
            k = delta**2/(alpha*c**2)
            self.assertEqual(z.q, 1-5*k)
            self.assertEqual((dz[0].q, dz[1].q), (-20*k/ell, -28*k/ell))
            # This wedge is neither dV nor d(V+R).
            self.assertEqual(z.omega[2], sign*5*delta/ell)
            self.assertEqual(dz[1].slip[1], 4*delta/ell)
            scale1 = alpha*delta/(c*ell)
            cyclic = da[0][1][2]+da[1][2][0]+da[2][0][1]
            self.assertEqual(cyclic, (1-sign)*4*scale1)
            self.assertEqual(a.balance(m, da).residual()[2], -(1+sign)*8*scale1)
            b = pp_balance(z, dz)
            self.assertEqual(b.incoming_power, 0)
            self.assertEqual(b.force, (-28*pc*k/(ell*z.q**2), sign*8*pc*scale1, 0))
            self.assertEqual(b.residual(), (20*c*pc*k/ell, 28*pc*k/(ell*z.q**2),
                                            (1-sign)*8*pc*scale1, 0))
            # PROPOSED AC-W1, applied side by side including the wrong-sign control.
            skew = a.skew(m, z)
            wave = a.balance(m, tuple(a.proposed_wave1(m, skew, d) for d in da))
            self.assertEqual(wave.residual() == (0, 0, 0, 0), sign == 1)
            jw = a.proposed_wave1(m, skew)
            self.assertEqual(jw[0][0], 26*pc*k)
            self.assertEqual(a.face(m, jw, (1, 0, 0), 1)[:2],
                             ((-10*sign*c-26)*pc*k, (26+Q(10*sign, c))*pc*k))

    def test_constant_load_control(self):
        # Right mover p=δ sin z at sin z=3/5. Nonzero V, Ω and derivatives.
        z, dz = packet(1, scale(delta/5, (3, 4, -3)), zero)
        self.assertEqual(1-z.q, delta**2/(alpha*c**2))
        self.assertEqual(pp_balance(z, dz).residual(), (0, 0, 0, 0))
        self.assertNotEqual(pp_balance(z, dz).force[1], 0)
        # The wave's x power alone saturates c E_w. Keeping the skew
        # current causes a spacelike energy current even at weak load.
        jw = a.proposed_wave1(m, a.skew(m, z))
        self.assertEqual(jw[1][0], jw[0][0])
        self.assertNotEqual(jw[2][0], 0)
        self.assertGreater(sum(row[0]**2 for row in jw[1:]), jw[0][0]**2)

    def test_null_wave_connection(self):
        # Affine local right mover: constant A, □U=0, varying q. Both
        # first-order signs agree here. Evaluate LC(S) with η-raised J.
        z, dz = packet(1, (delta, delta, Q(0)), (Q(0),)*3)
        self.assertTrue(all(a.skew(m, d) == origin for d in dz))
        j = a.current(m, a.lower(m, z))
        conn = a.levi_civita_terms(z, dz, j)
        power, normal, *_ = pp_balance(z, dz).residual()
        q = z.q
        self.assertNotEqual(dz[0].q, 0)
        self.assertEqual(power/c + conn[0],
                         -pc*dz[0].q*(1+(1-q)/(2*q)+3*(1/q-1)/(2*q**3)))
        self.assertEqual(normal + conn[1],
                         pc*dz[1].q*(-1/q**2-(1/q-1)/(2*q)+q*(1-q)/2))

    def test_determinant_exclusion(self):
        # Coaxial as well as transverse E,B; test the full determinant,
        # not just the E·B=0 polynomial printed in PP §9.7.
        for v in ((0, 0, delta), (delta, 0, 0), (delta, 2*delta, 3*delta)):
            f = a.Fields(0, zero, v, delta, (1, 0, 0), (0, 1, 0))
            z = a.forward(m, f)
            e = scale(alpha/c, z.slip)
            b = scale(alpha*m.tp, z.omega)
            det = z.q**2 * determinant(a.lower(m, z))
            self.assertEqual(det, -1+a.dot(e, e)-z.q**2*(a.dot(b, b)-a.dot(e, b)**2))
            self.assertLess(det, 0)

    def test_singular_trace(self):
        for n in (1, 8, 32, 64):
            z = a.forward(m, vacuum._replace(v0=c*(1-Q(1, 2**n))))
            q = z.q
            u = a.lower(m, z)
            j = a.current(m, u)
            h = a.face(m, j, (1, 0, 0), 0)[1]
            self.assertEqual(q*h, pc*(1-q))
            # Corrections per unit nonzero C1 (v6.1) or χ (modular).
            corr = 2*(a.contract(u, u)-4)*u[1][1]
            modular = a.dot(u[1], tuple(a.ETA[i][i]*u[i][1] for i in range(4)))-1
            self.assertEqual(q**3*corr, 2*(3-4*q**2+q**4))
            self.assertEqual(q**2*modular, 1-q**2)
            self.assertEqual(a.transform(boost((Q(1, 3), 0, 0)), j)[2][2], h)
        for v0 in (c, c+1):
            with self.assertRaisesRegex(ValueError, "q="):
                a.forward(m, vacuum._replace(v0=v0))
        with self.assertRaisesRegex(ValueError, "q=0"):
            a.lower(m, a.Channels(0, zero, zero))


if __name__ == "__main__":
    unittest.main(verbosity=2)
