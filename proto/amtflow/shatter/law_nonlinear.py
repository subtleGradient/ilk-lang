"""Plane-wave principal form of SC-1 + invariant nonlinear field energy (LAW-NONLINEAR.md, freeze 54f5513).

ℒ = −e(s) − K(s)F + ½c_FF F² + c_FG F G + ½c_GG G²,  F = (B² − E²)/2,  G = E·B,  K = αs² (shared)
or K = α (control). Exact Fractions. Signature −+++, c = ρ_τ = n₀ = 1, P_c = ½.

A plane wave with phase k·x − ωt, |k| = 1, ω = v, has ∂_μ q = k_μ q′ with k_μ = (−v, k̂).
The quadratic Lagrangian is ½ q′ᵀ P(v) q′ in the amplitudes
  0..2  ζ′ (ψ^A = x^A + ζ^A),   3..5  a′_i,   6  a′_0.
P(v) is the action principal form; temporal gauge drops slot 6.
"""
from fractions import Fraction as Q
from itertools import combinations

ALPHA = Q(1, 137)
NV = 7


class Jet:
    """c + g·z + ½zᵀHz in NV variables."""

    def __init__(self, c, g=None, H=None):
        self.c = Q(c)
        self.g = g or [Q(0)]*NV
        self.H = H or [[Q(0)]*NV for _ in range(NV)]

    @staticmethod
    def var(i):
        j = Jet(0)
        j.g[i] = Q(1)
        return j

    @staticmethod
    def of(x):
        return x if isinstance(x, Jet) else Jet(x)

    def __add__(self, o):
        o = Jet.of(o)
        return Jet(self.c + o.c, [a + b for a, b in zip(self.g, o.g)],
                   [[a + b for a, b in zip(r, s)] for r, s in zip(self.H, o.H)])

    __radd__ = __add__

    def __neg__(self):
        return self*(-1)

    def __sub__(self, o):
        return self + (-Jet.of(o))

    def __rsub__(self, o):
        return Jet.of(o) - self

    def __mul__(self, o):
        if not isinstance(o, Jet):
            o = Q(o)
            return Jet(self.c*o, [a*o for a in self.g], [[a*o for a in r] for r in self.H])
        return Jet(self.c*o.c, [self.c*b + o.c*a for a, b in zip(self.g, o.g)],
                   [[self.c*o.H[i][j] + o.c*self.H[i][j] + self.g[i]*o.g[j] + self.g[j]*o.g[i]
                     for j in range(NV)] for i in range(NV)])

    __rmul__ = __mul__

    def apply(self, f0, f1, f2):
        return Jet(f0, [f1*a for a in self.g],
                   [[f1*self.H[i][j] + f2*self.g[i]*self.g[j] for j in range(NV)] for i in range(NV)])

    def recip(self):
        c = self.c
        return self.apply(1/c, -1/c**2, 2/c**3)

    def __truediv__(self, o):
        return self*Jet.of(o).recip()

    def pow1(self, p):
        assert self.c == 1
        p = Q(p)
        return self.apply(Q(1), p, p*(p - 1))


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1] - a[1][1]*a[2][0]))


def principal_form(v, khat, E0, B0, m, cFF=0, cFG=0, cGG=0, shared=True):
    """P(v) (7×7) at material rest, s = 1, background fields E0, B0 (E_i = F_0i, B = (F_yz, F_zx, F_xy))."""
    v = Q(v)
    kl = [-v] + [Q(x) for x in khat]                 # k_μ
    z = [Jet.var(i) for i in range(NV)]
    zeta, a = z[0:3], [z[6]] + z[3:6]                # a_μ = (a₀, a₁, a₂, a₃)
    ginv = [-1, 1, 1, 1]
    Psi = [[(Jet(1) if mu == A + 1 else Jet(0)) + zeta[A]*kl[mu] for mu in range(4)] for A in range(3)]
    h = [[sum((Psi[A][mu]*Psi[B][mu]*ginv[mu] for mu in range(4)), Jet(0)) for B in range(3)]
         for A in range(3)]
    dh = det3(h)
    s = dh.pow1(Q(1, 2))
    minors = (h[1][1]*h[2][2] - h[1][2]*h[2][1]) + (h[0][0]*h[2][2] - h[0][2]*h[2][0]) \
        + (h[0][0]*h[1][1] - h[0][1]*h[1][0])
    phi = (s.pow1(Q(2, 3))*(minors/dh) - 3)*Q(1, 2)
    e = s*Q(m) + s*s*Q(1, 2) + s*s*phi*ALPHA
    F0 = [[Q(0)]*4 for _ in range(4)]
    for i in range(3):
        F0[0][i+1], F0[i+1][0] = Q(E0[i]), -Q(E0[i])
    for (i, j), b in zip(((2, 3), (3, 1), (1, 2)), B0):
        F0[i][j], F0[j][i] = Q(b), -Q(b)
    F = [[a[nu]*kl[mu] - a[mu]*kl[nu] + F0[mu][nu] for nu in range(4)] for mu in range(4)]
    E = [F[0][i] for i in (1, 2, 3)]
    B = [F[2][3], F[3][1], F[1][2]]
    dot = lambda x, y: sum((p*q for p, q in zip(x, y)), Jet(0))
    Finv = (dot(B, B) - dot(E, E))*Q(1, 2)
    G = dot(E, B)
    K = s*s*ALPHA if shared else Jet(ALPHA)
    L = -e - K*Finv + Finv*Finv*(Q(cFF)/2) + Finv*G*Q(cFG) + G*G*(Q(cGG)/2)
    return L.H


def temporal(P):
    return [row[:6] for row in P[:6]]


def det(M):
    M = [list(map(Q, r)) for r in M]
    n, d = len(M), Q(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Q(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c]/M[c][c]
            if f:
                M[r] = [x - f*y for x, y in zip(M[r], M[c])]
    return d


def psd(M):
    n = len(M)
    return all(det([[M[i][j] for j in idx] for i in idx]) >= 0
               for r in range(1, n + 1) for idx in combinations(range(n), r))


def pd(M):
    return all(det([row[:r] for row in M[:r]]) > 0 for r in range(1, len(M) + 1))


def split(P0, Pp, Pm):
    """From P(0), P(1), P(−1): kinetic M and linear J with P(v) = v²M + vJ + P(0)."""
    n = len(P0)
    M = [[(Pp[i][j] + Pm[i][j])/2 - P0[i][j] for j in range(n)] for i in range(n)]
    J = [[(Pp[i][j] - Pm[i][j])/2 for j in range(n)] for i in range(n)]
    return M, J


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def transverse_basis(k):
    t1 = cross(k, (1, 0, 0))
    if all(x == 0 for x in t1):
        t1 = cross(k, (0, 1, 0))
    return t1, cross(k, t1)


def ells(k, E0, B0, pol):
    """ℓ_F, ℓ_G at v = 1 for potential amplitude pol (δe = −pol, δb = k̂ × pol)."""
    de = [-Q(x) for x in pol]
    db = cross(k, pol)
    d = lambda x, y: sum(Q(p)*Q(q) for p, q in zip(x, y))
    return d(B0, db) - d(E0, de), d(E0, db) + d(B0, de)


def need(m):
    """K′²/(A − C) at s = 1 for shared K = αs²: (2α)²/(m − 4α/3)."""
    return (2*ALPHA)**2/(Q(m) - 4*ALPHA/3)
