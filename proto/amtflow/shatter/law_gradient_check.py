"""G1 exact constrained plane tests. Standard library; no timestepping."""
from fractions import Fraction as F
import unittest


alpha = F(1, 137)
g = alpha/2
half = F(1, 2)
masses = (half, F(1))
ratios = (half, F(1))
density = 1+alpha/2
weak, strong = F(1, 1000), F(1, 20)


class Jet:
    """Value and first two directional derivatives at a positive power base."""

    def __init__(self, x, dx=0, ddx=0):
        self.x, self.dx, self.ddx = map(F, (x, dx, ddx))

    def __add__(self, other):
        if not isinstance(other, Jet):
            other = Jet(other)
        return Jet(self.x+other.x, self.dx+other.dx, self.ddx+other.ddx)

    __radd__ = __add__

    def __mul__(self, other):
        if not isinstance(other, Jet):
            other = Jet(other)
        return Jet(self.x*other.x, self.dx*other.x+self.x*other.dx,
                   self.ddx*other.x+2*self.dx*other.dx+self.x*other.ddx)

    __rmul__ = __mul__

    def __pow__(self, n):
        if self.x != 1:
            raise ValueError("fractional powers evaluated only at unity")
        return Jet(1, n*self.dx, n*self.ddx+n*(n-1)*self.dx**2)


def action(m, s, r, v, b, direction, boost=(1, 0), freeze=False):
    c, h = boost
    t, x, e, f = (Jet(base, d) for base, d in zip((0, 1, v, b), direction))
    t, x = c*t+h*x, h*t+c*x
    e, f = c*e+h*f, h*e+c*f
    z = (x*x+(-1)*t*t)**half
    phi = half*(z**F(-4, 3)+2*z**F(2, 3)+(-3))
    inc = half*(s*z+(-1))*(s*z+(-1))+alpha*s*s*z*z*phi
    u, w = (e, f) if freeze else ((x*e+(-1)*t*f)*z**(-1), (x*f+(-1)*t*e)*z**(-1))
    return (-m-1)*s*z+half+(-1)*inc+g*half*(e*e+(-1)*f*f)+inc*(u*u+(-r)*w*w)*(1/alpha)


def derivatives(*state, **kwargs):
    basis = [[int(i == j) for j in range(4)] for i in range(4)]
    jets = [action(*state, a, **kwargs) for a in basis]
    h = [[(action(*state, [x+y for x, y in zip(a, b)], **kwargs).ddx
           - jets[i].ddx-jets[j].ddx)/2 for j, b in enumerate(basis)]
         for i, a in enumerate(basis)]
    return [j.dx for j in jets], h


def symbol(m, s, r, v, b):
    d, p, k = (s-1)**2/2, s*(s-1), s*s*(1+4*alpha/3)
    q, h = (v*v-r*b*b)/alpha, (1-r)/alpha
    return [
        [s*(m+s)-p*q+2*h*d*(v*v+b*b), -2*h*(p-d)*v*b, -2*h*d*b, -2*h*d*v],
        [-2*h*(p-d)*v*b, -k*(1-q), 2*p*v/alpha, -2*p*r*b/alpha],
        [-2*h*d*b, 2*p*v/alpha, g+2*d/alpha, 0],
        [-2*h*d*v, -2*p*r*b/alpha, 0, -g-2*r*d/alpha],
    ]


def pencil(h, t, x):
    def entry(i, j):
        return t*t*h[i][j]+t*x*(h[i+1][j]+h[i][j+1])+x*x*h[i+1][j+1]
    a, b, c = entry(0, 0), entry(0, 2), entry(2, 2)
    return a, c, a*c-b*b


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def current_variation(state, change):
    # Differentiate rest-frame stress, then transport it with material velocity.
    m, s, r, v, b = state
    t, x, dv, db = change
    dv, db = dv-t*b, db-t*v
    d, p = (s-1)**2/2, s*(s-1)
    eps, nu = g+2*d/alpha, g+2*r*d/alpha
    q = (v*v-r*b*b)/alpha
    flux = -nu*v*b
    field = (eps*v*v+nu*b*b)/2
    inertia = s*(m+s)-p*q+2*field
    df = eps*v*dv+nu*b*db+p*x*(v*v+r*b*b)/alpha
    de = s*(m+s)*x+df
    dj = -nu*(b*dv+v*db)-2*r*p*x*v*b/alpha
    # The entire D term in L is already in field; differentiate s D_s, not s D_s-D.
    dp = s*s*(1+4*alpha/3)*(1-q)*x-p*q*x-2*p*(v*dv-r*b*db)/alpha+df
    return de-2*t*flux, dj-t*inertia, dp-2*t*flux


class Gradient(unittest.TestCase):
    def test_symbol(self):
        for m in masses:
            for r in ratios:
                for s in (F(1), density, 2-density):
                    for v, b in ((weak, 0), (0, weak), (weak, -2*weak), (strong, weak)):
                        state = m, s, r, F(v), F(b)
                        grad, h = derivatives(*state)
                        self.assertEqual(h, symbol(*state))
                        self.assertEqual((grad, h), derivatives(*state, boost=(F(5, 4), F(3, 4))))

    def test_null(self):
        for m in masses:
            for r in ratios:
                for s, v, b in ((F(1), weak, weak), (density, F(0), F(0)),
                                (density, weak, F(0)), (density, strong, F(0)),
                                (density, weak, -2*weak)):
                    _, h = derivatives(m, s, r, v, b)
                    self.assertTrue(all(x > 0 for x in pencil(h, 1, 0)))
                    a, c, det = pencil(h, 0, 1)
                    self.assertTrue(a < 0 and c < 0 and det > 0)
                    for sign in (-1, 1):
                        a, c, det = pencil(h, 1, sign)
                        self.assertGreater(a, 0)
                        self.assertGreaterEqual(c, 0)
                        if s == 1 or (v == b == 0 and r == 1):
                            self.assertEqual(det, 0)
                        elif r == 1 or v == strong:
                            self.assertLess(det, 0)
                        else:
                            self.assertGreater(det, 0)

    def test_torque(self):
        for r in ratios:
            v, b = weak, -2*weak
            state = half, density, r, v, b
            for freeze in (False, True):
                (t, _, e, f), _ = derivatives(*state, freeze=freeze)
                # T^01 = -L_T - B L_V, T^10 = V L_B.
                self.assertEqual((-t-b*e == v*f), not freeze or r == 1)

    def test_exchange(self):
        for m in masses:
            for r in ratios:
                state = m, density, r, weak, -2*weak
                _, h = derivatives(*state)
                # Prescribed spatial derivatives of T,X,V,B. Compatibility fixes X_t,B_t.
                dx = [F(1, 7), F(-1, 9), F(1, 13), F(1, 5)]
                dt = [0, dx[0], 0, dx[2]]
                y, z = (-dot(h[i], dt)-dot(h[i+1], dx) for i in (0, 2))
                a, b, c = h[0][0], h[0][2], h[2][2]
                dt[0], dt[2] = (c*y-b*z)/(a*c-b*b), (a*z-b*y)/(a*c-b*b)
                et, jt, _ = current_variation(state, dt)
                _, jx, px = current_variation(state, dx)
                self.assertEqual((et+jx, jt+px), (0, 0))
                self.assertNotEqual(g*(dt[2]-dx[3]), 0)
                # Omit reaction on the label (retain channel equation).
                dt[0] = dx[1]*density*(1+4*alpha/3)/(m+density)
                dt[2] = (z-b*dt[0])/c
                self.assertNotEqual(current_variation(state, dt)[1]+px, 0)


if __name__ == "__main__":
    unittest.main()
