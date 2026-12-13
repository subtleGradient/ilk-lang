"""V1: exact reversible-solid action, anisotropic virial and gap controls."""
from fractions import Fraction as F
import unittest

from law_inertia_check import (Jet, axes, cross, dot, invariants, mv, oblique,
                               pc, trace, variants, weights)
from law_minors_check import determinant, gram


def cof(P):
    return [cross(P[i], P[j]) for i, j in ((1, 2), (2, 0), (0, 1))]


def norm2(M):
    return sum(dot(row, row) for row in M)


def shift(P, sign):
    return [[x+sign*y for x, y in zip(row, e)] for row, e in zip(P, axes)]


def direct(D, time, coeff):
    """Lorentzian Gram energy, with the spatial tangent and null terms removed."""
    A, B, C = coeff
    P = shift(D, 1)
    h = [[x+(-1)*u*v for x, v in zip(row, time)] for row, u in zip(gram(P), time)]
    null = 2*C*trace(cof(D))+(-2)*(B+2*C)*(trace(cof(D))+determinant(D))
    return dot(coeff, invariants(h))+(-2)*(A+B+2*C)*determinant(P)+pc+(-1)*null


def blocks(D, z, coeff):
    A, B, C = coeff
    P = shift(D, 1)
    d, *r = D[0]
    a = [row[0] for row in D[1:]]
    H = [row[1:] for row in D[1:]]
    T = [row[1:] for row in P[1:]]
    adj = [[T[1][1], -T[0][1]], [-T[1][0], T[0][0]]]
    t = cof(P)[0][0]-1
    q = d*(1+t)-dot(r, mv(adj, a))
    E = [[d*x-u*v for x, v in zip(row, r)] for row, u in zip(T, a)]
    mixed = [[x+y for x, y in zip(h, e)] for h, e in zip(H, E)]
    R = B*dot(r, r)+C*dot(mv(list(zip(*adj)), r), mv(list(zip(*adj)), r))
    U = (B-z*(B+C))*dot(a, a)+(C-z*(C+A))*dot(mv(adj, a), mv(adj, a))
    J = (B*((1-z)*d*d+norm2(H))+C*(t*t+norm2(mixed)-z*norm2(E))
         +A*((t+q)**2-z*q*q))
    return U, R, J


class Reversible(unittest.TestCase):
    def test_action_and_conjugation(self):
        for w, mu in variants:
            coeff = weights(w, mu)
            for D in ([[F(1, 7), F(-1, 4), F(1, 3)], oblique, [0, F(1, 5), F(1, 2)]],
                      [[x*y for x in oblique] for y in axes[2]]):
                P = shift(D, 1)
                A, B, C = coeff
                S = B*norm2(D)+C*norm2(shift(cof(P), -1))+A*(determinant(P)-1)**2
                for speed in (F(0), F(1, 12), F(2, 3), F(1)):
                    U, R, J = blocks(D, speed**2, coeff)
                    X = [[Jet(x, x*((i != 0)-(j != 0))) for j, x in enumerate(row)]
                         for i, row in enumerate(D)]
                    time = [-speed*row[0] for row in X]
                    L = direct(X, time, coeff)
                    self.assertEqual(L.x, U+R+J)
                    self.assertEqual(L.dx, 2*(U-R))
                    if not speed:
                        self.assertEqual(L.x, S)
                    self.assertLessEqual(L.x, S)

    def test_speed_gaps(self):
        for w, mu in variants:
            A, B, C = coeff = weights(w, mu)
            shear = mu/w
            self.assertEqual(shear, (B+C)/(A+2*C+B))
            self.assertLess(C/(A+C), shear)
            self.assertEqual(B/(B+C), F(1, 3))
            z = F(112, 100)*shear
            self.assertLess(z, F(1, 100))
            self.assertLess(B-z*(B+C)+(C-z*(C+A))*F(9, 10)**2, 0)
            self.assertLess(A*z/(1-z), F(337, 100)*B)
            self.assertGreater(B-C*z/(1-z), F(97, 100)*B)
            dual = (B/A+F(115, 100)**2)/(1-z)+F(11, 100)**2/2
            self.assertLess(dual, F(10, 7))
            self.assertGreater(F(97, 100)/F(105, 100)**2+F(7, 10)+2, F(337, 100))
            # Intact negative-action direction, contrasted with longitudinal.
            for i in (0, 1):
                D = [[x*y for x in axes[0]] for y in axes[i]]
                U, R, J = blocks(D, z, coeff)
                self.assertEqual(U+R+J, (w if i == 0 else mu)/2-z*w/2)
            # At shear, finite transverse distortion changes the virial sign.
            for stretch in (F(1, 2), F(2)):
                D = [[0, 0, 0], [1, 0, 0], [0, 0, stretch-1]]
                U, R, J = blocks(D, shear, coeff)
                self.assertEqual(U > R, stretch < 1)

    def test_periodic_and_dilation(self):
        for w, mu in variants:
            A, B, C = coeff = weights(w, mu)
            delta = F(1, 64)
            self.assertLess(C+(1+2*delta)**2*A, 22**2*B)
            self.assertLess(C+16*A, 5**2*A*(1-delta)**4)
            self.assertLess(2*delta*(22+5*F(3, 5)), F(4, 5))
            D = [[delta*x*y for x in oblique] for y in axes[2]]
            time = [x/5 for x in oblique]
            S = direct(D, [0]*3, coeff)
            K = S-direct(D, time, coeff)
            scale = Jet(1, 1)
            scaled = direct(D, [scale*x for x in time], coeff)
            self.assertEqual((scale**3*scaled).dx, 3*S-5*K)
            amp = direct([[scale*x for x in row] for row in D], [scale*x for x in time], coeff)
            self.assertLessEqual(abs(amp.dx-2*(S-K)), 2*delta*(22*S+5*K))
            self.assertEqual((scale**3*(S+K)).dx, 3*(S+K))


if __name__ == "__main__":
    unittest.main()
