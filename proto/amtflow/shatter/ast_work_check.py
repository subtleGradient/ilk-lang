"""W1: proper work and collision controls from Lorentzian Gram derivatives."""
from fractions import Fraction as F
from hashlib import sha1
import unittest

from law_inertia_check import (Jet, axes, dot, invariants, pc, pins, root,
                               variants, weights)


def gram(rows):
    return [[dot(a[1:], b[1:])+(-1)*a[0]*b[0] for a in rows] for b in rows]


def density(rows, coeff):
    return dot(coeff, invariants(gram(rows)))


def diff(rows, direction, coeff):
    return density([[Jet(x, y) for x, y in zip(r, d)]
                    for r, d in zip(rows, direction)], coeff)


def add(X, Y):
    return [[a+b for a, b in zip(x, y)] for x, y in zip(X, Y)]


def rank(a, k):
    return [[x*y for y in k] for x in a]


def pencil(rows, k, a, coeff):
    """Full three label Euler residual per unit profile curvature."""
    X = rank(a, k)
    def curvature(Y):
        return diff(rows, Y, coeff).ddx
    return [(curvature(add(X, Y))-curvature(X)-curvature(Y))/2
            for Y in (rank(b, k) for b in axes)]


def lab(rows, coeff):
    time = [r[0] for r in rows]
    e = density(rows, coeff)
    return (e-diff(rows, rank(time, [1, 0, 0, 0]), coeff).dx,
            -diff(rows, rank(time, [0, 1, 0, 0]), coeff).dx)


rest = [[F(0), *row] for row in axes]
right, left = [-1, 1, 0, 0], [1, 1, 0, 0]


class Work(unittest.TestCase):
    def test_sources(self):
        sources = dict(pins)
        sources["AsymmetricTensor/MatrixAlgebra.lean"] = "43268f9d9ec4f06ffbdeb3a4f2fa72ac4a34e1ba"
        for path, pin in sources.items():
            data = (root/path).read_bytes()
            self.assertEqual(sha1(b"blob %d\0" % len(data)+data).hexdigest(), pin)

    def test_drive(self):
        for w, mu in variants:
            e = w-pc
            for ratio in (F(1), F(7), F(101)):
                ch, sh = (ratio+1/ratio)/2, (ratio-1/ratio)/2
                # Fermi chart: reference rapidity, proper drive and lapse.
                for X in (F(-1), F(0), F(2)):
                    a = F(1, 3)
                    lapse = 1+a*X
                    self.assertGreater(lapse, 0)
                    u, n = [ch, sh], [sh, ch]
                    force = [w*a*x/lapse for x in n]
                    self.assertEqual(-u[0]*force[0]+u[1]*force[1], 0)
                    self.assertEqual(force[0], sh/ch*force[1])
                    # Time derivative of the current on a comoving slice,
                    # plus boundary pressure divergence d_X(lapse p n).
                    self.assertEqual([e*a*x+pc*a*x for x in n], [lapse*x for x in force])
                    rows = [[-sh, ch, 0, 0], *rest[1:]]
                    self.assertEqual(gram(rows), axes)
                    self.assertEqual(lab(rows, weights(w, mu)), (w*ch**2-pc, w*sh*ch))
                    self.assertEqual(ch**2-sh**2, 1)

    def test_collision(self):
        fast, stopped = (F(3), F(-3, 7)), (F(15, 7),)*2
        for w, mu in variants:
            coeff = weights(w, mu)
            excess = []
            for f, g in (fast, stopped, (F(3), F(0)), (F(0), F(-3, 7)),
                         (F(-1, 4), F(-1, 4)), (F(1, 4), F(-1, 4))):
                rows = add(add(rest, rank([f, 0, 0], right)), rank([g, 0, 0], left))
                for k in (right, left):
                    self.assertEqual(pencil(rows, k, axes[0], coeff), [0]*3)
                n, current = 1+f+g, f-g
                s2 = invariants(gram(rows))[0]
                self.assertEqual(s2, (1+2*f)*(1+2*g))
                self.assertEqual(s2, n*n-current**2)
                self.assertGreater(s2, 0)
                e = density(rows, coeff)
                stress = [diff(rows, [row if i == j else [0]*4
                                      for i, row in enumerate(rows)], coeff).dx-e
                          for j in range(3)]
                self.assertEqual(e, w-pc+w*(s2-1)/2)
                self.assertEqual(stress[0], pc+w*(s2-1)/2)
                self.assertEqual(stress[0]-stress[1], mu*(s2-1))
                self.assertEqual(stress[1], stress[2])
                energy, flux = lab(rows, coeff)
                excess.append(energy+pc-w*n)
                self.assertEqual(excess[-1], w*(f*f+g*g))
                self.assertEqual(flux-w*current, w*(f*f-g*g))
                if (f, g) == fast:
                    self.assertEqual(gram(rows), axes)
                    self.assertEqual(current/n, F(24, 25))
                if (f, g) == stopped:
                    self.assertEqual(current, 0)
                    self.assertEqual(n, F(37, 7))
                    self.assertEqual(excess[-1], w*(n-1)**2/2)
                if (f, g) in ((3, 0), (0, F(-3, 7))):
                    self.assertEqual(current/n, F(3, 4))
                    self.assertEqual(s2, 7 if f else F(1, 7))
            self.assertEqual(excess[0], excess[1])

    def test_shape_and_load(self):
        for w, mu in variants:
            stretch = F(3, 2)
            rows = [[x*b for x in row] for row, b in zip(rest, (stretch, 1/stretch, 1))]
            self.assertEqual(invariants(gram(rows))[0], 1)
            self.assertEqual(density(rows, weights(w, mu))-w+pc, mu*(stretch-1/stretch)**2/2)
        for n in (2, 7, 101):
            q = F(1, n*n)
            load = 1-q
            self.assertEqual(1/q, n*n)
            self.assertLess(load**2, 1)
            self.assertEqual(load**2/q, n*n-2+q)

    def test_transverse(self):
        for w, mu in variants:
            coeff = weights(w, mu)
            g = mu/w
            # The pencil along the same rank-one ray is quadratic in wave
            # speed. Interpolate at 0, +/-1 to evaluate at irrational sqrt(g).
            for b in (F(-2), F(0), F(3)):
                def residual(c):
                    k = [-c, 1, 0, 0]
                    rows = add(rest, rank([0, b, 0], k))
                    return pencil(rows, k, axes[1], coeff)
                mid = residual(0)
                self.assertEqual(mid, [0, mu, 0])
                self.assertEqual(residual(1), residual(-1))
                self.assertEqual([(1-g)*x+g*y for x, y in zip(mid, residual(1))], [0]*3)
                # Time-column dependence of energy and Gram determinant is even.
                def observables(c):
                    rows = add(rest, rank([0, b, 0], [-c, 1, 0, 0]))
                    return invariants(gram(rows))[0], lab(rows, coeff)[0]
                s2, E = [(1-g)*x+g*y for x, y in zip(observables(0), observables(1))]
                self.assertEqual(s2, 1-g*b*b)
                self.assertGreater(s2, 0)
                self.assertEqual(E-(w-pc), mu*b*b)


if __name__ == "__main__":
    unittest.main()
