"""T1: nonlinear flux from Gram jets versus compensated moment identities."""
from fractions import Fraction as F
import unittest

from law_reversible_check import (Jet, axes, blocks, cof, determinant, direct,
                                  dot, norm2, oblique, shift, trace, variants, weights)


def variation(D, V, speed, coeff):
    X = [[Jet(x, v) for x, v in zip(row, direction)] for row, direction in zip(D, V)]
    return direct(X, [-speed*row[0] for row in X], coeff).dx/2


def nonlinear(D, i, speed, coeff):
    """Remove the linear flux by polarizing the action Hessian at zero."""
    V = [[x*(j == i) for x in row] for j, row in enumerate(axes)]

    def hess(Y):
        X = [[Jet(0, y) for y in row] for row in Y]
        return direct(X, [-speed*row[0] for row in X], coeff).ddx

    total = [[x+y for x, y in zip(row, v)] for row, v in zip(D, V)]
    return variation(D, V, speed, coeff)-(hess(total)-hess(D)-hess(V))/4


class Travel(unittest.TestCase):
    def test_off_shell_compensation(self):
        D = [[F(1, 7), F(-1, 4), F(1, 3)], oblique, [0, F(1, 5), F(1, 2)]]
        P = shift(D, 1)
        d, *r = D[0]
        a = [row[0] for row in D[1:]]
        H = [row[1:] for row in D[1:]]
        E = [[d*x-u*v for x, v in zip(row[1:], r)] for row, u in zip(P[1:], a)]
        t = cof(P)[0][0]-1
        q = determinant(P)-1-t
        self.assertNotEqual(determinant(D), 0)
        for w, mu in variants:
            A, B, C = coeff = weights(w, mu)
            for speed in (F(1, 12), F(1, 4)):
                z = speed**2
                U, R, J = blocks(D, z, coeff)
                L = U+R+J
                col = [[x*(i == 0) for i, x in enumerate(row)] for row in D]
                rows = [[x*(i != 0) for x in row] for i, row in enumerate(D)]
                first = variation(D, col, speed, coeff)
                transverse = variation(D, rows, speed, coeff)
                N = [nonlinear(D, i, speed, coeff) for i in range(3)]
                null = (C*(1-z)*(E[0][0]+E[1][1]-2*d)
                        +A*(t-H[0][0]-H[1][1]+(1-z)*(q-d)))
                self.assertNotEqual(null, 0)
                sq = [[e+h/(1-z) for e, h in zip(row, hr)] for row, hr in zip(E, H)]
                Q = (1-z)*(B*d*d+C*norm2(sq)+A*(q+t/(1-z))**2)
                self.assertEqual(N[0]-null, (1-z)*(Q+R-(J+2*R)+L-first))
                missing = (2*B*(1-z)*d*d+2*B*dot(r, r)+R-B*dot(r, r)
                           +(B-z*(B+C))*dot(a, a)+(B-C*z/(1-z))*norm2(H)
                           +C*(1-z)*norm2(sq))
                null_t = C*(trace(cof(D))+cof(D)[0][0])+2*A*(determinant(P)-1-trace(D))
                self.assertEqual(sum(N[1:])-null_t, 2*L-transverse-missing)
                self.assertGreater(min(missing, Q+R), 0)

    def test_resonant_projection(self):
        for w, mu in variants:
            # Cone slope 3/4. Both polarizations must vanish, not just azimuthal.
            z = F(25, 16)*mu/w
            n = [F(4, 5), F(3, 5), F(0)]
            b = [-n[1], n[0], F(0)]
            self.assertEqual(mu*dot(n, n)-w*z*n[0]**2, 0)
            self.assertGreater(dot(n, n)-z*n[0]**2, 0)
            self.assertEqual(dot(b, n), 0)
            self.assertLess(dot(b, [n[0], -n[1], 0]), 0)
            # At threshold the denominator is quadratic, numerator only linear.
            s, r = F(1, 7), F(1, 81)
            self.assertEqual(mu*(s*s+r*r)-w*(mu/w)*s*s, mu*r*r)
            self.assertEqual(dot([-r/s, 1, 0], [s, -r, 0]), -2*r)


if __name__ == "__main__":
    unittest.main()
