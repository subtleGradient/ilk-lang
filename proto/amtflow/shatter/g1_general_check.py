"""NG exact controls. Hessians from the action, not the bound."""
from fractions import Fraction as F
import unittest

from law_gradient_check import Jet


alpha, half = F(1, 137), F(1, 2)
g, k0 = alpha/2, 1+4*alpha/3


def rank(rows):
    basis = {}
    for row in rows:
        row = list(map(F, row))
        for j in range(len(row)):
            x = row[j]
            if not x:
                continue
            if j not in basis:
                basis[j] = [v/x for v in row]
                break
            row = [a-x*b for a, b in zip(row, basis[j])]
    return len(basis)


def cross(a, b):
    return [a[i]*b[j]-a[j]*b[i] for i, j in ((1, 2), (2, 0), (0, 1))]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def second(m, s, field, r, x, mode):
    # Isotropic background. Perturb the x label and A_y. B_z = d_x A_y.
    t, p, e, b = [Jet(v, d) for v, d in zip((0, 1, field, 0), x)]
    z = (p*p+(-1)*t*t)**half
    phi = half*(z**F(-4, 3)+2*z**F(2, 3)+(-3))
    h = s*z+(-1)
    d = half*h*h+alpha*s*s*z*z*phi
    er = (p*e+(-1)*t*b)*z**(-1)
    br = (p*b+(-1)*t*e)*z**(-1)
    u = (er*er+(-r)*br*br)*(1/alpha)
    if mode == "quartic":
        interaction = d*d*u
    elif mode == "anisotropic":
        # Isotropic dilation leaves the shape ratio one; a longitudinal
        # label perturbation changes J_xx/J_yy = z^-2.
        shear = z**(-2)+(-1)
        interaction = shear*shear*u
    else:
        raise ValueError(mode)
    return ((-m-1)*s*z+half+(-1)*d+half*g*(e*e+(-1)*b*b)+interaction).ddx


def pencil(m, s, field, t, p, mode="quartic"):
    def entry(u, w):
        return second(m, s, field, half, (t*u, p*u, t*w, p*w), mode)
    a, b = entry(1, 0), entry(0, 1)
    c = (entry(1, 1)-a-b)/2
    return a, b, c, a*b-c*c


class General(unittest.TestCase):
    def test_kernels(self):
        axes = [[int(i == j) for i in range(3)] for j in range(3)]
        dirs = axes+[[1-x for x in a] for a in axes]
        rows, acoustic = [], []
        for n in dirs:
            for a in dirs:
                # Symmetric strain components (engineering shear convention).
                v = [a[i]*n[i] for i in range(3)]+[
                    a[i]*n[j]+a[j]*n[i] for i, j in ((1, 2), (2, 0), (0, 1))]
                acoustic.append([v[i]*v[j] for i in range(6) for j in range(i, 6)])
            for a in axes:
                for p in (cross(n, y) for y in axes):
                    rows.append([u*v*w for u in a for v in n for w in p])
        self.assertEqual(rank(acoustic), 21)
        self.assertEqual(rank(rows), 24)  # three scalar matrices survive
        P = ((1, 2, 0), (0, 1, -1), (0, 0, 1))
        for omega in axes:
            for p in axes:
                rows.append([x*y for a in P for x in cross(a, omega) for y in p])
        self.assertEqual(rank(rows), 27)

    def test_range_hypotheses(self):
        # Magnetic variation with zero longitudinal electric source, including
        # when the mixed electric-magnetic Hessian has no preferred axis.
        b = (2, -3, 5)
        for m in (((3, 1, 0), (-2, 0, 1), (1, 5, -3)),
                  ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
            source = [dot(row, b) for row in m]
            n = cross(b, source)
            if not any(n):
                n = cross(b, (1, 0, 0))
            self.assertTrue(any(n))
            self.assertEqual((dot(n, b), dot(n, source)), (0, 0))
            f = [F(x, dot(n, n)) for x in cross(b, n)]
            self.assertEqual(cross(n, f), list(b))
        # L=sqrt(1+|E|²)-1-|B|²/2 has bounded displacement, but along
        # E=(3/4,0,0), longitudinal electric amplitude and transverse magnetic
        # amplitude form a negative Maxwell-null entry.
        self.assertLess(F(4, 5)**3-1, 0)

    def test_rest_and_shape(self):
        for m in (half, F(1)):
            for e in (F(0), F(1, 10), F(1), F(100)):
                for t, p in ((0, 1), (1, 0), (1, 1)):
                    a, b, c, _ = pencil(m, F(1), e, t, p)
                    self.assertEqual((a, b, c), ((m+1)*t*t-k0*p*p, g*(t*t-p*p), 0))
                    aa = pencil(m, F(1), e, t, p, "anisotropic")[0]
                    self.assertEqual(aa-a, 8*e**2*p*p/alpha)
                # Shape coupling cannot bend a transverse Maxwell diagonal
                # on isotropic strained backgrounds.
                for s in (1-alpha, 1+alpha):
                    self.assertEqual(pencil(m, s, e, 1, 1, "anisotropic")[1], 0)

    def test_quartic(self):
        for m in (half, F(1)):
            for sign in (-1, 1):
                h = sign*F(1, 10000)
                for e in (F(1, 1000), F(11, 20), F(1)):
                    a, b, c, det = pencil(m, 1+h, e, 1, 1)
                    self.assertEqual(b, h**4/(4*alpha))
                    self.assertEqual(c, e*(2*(1+h)*h**3-h**4/4)/alpha)
                    self.assertGreater(min(a, b, det), 0)
                    self.assertGreater(pencil(m, 1+h, e, 1, 0)[3], 0)
                    self.assertGreater(pencil(m, 1+h, e, 0, 1)[3], 0)
                h = sign*F(1, 10)
                s, e = 1+h, F(11, 20)
                a, b, c, det = pencil(m, s, e, 0, 1)
                self.assertEqual(a, s*s*(-k0+(2+k0)*h*h*e*e/alpha))
                self.assertEqual(c, 0)
                self.assertLess(det, 0)
                self.assertTrue(b < 0 < a)
                self.assertGreater(1-h*h*e*e/alpha, 0)
                self.assertGreater(pencil(m, s, e, 1, 0)[3], 0)

    def test_gauss_and_dual(self):
        # Local algebra control L=-h²/2+E²/2+h²E. E is longitudinal.
        def lag(h, e):
            return half*(e*e+(-1)*h*h)+h*h*e

        fixed = lag(Jet(1, 1), Jet(1)).ddx
        corrected = lag(Jet(1, 1), Jet(1, -2)).ddx
        self.assertEqual((fixed, corrected), (1, -3))
        h = Jet(1, 1)
        e = 2+(-1)*h*h   # prescribed displacement 2
        self.assertEqual((lag(h, e)+(-2)*e).ddx, corrected)


if __name__ == "__main__":
    unittest.main()
