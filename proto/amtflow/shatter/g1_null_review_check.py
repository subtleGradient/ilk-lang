"""Exact independent N-review controls: moving-frame action, Gauss and light minors."""
from fractions import Fraction as F
import unittest

from law_gradient_check import Jet
from g1_cone import certificate


alpha, half = F(1, 137), F(1, 2)
g, k0 = alpha/2, 1+4*alpha/3
axis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def response(kind, e, b):
    if isinstance(kind, F):
        return e[1]+half*kind*e[1]*e[1]
    if kind == "axion":
        return dot(e, b)
    if kind == "anisotropic":
        z = e[0]+2*e[1]+3*b[2]
        return z*z*F(1, 16)
    if kind == "saturation":
        y = dot(e, e)
        scale = 1/(1+y.x)
        return y*scale*((1+y)*scale)**(-1)
    raise ValueError(kind)


def action(m, s, kind, field, sign, amps, frozen=False, root=None):
    # Longitudinal label, transverse potential, longitudinal electric auxiliary.
    u, a, l = amps
    T, X = Jet(0, sign*u), Jet(1, u)
    Z = (X*X+(-1)*T*T)**half
    # P=s^(1/3) I by default; P=diag(s,1,1) when root^3=s.
    c = F(1) if root is None else root
    phi = half*(c**-4*Z**F(-4, 3)+2*c**2*Z**F(2, 3)+(-3))
    d = (s*Z+(-1))
    inc = half*d*d+alpha*s*s*Z*Z*phi
    e0, b0 = field
    e = [Jet(x, dx) for x, dx in zip(e0, (l, sign*a, 0))]
    b = [Jet(x, dx) for x, dx in zip(b0, (0, 0, a))]
    free = half*g*(dot(e, e)+(-1)*dot(b, b))
    if not frozen:
        # Exact tetrad boost of the two-form along the first label direction.
        e, b = ([e[0], (X*e[1]+(-1)*T*b[2])*Z**(-1), (X*e[2]+T*b[1])*Z**(-1)],
                [b[0], (X*b[1]+T*e[2])*Z**(-1), (X*b[2]+(-1)*T*e[1])*Z**(-1)])
    return (-m-1)*s*Z+half+free+inc*(response(kind, e, b)+(-1))


def hessian(*args, frozen=False, root=None):
    def q(x):
        return action(*args, x, frozen=frozen, root=root).ddx
    diag = [q(x) for x in axis]
    return [[(q([a+b for a, b in zip(x, y)])-diag[i]-diag[j])/2
             for j, y in enumerate(axis)] for i, x in enumerate(axis)]


def gauss(h):
    if h[2][2] <= 0:
        raise ArithmeticError("longitudinal electric pivot not positive")
    return [[h[i][j]-h[i][2]*h[2][j]/h[2][2] for j in range(2)] for i in range(2)]


def det(p):
    return p[0][0]*p[1][1]-p[0][1]*p[1][0]


def line(kind, field, sign):
    e, b = field
    return response(kind, [Jet(x, dx) for x, dx in zip(e, (0, sign, 0))],
                    [Jet(x, dx) for x, dx in zip(b, (0, 0, 1))])


class Review(unittest.TestCase):
    def test_uniaxial_threshold(self):
        field = ((0, 0, 0), (0, 0, 0))
        # Direct Taylor jet of D(1+h) by metric trace on diag(1+h,1,1).
        z = Jet(1, 1)
        d = z+(-1)
        energy = half*d*d+half*alpha*z*z*(z**F(2, 3)*(z**(-2)+2)+(-3))
        self.assertEqual((energy.x, energy.dx, energy.ddx), (0, 0, k0))
        for m in (half, F(1)):
            gap = m+1-k0
            curvature = (1+k0)/gap
            self.assertTrue(2 < gap*curvature < 2*k0)
            for root in (1-F(1, 10**6), 1+F(1, 10**6)):
                for sign in (-1, 1):
                    args = (m, root**3, curvature, field, sign)
                    iso = gauss(hessian(*args))
                    uni = gauss(hessian(*args, root=root))
                    self.assertGreater(det(iso), 0)
                    self.assertGreater(uni[0][0], 0)
                    self.assertGreater(uni[1][1], 0)
                    self.assertLess(det(uni), 0)

    def test_null_span(self):
        # Sum/difference of each pair separates one electric and one magnetic axis.
        for i in range(3):
            e, b = axis[i], axis[(i+1) % 3]
            self.assertEqual(dot(e, b), 0)
            pair = [e+tuple(z*j for j in b) for z in (-1, 1)]
            self.assertEqual(tuple((x+y)//2 for x, y in zip(*pair)), e+(0, 0, 0))
            self.assertEqual(tuple((y-x)//2 for x, y in zip(*pair)), (0, 0, 0)+b)

    def test_mixed_limit(self):
        field = ((F(1, 4), half, 0), (F(1, 5), F(-1, 7), F(1, 3)))
        for kind in ("saturation", "axion", "anisotropic"):
            for sign in (-1, 1):
                f = line(kind, field, sign)
                for m in (half, F(1)):
                    gap = m+1-(1-f.x)*k0
                    origin = hessian(m, F(1), kind, field, sign)
                    self.assertEqual(origin, [[gap, 0, 0], [0, 0, 0], [0, 0, g]])
                    # At fixed field each unreduced entry is quadratic in s-1.
                    # Extract the exact linear cross term by a centered difference.
                    step = F(1, 10000)
                    minus, plus = [hessian(m, 1+i*step, kind, field, sign) for i in (-1, 1)]
                    self.assertEqual((plus[0][1]-minus[0][1])/(2*step), f.dx)
                    for h in (minus, plus):
                        self.assertEqual(2*h[1][1]/step**2, f.ddx)
                        p = gauss(h)
                        self.assertLessEqual(p[1][1], h[1][1])
                        if kind == "axion":
                            self.assertEqual(f.ddx, 0)
                            self.assertEqual(p[1][1], 0)
                            self.assertLess(det(p), 0)
                        else:
                            self.assertLess(p[1][1], h[1][1])
                        if kind == "saturation":
                            self.assertGreater(p[1][1], 0)
                            self.assertGreater(p[0][0], 0)
                            self.assertLess(gap*f.ddx-2*f.dx**2, 0)
                            self.assertLess(det(p), 0)
                    frozen = hessian(m, 1+step, kind, field, sign, frozen=True)
                    self.assertEqual(plus == frozen, kind == "axion")

    def test_saturation_and_finite_domain(self):
        field = ((F(1, 4), 1, 0), (0, 0, F(1, 3)))
        f = line("saturation", field, 1)
        self.assertTrue(0 < f.x < 1)
        self.assertLess(f.ddx, 0)
        for m in (half, F(1)):
            for sign in (-1, 1):
                p = gauss(hessian(m, 1+sign*alpha/2, "saturation", field, 1))
                self.assertLess(p[1][1], 0)
                # G1 is a local nonconstant solution on an open bounded field patch.
                result = certificate(m=m, alpha=alpha, r=half, s=1+sign*alpha/2,
                                     trace=3, chi=0, electric2=F(1, 10**6), magnetic2=F(4, 10**6))
                self.assertTrue(result["certified"])


if __name__ == "__main__":
    unittest.main()
