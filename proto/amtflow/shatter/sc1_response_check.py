"""Exact manufactured controls for SC1-RESPONSE. No solver or fitted inputs."""
from fractions import Fraction as F
import unittest


alpha, pc = F(1, 137), F(1, 2)
g = pc * alpha


def cold(s, d):
    # Isochoric simple shear F = I + d (11 e2 + 4 e3) tensor e1.
    phi = ((11*d)**2 + (4*d)**2) / 2
    return (s-1)**2 / 2 + alpha*s*s*phi


def energy(w, s, d, heat, sign, v, r):
    return w*s - pc + s*heat + (1-sign*(v*v+r*r)/alpha)*cold(s, d)


def second(f, h):
    # Exact for the quadratics below, with no limiting step.
    return (f(h) + f(-h) - 2*f(F(0))) / h**2


class Response(unittest.TestCase):
    def test_matched_and_mixed(self):
        h, t = alpha/2, alpha/4
        for w in (F(3, 2), F(2)):
            for sign in (-1, 0, 1):
                for s, d, heat, dp, dk in (
                    (1+h, F(0), F(0), h+h*h/2, (1+h)**2),
                    (F(1), h, F(0), h*h/2, 1+h*h),
                    (F(1), F(0), h*h/2, F(0), F(1)),
                ):
                    def e(x, v):
                        return energy(w, x, d, heat, sign, v, F(0))

                    def p(v):
                        return s*(e(s+h, v)-e(s-h, v))/(2*h)-e(s, v)

                    def k(v):
                        return s*s*second(lambda z: e(s+z, v), h)

                    self.assertEqual(e(s, 0)-w*s+pc, h*h/2)
                    self.assertEqual(p(0), pc+dp)
                    self.assertEqual(k(0), dk)
                    self.assertEqual(p(t)-p(0), -sign*dp*t*t/alpha)
                    self.assertEqual(k(t)-k(0), -sign*dk*t*t/alpha)
                    # Reciprocal derivative from channel action, not pressure.
                    def inertia(x):
                        return g-second(lambda v: e(x, v), t)

                    self.assertEqual(inertia(s)-g, 2*sign*(h*h/2-s*heat)/alpha)
                    self.assertEqual(s*(inertia(s+h)-inertia(s-h))/(2*h)
                                     - (inertia(s)-g), -second(p, t))
                    self.assertEqual(s*s*second(lambda z: inertia(s+z), h),
                                     -second(k, t))
                    # Homogeneous relaxation at zero load.
                    self.assertEqual(e(s, 0), energy(w, s, F(0), heat+d*d*s/2,
                                                     sign, F(0), F(0)))

    def test_symbol_and_legendre(self):
        for h in (alpha/2, alpha):
            for s, d in ((1+h, F(0)), (1-h, F(0)), (F(1), h)):
                for sign in (1, -1):
                    def lag(v, r, b):
                        return g*(v*v-b*b)/2-energy(F(2), s, d, F(0), sign, v, r)

                    a = second(lambda v: lag(v, 0, 0), h)
                    mass = -second(lambda r: lag(0, r, 0), h)
                    grad = -second(lambda b: lag(0, 0, b), h)
                    self.assertEqual(grad, g)
                    self.assertEqual(a+mass, g)
                    if sign == 1:
                        self.assertLess(mass/a, 0)
                        self.assertTrue(0 < grad/a < 1)
                    elif h == alpha/2:
                        self.assertGreater(grad/a, 1)
                    else:
                        self.assertLess(grad/a, 0)
                    v, r, b = h, 2*h, -3*h
                    mom = (lag(v+h, r, b)-lag(v-h, r, b))/(2*h)
                    delta = v*mom-lag(v, r, b)+lag(0, 0, 0)
                    self.assertEqual(delta, (g*(v*v+b*b)+sign*h*h*(v*v-r*r)/alpha)/2)
                    self.assertNotEqual(delta, (g*(v*v+b*b)-sign*h*h*(v*v+r*r)/alpha)/2)

    def test_boost(self):
        # Transform a covector and both physical frame vectors.
        v, b = alpha, 2*alpha
        for c, s in ((F(5, 4), F(3, 4)), (F(13, 5), F(-12, 5))):
            t, x = c*v-s*b, c*b-s*v
            self.assertEqual((c*t+s*x, s*t+c*x), (v, b))
            self.assertNotEqual(t*t, v*v)
            self.assertEqual(x*x-t*t, b*b-v*v)

    def test_flat_escape(self):
        # F=C L^n. Extract null curvature by exact interpolation in rate.
        for n in (1, 2, 3, 4):
            for coeff in (-alpha, alpha):
                def cost(v):
                    return coeff*(v*v/alpha)**n

                h = alpha/10
                nodes = [i*h for i in range(2*n+1)]
                poly = [F(0)] * len(nodes)
                for x in nodes:
                    basis = [cost(x)]
                    for y in nodes:
                        if x != y:
                            basis = [(a-y*b)/(x-y) for a, b in
                                     zip([0]+basis, basis+[0])]
                    poly = [a+b for a, b in zip(poly, basis)]
                curvature = sum(i*(i-1)*a*h**(i-2) for i, a in enumerate(poly[2:], 2))
                self.assertEqual(curvature*h*h, 2*n*(2*n-1)*cost(h))
                self.assertTrue(cost(h) < 0 or -curvature < 0)

    def test_pulse_controls(self):
        for w in (F(3, 2), F(2)):
            k = alpha/w
            for mu_s, direction in ((2*alpha, -1), (F(0), 1)):
                # Travelling flux d^2 coefficient, evaluated at U'=0.
                source = -k/2-alpha/6-2*alpha*k/3+mu_s/2
                bound = source/(1+4*alpha/3-w*k)
                self.assertGreater(direction*(-bound-k/2), 0)
                self.assertLess(direction*bound, 0)


if __name__ == "__main__":
    unittest.main()
