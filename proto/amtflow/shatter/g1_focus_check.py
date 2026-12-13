"""F1: exact controls for the analytic compact-pulse proof, not a wave solver."""
from fractions import Fraction as F
import unittest

from g1_cone import certificate
from g1_cone_check import axes, cross, dot, positive, reduced, zero
from law_gradient_check import Jet


alpha, r = F(1, 137), F(1, 2)
amplitude, small = F(1, 10), F(1, 20)
masses = (F(1, 2), F(1))
axis = axes[2]


def scale(a, v):
    return [a*x for x in v]


def add(x, y):
    return [a+b for a, b in zip(x, y)]


def c2(m, e2, b2):
    return certificate(m=m, alpha=alpha, r=r, s=1, trace=3, chi=0,
                       electric2=e2, magnetic2=b2)


class Focus(unittest.TestCase):
    def test_compact_bump(self):
        # Differentiate exp(-y) relative to its value (never evaluate a tiny exp).
        for radius in (F(0), F(1, 4), F(1, 3), F(499, 1000)):
            y = 1/(1-4*radius**2)
            laplacian = 0
            for d in axes:
                z = [Jet(x, dx) for x, dx in zip(scale(radius, axis), d)]
                arg = y*((1+(-4)*dot(z, z))*y)**(-1)
                self.assertEqual(arg.x, y)
                self.assertEqual(-arg.dx, -8*radius*d[2]*y*y)
                laplacian += arg.dx**2-arg.ddx
            self.assertEqual(laplacian, 16*y**4-48*y**3+8*y**2)
        for power, bound in ((2, 1), (3, 2), (4, 5)):
            self.assertLess((power/F(27, 10))**power, bound)
        self.assertGreater((F(2, 3)**3-F(1, 2)**3), F(1, 8))

    def test_spectral_mode(self):
        # Real standing wave: E=p cos(k.x) cos(|k|t), B=-(n cross p) sin(k.x) sin(|k|t).
        # Unit frequency. Second moments of the six axes integrate quadratics exactly.
        mean = zero
        directions = axes+[scale(-1, x) for x in axes]
        for n in directions+[[F(2, 3), F(-2, 3), F(1, 3)]]:
            p = scale(-1, cross(n, cross(n, axis)))
            self.assertEqual(p, add(axis, scale(-dot(n, axis), n)))
            b = scale(-1, cross(n, p))
            self.assertEqual((dot(n, p), dot(n, b)), (0, 0))
            self.assertEqual(cross(n, b), p)
            self.assertEqual(dot(p, p), dot(b, b))
            if n in directions:
                mean = add(mean, scale(F(1, 6), p))
            # Nonzero time and space phases; check local energy flux sign.
            cx, sx, ct, st = F(3, 5), F(4, 5), F(5, 13), F(12, 13)
            e, h = scale(cx*ct, p), scale(sx*st, b)
            et, ht = scale(-cx*st, p), scale(sx*ct, b)
            ex, hx = scale(-sx*ct, p), scale(cx*st, b)
            self.assertEqual(et, scale(-1, cross(n, hx)))
            self.assertEqual(ht, cross(n, ex))
            flux_derivative = -dot(n, add(cross(ex, h), cross(e, hx)))
            self.assertEqual(dot(e, et)+dot(h, ht)+flux_derivative, 0)
        self.assertEqual(mean, scale(F(2, 3), axis))

    def test_launch_and_gate_order(self):
        # Bound on ||Delta f||_2 / ||grad f||_2 and Kirchhoff cap estimate.
        ratio = (16*5+48*2+8)*F(9, 2)*3
        t = F(10**6)
        derivative = F(3, 2)*amplitude*ratio
        e, b = (amplitude+t*derivative)/(2*t*t), derivative/(2*t)
        self.assertLess(e*e+b*b, F(1, 10**6))
        for m in masses:
            # At D=0 all relevant signs are affine in E²,B² or constant.
            for e2, b2 in ((0, 0), (F(1, 10**6), 0), (0, F(1, 10**6))):
                self.assertTrue(c2(m, e2, b2)["certified"])
            for e2 in (F(0), F(1, 1000)):
                self.assertLess(c2(m, e2, F(1, 1000)-e2)["margins"]["light"], 0)
            self.assertLess((1+r*(3*amplitude/4)**2/alpha)*(1+4*alpha/3), m+1)
            self.assertLess(small**2, alpha)
            self.assertGreater(amplitude**2, alpha)

    def test_constrained_symbol(self):
        n = [F(2, 3), F(-2, 3), F(1, 3)]
        y = [F(2, 3), F(1, 3), F(-2, 3)]
        frame = [n, y, cross(n, y)]
        # Exact threshold E²=alpha via 137=11²+4².
        threshold = [11*alpha, 4*alpha, 0]
        for m in masses:
            for e, b in ((scale(small, axis), zero), (threshold, zero),
                         (scale(amplitude, axis), zero),
                         (scale(small, n), scale(3*amplitude/4, y))):
                state = m, F(1), axes, e, b, F(0), r
                a = 1-(dot(e, e)-r*dot(b, b))/alpha
                for t in (-1, 0, 1):
                    h, p = reduced(state, frame, t)
                    self.assertEqual(h[5][:5], [0]*5)
                    for i in range(5):
                        for j in range(5):
                            if max(i, j) < 3:
                                want = ((m+1)*t*t-alpha*a)*(i == j)-a*(1+alpha/3)*n[i]*n[j]
                            else:
                                want = alpha/2*(t*t-1)*(i == j)
                            self.assertEqual(p[i][j], want)
                    if t == 0:
                        block = [row[:3] for row in p[:3]]
                        if a == 0:
                            self.assertEqual(block, [zero]*3)
                        elif a < 0:
                            self.assertTrue(positive(block))
                        else:
                            self.assertTrue(positive([scale(-1, row) for row in block]))


if __name__ == "__main__":
    unittest.main()
