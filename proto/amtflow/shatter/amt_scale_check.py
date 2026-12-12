"""Exact controls for AMT-SCALE.md. Static variations and local tensors only."""
from fractions import Fraction as Q
from hashlib import sha1
from itertools import product
from math import comb
from pathlib import Path
from types import SimpleNamespace
import unittest

import amt_channels as a
import amt_connection as ac
import amt_wave_current as w
from amt_channels_check import PINS, alpha, boost, c, delta, ell, m, pc, plus, scale, zero


def norm2(v):
    return a.dot(v, v)


def spatial_trace(t):
    return sum(t[i][i] for i in (1, 2, 3))


def dilate(p, s, h):
    """At corresponding points: multiply λ and the longitudinal potential by h."""
    return a.Fields(0, scale(h/s, p.longitudinal), scale(h/s, p.slip),
                    h*p.lam, scale(h/s, p.dl), scale(1/s, p.db))


def trace_part(d):
    """PP symmetric trace excess / 4 and derivative with respect to deficit."""
    q = 1-d
    a.admissible(q)
    return (q*q + 3/q**2 - 4)/4, (3/q**3 - q)/2


def moment(poly, s):
    """Integral of a polynomial (ascending powers) over [-s,s]."""
    return sum(2*Q(x, i+1)*s**(i+1) for i, x in enumerate(poly) if i % 2 == 0)


def square(poly):
    out = [0]*(2*len(poly)-1)
    for i, x in enumerate(poly):
        for j, y in enumerate(poly):
            out[i+j] += x*y
    return out


