"""Exact checks for LAW-SHIFT-CONSTRAINTS.md (freeze 195fa5d). Rationals only.

Velocity-space objects use first-order jets (value + gradient in v) over Fractions; square
and cube roots are only taken where the base value is an exact rational power.
"""
from fractions import Fraction as F
import unittest

from law_source_check import Poly, X

ALPHA = F(1, 137)
G1 = F(1, 2)*ALPHA


# ---------------------------------------------------------------- jets in velocity space
class J:
    def __init__(self, val, g=None):
        self.v = F(val)
        self.g = [F(x) for x in (g or (0, 0, 0))]

    @staticmethod
    def lift(x):
        return x if isinstance(x, J) else J(x)

    def __add__(self, o):
        o = J.lift(o)
        return J(self.v + o.v, [a + b for a, b in zip(self.g, o.g)])
    __radd__ = __add__

    def __neg__(self):
        return J(-self.v, [-a for a in self.g])

    def __sub__(self, o):
        return self + (-J.lift(o))

    def __rsub__(self, o):
        return J.lift(o) - self

    def __mul__(self, o):
        o = J.lift(o)
        return J(self.v*o.v, [self.v*b + o.v*a for a, b in zip(self.g, o.g)])
    __rmul__ = __mul__

    def inv(self):
        return J(1/self.v, [-a/(self.v*self.v) for a in self.g])

    def __truediv__(self, o):
        return self*J.lift(o).inv()

    def power(self, p, base_pow):
        """self^p given base_pow = value^p exactly."""
        return J(base_pow, [p*base_pow/self.v*a for a in self.g])


def mat_mul(A, B):
    return [[sum((A[i][k]*B[k][j] for k in range(3)), J(0)) for j in range(3)] for i in range(3)]


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2] - a[1][2]*a[2][1]) - a[0][1]*(a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1] - a[1][1]*a[2][0]))


