"""M1: exact manufactured controls for LAW-MINORS; no time integration."""
from fractions import Fraction as F
from itertools import product
import unittest

from law_inertia_check import (Jet, axes, cross, dot, energy, excess, invariants,
                               mv, oblique, pc, variants, weights)


def gram(P):
    return [[dot(a, b) for b in P] for a in P]


def determinant(P):
    return dot(P[0], cross(P[1], P[2]))


def diagonal(xs):
    return [[u*x for x in row] for row, u in zip(axes, xs)]


def identically_relaxed(P, root):
    """s=root³, natural metric inverse cancels shape in the relaxing part."""
    s = determinant(P)
    if s != root**3:
        raise ValueError("root mismatch")
    rows = list(zip(*P))
    adj = [cross(rows[i], rows[j]) for i, j in ((1, 2), (2, 0), (0, 1))]
    return [[root**2*x/s**2 for x in row] for row in gram(list(zip(*adj)))]


def relative(coeff, w, f, P, root):
    """Static relaxed energy and gradient from separate rank-one variations."""
    A, B, C = coeff
    s = determinant(P)
    if root**3 != s:
        raise ValueError("root mismatch")
    iso = A*s**2+3*B*root**2+3*C*root**4
    e = (1-f)*dot(coeff, invariants(gram(P)))+f*iso
    result = []
    for a in axes:
        row = []
        for n in axes:
            jet = [[Jet(p, x*y) for p, y in zip(r, n)] for r, x in zip(P, a)]
            j = determinant(jet)
            y = (j*(1/s))**F(1, 3)*root
            isojet = A*j*j+3*B*y*y+3*C*y*y*y*y
            total = (1-f)*dot(coeff, invariants(gram(jet)))+f*isojet+(-w)*j
            row.append(total.dx)
        result.append(row)
    return e-w*s+pc, result