def compact(s, h):
    """Exact ∫R², ∫Ω² and one open flux for the separable compact example."""
    f = [(-1)**(i//2)*comb(4, i//2)/s**i if i % 2 == 0 else 0 for i in range(9)]
    df = [i*f[i] for i in range(1, len(f))]
    i2, j = moment(square(f), s), moment(square(df), s)
    # R_y = h δ F(x/s) F(y/s) F(z/s) / s. Integrate ∂x R_y at z=0.
    amp = h*delta/s
    flux = amp*moment(f, s)*sum(x*s**(i+1)/(i+1) for i, x in enumerate(df))
    return amp**2*i2**3, 2*amp**2*i2**2*j, flux


def linear_connection(da, closure):
    """First-order Γ about rest: S₁=A₀=0. Solve the component equations."""
    p = SimpleNamespace(s=ac.ETA, inv=ac.ETA, ds=((0,)*4,)*4,
                        a=w.from_eb(zero, zero), da=da, lc=lambda *_: 0)
    return ac.connection(p, "PP-S", closure)


# Local jet; dλ, dβ are spatial, with all three wedge components active.
P = a.Fields(0, scale(delta, (1, 1, -1)), scale(delta, (2, -1, 1)),
             2*delta, scale(delta, (1, 2, 3)), (2, -1, 0))


class ScaleAudit(unittest.TestCase):
    def test_pinned_sources(self):
        root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
        for path, expected in PINS.items():
            data = (root / path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data) + data).hexdigest(), expected, path)

    def test_compact_flux(self):
        r, b, flux = compact(Q(1), Q(1))
        self.assertEqual(flux, -delta*Q(256, 315))
        self.assertEqual(b/r, Q(68, 7))
        for s in (Q(2, 3), Q(7, 4)):
            for h in (1, s, s*s, Q(5, 7)):
                self.assertEqual(compact(s, h), (s*h*h*r, h*h*b/s, h*flux))

    def test_dilation_and_gauge(self):
        z = a.forward(m, P)
        self.assertEqual(a.dot(P.dl, P.db), 0)
        self.assertEqual(P.lam**2*norm2(z.omega)/norm2(P.dl), P.lam**2*norm2(P.db))
        self.assertEqual(a.forward(m, P._replace(lam=3*P.lam, dl=scale(3, P.dl),
                                                  db=scale(Q(1, 3), P.db))), z)
        shear = P._replace(lam=P.lam+delta, dl=plus(P.dl, scale(delta, P.db)))
        remap = a.forward(m, shear)  # λ → λ + δβ where β=1
        self.assertEqual(a.skew(m, remap), a.skew(m, z))
        self.assertNotEqual(remap.q, z.q)
        for s in (Q(2, 3), Q(7, 4)):
            for h in (1, s, s*s):
                p = dilate(P, s, h)
                t = a.forward(m, p)
                self.assertEqual(1-t.q, (1-z.q)*(h/s)**2)
                self.assertEqual(t.omega, scale(h/s**2, z.omega))
                self.assertEqual(p.lam**2/norm2(p.dl), s*s*P.lam**2/norm2(P.dl))
        with self.assertRaisesRegex(ValueError, "subcritical"):
            a.forward(m, dilate(P, Q(1, 10000), 1))

    def test_independent_variations(self):
        # Differentiate the actual U contraction in both directions, including
        # the Jacobian, and compare with the two scalar first variations.
        z = a.forward(m, P)
        d = 1-z.q
        e, b = w.eb(a.skew(m, z))
        f, fp = trace_part(d)
        u = a.lower(m, z)
        density = (a.contract(u, u)-4)/4
        ds = a.Fields(0, scale(-1, P.longitudinal), scale(-1, P.slip),
                      0, scale(-1, P.dl), scale(-1, P.db))
        dh = P._replace(db=zero)

        def variation(dp, jac):
            du = a.lower(m, z, a.tangent(m, P, dp))
            return jac*density + a.contract(u, du)/2

        self.assertEqual(variation(ds, 3), 3*f-2*d*fp-(norm2(b)+norm2(e))/2)
        self.assertEqual(variation(dh, 0), 2*d*fp+norm2(b)-norm2(e))
        self.assertEqual(variation(ds, 3)+variation(dh, 0),
                         3*f+norm2(b)/2-3*norm2(e)/2)
        self.assertGreater(variation(dh, 0), 0)
        d = Q(1, 10)
        f, fp = trace_part(d)
        self.assertEqual((3*f-2*d*fp)/d, Q(6197, 9720))

    def test_spatial_virial(self):
        z = a.forward(m, P)
        e, b = w.eb(a.skew(m, z))
        q = z.q
        for h in (zero, (Q(1, 4), Q(-1, 3), Q(1, 7))):
            frame = boost(h)
            u = a.transform(frame, a.lower(m, z))
            speed2 = norm2(frame[0][1:])  # squared spatial four-velocity
            invariant = a.contract(u, u)-4
            self.assertGreaterEqual(invariant, (4-2*alpha**3)*(1-q)+2*norm2(b))
            linear = a.current(m, u)
            self.assertEqual(spatial_trace(linear)-linear[0][0], pc*(1-q)*(3/q-1))
            for c1 in (0, pc):
                j = a.combine(1, linear, 2*c1*invariant, w.raise2(u))
                self.assertEqual(spatial_trace(j),
                                 (pc+2*c1*invariant)*(3/q+(1/q-q)*speed2)-3*pc)
                self.assertGreater(spatial_trace(j), 0)
            field = a.transform(frame, a.skew(m, z))
            self.assertEqual(spatial_trace(w.maxwell(field)), w.maxwell(field)[0][0])
            self.assertEqual(spatial_trace(w.linear(m, field)), 0)
        # Modular χ term: opposite magnetic sign. Do not transfer the proof.
        u = a.lower(m, z)
        correction = sum(u[i][k]*ac.ETA[k]*u[k][i] for i in (1, 2, 3) for k in ac.I)-3
        self.assertEqual(correction, 3*(1/q**2-1)+norm2(e)-2*norm2(b))

    def test_four_wedge_charge(self):
        # A = -α t_p d₄λ ∧ d₄β. Current of a label remap generated by λβ.
        def charges(s):
            x = scale(1/s, (1, 2, 3, 4))
            y = scale(1/s, (2, -1, 0, 3))
            field = a.matrix(lambda i, j: -alpha*m.tp*(x[i]*y[j]-y[i]*x[j]))
            j = w.maxwell(field)
            df = plus(scale(2, x), scale(3, y))
            label = a.dot(w.raise2(field)[0], df)
            angular = a.wedge(scale(s, (1, 0, 2)), j[0][1:])
            return s**3*j[0][0], s**3*label, scale(s**3, angular)

        energy, label, angular = charges(Q(1))
        self.assertNotEqual(label, 0)
        self.assertNotEqual(angular, zero)
        self.assertEqual(charges(Q(5, 2)), (Q(2, 5)*energy, label, angular))

    def test_connection_recoil(self):
        # Non-null vacuum first jet, including time derivatives; neither index
        # trace nor cyclic closure can be dropped by convention.
        e, b = (1, 2, 3), (-1, 4, 2)
        de = ((2, 1, 4), (0, -4, 6), (1, 3, 2))
        db = ((0, -1, 1), (5, 1, 2), (-3, 0, -1))

        def curl(d):
            return d[1][2]-d[2][1], d[2][0]-d[0][2], d[0][1]-d[1][0]

        da = [w.from_eb(scale(-1, curl(db)), curl(de))]
        da.extend(w.from_eb(x, y) for x, y in zip(de, db))
        self.assertEqual(w.cyclic(da), (0,)*4)
        self.assertEqual(w.divergence([w.raise2(x) for x in da]), (0,)*4)
        upper = w.raise2(w.from_eb(e, b))
        for closure in ("metric", "half"):
            g = linear_connection(da, closure)
            for j in ac.I:
                self.assertEqual(sum(g[i, i, j] for i in ac.I), 0)
            for j in (1, 2, 3):
                recoil = sum(g[j, i, k]*upper[i][k] for i, k in product(ac.I, repeat=2))
                self.assertEqual(recoil, a.dot(b, db[j-1])-a.dot(e, de[j-1]))
                self.assertNotEqual(recoil, 0)

    def test_spin_contact(self):
        # A closed static magnetic Fourier symbol, k·b=0 but curl b ≠ 0.
        k, b = (1, 2, 3), (1, -2, 1)
        da = [w.from_eb(zero, scale(i, b)) for i in (0, *k)]
        self.assertEqual(w.cyclic(da), (0,)*4)
        g = linear_connection(da, "metric")
        i3 = range(1, 4)
        for r, i, j in product(i3, repeat=3):
            self.assertEqual(g[r, i, j], da[i][r][j])
        swap = sum(g[r, i, j]*g[r, j, i] for r, i, j in product(i3, repeat=3))
        trace = sum(sum(g[r, i, i] for i in i3)**2 for r in i3)
        self.assertEqual(swap, trace)
        self.assertGreater(trace, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