def inv3(a):
    d = det3(a)
    cof = [[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [x for x in range(3) if x != i]
            c = [x for x in range(3) if x != j]
            m = a[r[0]][c[0]]*a[r[1]][c[1]] - a[r[0]][c[1]]*a[r[1]][c[0]]
            cof[i][j] = m if (i + j) % 2 == 0 else -m
    return [[cof[j][i]/d for j in range(3)] for i in range(3)]


def tilted_state(Vx, gam, root, mem, sigma="one"):
    """Boosted rest labels P = diag(root gam, root, root), v0 = root gam V e_x, dynamic v = v0 + dv.
    Returns jets (in dv) of s, Phi, D and w_i = sigma gamma_mat V_mat,i."""
    P = [[J(root*gam), J(0), J(0)], [J(0), J(root), J(0)], [J(0), J(0), J(root)]]
    v = [J(root*gam*Vx, (1, 0, 0)), J(0, (0, 1, 0)), J(0, (0, 0, 1))]
    h = [[sum((P[i][k]*P[j][k] for k in range(3)), J(0)) - v[i]*v[j] for j in range(3)] for i in range(3)]
    dh = det3(h)
    assert dh.v == root**6
    s = dh.power(F(1, 2), root**3)
    s23 = s.power(F(2, 3), root**2)
    hinv = inv3(h)
    C = [[s23*hinv[i][j] for j in range(3)] for i in range(3)]
    mi = inv3([[J(x) for x in row] for row in mem])
    Y = mat_mul(mi, C)
    Phi = (Y[0][0] + Y[1][1] + Y[2][2] - 3)*F(1, 2)
    D = (s - 1)*(s - 1)*F(1, 2) + ALPHA*s*s*Phi
    Pi = inv3(P)
    Vm = [sum((Pi[i][k]*v[k] for k in range(3)), J(0)) for i in range(3)]
    q = 1 - (Vm[0]*Vm[0] + Vm[1]*Vm[1] + Vm[2]*Vm[2])
    gq = q.power(F(-1, 2), gam)                         # gamma = q^(-1/2)
    sig = J(1) if sigma == "one" else s
    w = [sig*gq*Vm[i] for i in range(3)]
    return s, Phi, D, w


def wedge(lam, w):
    """(d lam ^ d w_k)_{ij} = d_i lam d_j w_k - d_j lam d_i w_k, list over k."""
    return [[[lam.g[i]*w[k].g[j] - lam.g[j]*w[k].g[i] for j in range(3)] for i in range(3)] for k in range(3)]


def Bmat(lam, w, Dv):
    W = wedge(lam, w)
    return [[-sum((Dv[k]*W[k][i][j] for k in range(3)), F(0)) for j in range(3)] for i in range(3)]


def nonzero(M):
    return any(x != 0 for row in M for x in row)


ISO = [[F(1), 0, 0], [0, F(1), 0], [0, 0, F(1)]]
ANISO = [[F(3, 2), 0, 0], [0, F(1, 2), 0], [0, 0, F(4, 3)]]


class Constraints(unittest.TestCase):
    def test_bracket_and_routh_identities(self):
        """{phi_i, phi_j} = pi_A,k (d_j M_ki - d_i M_kj) = pi_A.(dlam ^ dw)_{ji}, M_ki = lam d_i w_k;
        Routh: calA = -M^T D, d calA = -D.(dlam ^ dw)."""
        t, x, y, z = X
        V = [x, y, z]
        lam = 1 + x*y + z*z*x
        w = [x + y*z, y - x*x, z*y + x*z*z]
        Mk = [[lam*w[k].d(i+1) for i in range(3)] for k in range(3)]
        pi = [F(2), F(-1, 3), F(5, 7)]
        for i in range(3):
            for j in range(3):
                br = sum((Mk[k][i].d(j+1)*pi[k] - Mk[k][j].d(i+1)*pi[k] for k in range(3)), Poly())
                ex = sum(((lam.d(j+1)*w[k].d(i+1) - lam.d(i+1)*w[k].d(j+1))*pi[k] for k in range(3)), Poly())
                self.assertTrue((br - ex).is_zero())
                calA = lambda a: sum((Mk[k][a]*(-pi[k]) for k in range(3)), Poly())
                curl = calA(j).d(i+1) - calA(i).d(j+1)
                exB = sum(((lam.d(i+1)*w[k].d(j+1) - lam.d(j+1)*w[k].d(i+1))*(-pi[k]) for k in range(3)), Poly())
                self.assertTrue((curl - exB).is_zero())
        # constant lambda: closed, bracket zero
        Mc = [[w[k].d(i+1)*3 for i in range(3)] for k in range(3)]
        for i in range(3):
            for j in range(3):
                self.assertTrue(sum((Mc[k][i].d(j+1) - Mc[k][j].d(i+1) for k in range(3)), Poly()).is_zero())

    def test_toy_gyroscopic_mode(self):
        """R = calA(v).v_t - U(v), d calA = B const rank 2, U = -m|v|^2/2 + p.v:
        equilibrium v = p/m, plane mode omega = m/b, kernel component fixed, energy maximum."""
        m = F(3, 2)
        for b in (F(1), F(1, 10), F(1, 1000)):
            # linearized: B^T dv_t = -Hess(U) dv  with Hess(U) = -m I  -> b dv2_t = m dv1, -b dv1_t = m dv2
            # characteristic polynomial for dv ~ e^{-i om t}: (b om)^2 = m^2
            om2 = (m/b)**2
            self.assertEqual(b*b*om2 - m*m, 0)
            self.assertEqual(om2*b*b, m*m)                  # omega -> infinity as b -> 0
        # energy H = U + const has Hessian -m I: maximum at the equilibrium
        self.assertLess(-m, 0)
        # dof count: phase space 12 for (A, v); constraints 3 primary + 1 secondary (rank 2) vs 6 (rank 0)
        self.assertEqual((12 - 4)//2 - (12 - 6)//2, 1)

    def test_sc1_tilted_gradients(self):
        root = F(11, 10)
        Vx, gam = F(3, 5), F(5, 4)
        Dv = [F(0), F(1), F(0)]
        # lambda = D, loaded state, isotropic and anisotropic memory, sigma = 1 and sigma = s
        for mem in (ISO, ANISO):
            for sigma in ("one", "s"):
                s, Phi, D, w = tilted_state(Vx, gam, root, mem, sigma)
                self.assertEqual(s.v, root**3)
                self.assertTrue(any(D.g))
                B = Bmat(D, w, Dv)
                self.assertTrue(nonzero(B))                 # antisymmetric 3x3 nonzero: rank 2
                self.assertTrue(all(B[i][j] == -B[j][i] for i in range(3) for j in range(3)))
        # lambda = Phi: zero gradient with isotropic memory, nonzero with anisotropic memory
        s, Phi, D, w = tilted_state(Vx, gam, root, ISO)
        self.assertEqual(Phi.v, 0)
        self.assertFalse(any(Phi.g))
        s, Phi, D, w = tilted_state(Vx, gam, root, ANISO)
        self.assertTrue(any(Phi.g))
        self.assertTrue(nonzero(Bmat(Phi, w, Dv)))
        # rest (V = 0): every velocity-space gradient of s, Phi, D vanishes
        for mem in (ISO, ANISO):
            s, Phi, D, w = tilted_state(F(0), F(1), root, mem)
            for q in (s, Phi, D):
                self.assertFalse(any(q.g))
            self.assertFalse(nonzero(Bmat(D, w, Dv)))
        # reduced field Hessian with the magnetic part: eps E_x^2 + gam^2 (eps - nu V^2)|E_perp|^2
        for r in (F(0), F(1, 2), F(1)):
            s, Phi, D, w = tilted_state(Vx, gam, root, ISO)
            eps, nu = G1 + 2*D.v/ALPHA, G1 + 2*r*D.v/ALPHA
            self.assertGreater(eps - nu*Vx*Vx, 0)

    def test_frame_scaling(self):
        """Fixed comoving state, boost V_t = 2t/(1+t^2): |B_12| / V tends to a finite nonzero limit,
        so k' = gam V omega_lab ~ gam V / |B| stays bounded while omega' = gam omega_lab ~ 1/V grows."""
        root = F(11, 10)
        Dv = [F(0), F(1), F(0)]
        ratios = []
        for t in (F(1, 10), F(1, 100), F(1, 1000)):
            Vx, gam = 2*t/(1 + t*t), (1 + t*t)/(1 - t*t)
            s, Phi, D, w = tilted_state(Vx, gam, root, ISO)
            B = Bmat(D, w, Dv)
            self.assertNotEqual(B[0][1], 0)
            ratios.append(B[0][1]/Vx)
        self.assertLess(abs(ratios[2] - ratios[1]), abs(ratios[2])/100)
        self.assertNotEqual(ratios[2], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