class Minors(unittest.TestCase):
    def test_memory(self):
        for w, mu in variants:
            A, B, C = weights(w, mu)
            for x, y, z in ((F(2), F(1, 3), F(3, 2)), (F(3), F(3), F(1)), (F(2),)*3):
                spectrum = (x, y, z)
                forces = [B*t+C*t*(sum(spectrum)-t) for t in spectrum]
                dev = [t-sum(forces)/3 for t in forces]
                for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                    self.assertEqual(dev[i]-dev[j],
                                     (spectrum[i]-spectrum[j])*(B+C*spectrum[k]))
                self.assertEqual(dot(dev, dev) == 0, x == y == z)
            P = [[F(1), F(1, 4), 0], [0, F(2), F(-1, 3)], [0, 0, F(4)]]
            gamma = identically_relaxed(P, F(2))
            self.assertEqual(determinant(gamma), 1)
            self.assertEqual([mv(gamma, row) for row in gram(P)], diagonal([4]*3))

    def test_static_and_dynamic_relative_energy(self):
        M = [[F(1), F(1, 2), 0], [0, F(2), F(-1, 3)], [0, 0, F(1, 2)]]
        for (w, mu), f, root in product(variants, (F(1), excess), (F(1, 100), F(1), F(6, 5))):
            A, B, C = coeff = weights(w, mu)
            s = root**3
            P = [[root*x for x in row] for row in M]
            E, grad = relative(coeff, w, f, P, root)
            _, tr, cof2 = invariants(gram(P))
            iso = (root-1)**2*(A*(root**2+root+1)**2-B*(2*root+1)+C*(3*root**2+2*root+1))
            self.assertEqual(E, iso+(1-f)*(B*(tr-3*root**2)+C*(cof2-3*root**4)))
            self.assertGreaterEqual(E, A*(s-1)**2)
            self.assertEqual(E == 0, root == 1 and f == 1)
            if root == 1:
                self.assertEqual(all(not any(row) for row in grad), f == 1)
            # Lab gradient is P, time column = -P v. Direct Legendre energy.
            v = [F(1, 3), F(-1, 4), F(1, 5)]
            q = [Jet(x, x) for x in mv(P, v)]
            h = [[x+(-1)*q[i]*q[j] for j, x in enumerate(row)]
                 for i, row in enumerate(gram(P))]
            e = dot(coeff, invariants(h))
            kinetic = -e.dx/2
            self.assertEqual(e.x-e.dx, dot(coeff, invariants(gram(P)))+kinetic)
            self.assertGreaterEqual(kinetic, A*s*s*dot(v, v))

    def test_pohozaev_and_label_tail(self):
        # Pointwise off-shell check with a mixed symmetric spatial Hessian.
        P = [[F(1), F(1, 2), 0], [0, F(2), F(-1, 3)], [0, 0, F(1, 2)]]
        point = oblique
        Hess = [[[F((a+1)*(i+j+1), 13) for j in range(3)] for i in range(3)]
                for a in range(3)]
        # Piola in both the tail decomposition and the determinant subtraction.
        residual = [F(0)]*3
        for i in range(3):
            grad = [[Jet(P[a][j], Hess[a][j][i]) for j in range(3)] for a in range(3)]
            for a in range(3):
                residual[a] += cross(grad[(a+1) % 3], grad[(a+2) % 3])[i].dx
        self.assertEqual(residual, [0]*3)
        for (w, mu), f in product(variants, (F(1), excess)):
            coeff = weights(w, mu)
            val, grad = relative(coeff, w, f, P, F(1))
            div_u = [[-dot(row, point) for row in block] for block in Hess]
            work = sum(dot(g, u) for g, u in zip(grad, div_u))
            jet = [[Jet(P[a][j], dot(Hess[a][j], point)) for j in range(3)] for a in range(3)]
            j = determinant(jet)
            x = j**F(1, 3)
            A, B, C = coeff
            W = ((1-f)*dot(coeff, invariants(gram(jet)))
                 +f*(A*j*j+3*B*x*x+3*C*x*x*x*x)+(-w)*j+pc)
            self.assertEqual(W.x, val)
            self.assertEqual(work+W.dx, 0)
            self.assertNotEqual(j.dx, 0)
            self.assertNotEqual(work+W.dx+w*j.dx, 0)
            for dilation in (F(1, 100), F(1), F(2)):
                s = dilation**3
                physical = [[dilation*x for x in row] for row in P]
                shifted, _ = relative(coeff, w, f, physical, dilation)
                bare = shifted+w*s-pc
                # Pull back the pressure-corrected material density.
                self.assertEqual(bare/s-(w-pc)+pc*(1/s-1), shifted/s)
        for ratio in (F(9, 10), F(11, 10)):
            # Exterior radius R with image radius ratio*R and constant volume shift.
            tangential, radial = ratio, 1/ratio**2
            self.assertEqual(radial*tangential**2, 1)
            self.assertNotEqual(ratio**3-1, 0)

    def test_dilute_modes(self):
        for (w, mu), f, root in product(variants, (F(1), excess), (F(1, 100), F(1), F(2))):
            A, B, C = coeff = weights(w, mu)
            s, x = root**3, root**2
            p = A*x**3+C*x*x-B*x
            K = 2*A*x**3+4*C*x*x/3-2*B*x/3
            G = 2*x*(B+C*x)
            self.assertEqual(K < 0, root < 1)
            self.assertEqual(p < 0, root < 1)
            for iso in (True, False):
                P = diagonal([root]*3 if iso else [s, 1, 1])
                n = axes[0]
                v = mv(P, n)
                fixed = energy(P, v, n, 0, coeff).ddx
                self.assertEqual(fixed, K+4*G/3 if iso else w*s*s)
                Q = (1-f)*fixed+f*K
                Froz = Q+f*4*G/3
                self.assertGreater(Froz, 0)
                self.assertEqual(Q < 0, root < 1 and (f == 1 or not iso))
                # tau=1, k=1, cold. Normalized dispersion with memory eliminated.
                rate = G/mu
                def poly(lam):
                    return (lam+rate)*(Froz*lam**2+Q)+lam*f*4*G/3
                self.assertEqual(poly(0), rate*Q)
                self.assertGreater(poly(1), 0)
                # Independent relaxed energy along the same rank-one path.
                j = Jet(1, 1)
                vol = A*s*s*j*j+3*B*x*j**F(2, 3)+3*C*x*x*j**F(4, 3)
                self.assertEqual(vol.ddx, K)
                self.assertEqual(vol.dx-vol.x, p)


if __name__ == "__main__":
    unittest.main()
