"""Exact topology audit for AMT-TOPOLOGY.md. Not a solver; no tolerance.

G is P(x, y, z) exp(-m r²/2) with Fraction coefficients (m = 0: a polynomial).
Vectors are 3-tuples of G on the flat rest slice: a one-form shares components
with its vector, and the two-form Ω is carried by b = (Ω_yz, Ω_zx, Ω_xy).
The same class serves as a polynomial ring in (λ, β, ·) for the Clebsch plane.
"""
from fractions import Fraction as Q
from math import isqrt

import amt_channels as a


class G:
    __slots__ = ("p", "m")
    __hash__ = None

    def __init__(self, p=None, m=0):
        self.p = {k: Q(v) for k, v in (p or {}).items() if v}
        self.m = m

    @staticmethod
    def of(v):
        return v if isinstance(v, G) else G({(0, 0, 0): v})

    def _join(self, o, sign):
        o = G.of(o)
        if not o.p:
            return self
        if not self.p:
            return G({k: sign*v for k, v in o.p.items()}, o.m)
        if o.m != self.m:
            raise ValueError("mixed Gaussian weights")
        p = dict(self.p)
        for k, v in o.p.items():
            p[k] = p.get(k, 0) + sign*v
        return G(p, self.m)

    def __add__(self, o):
        return self._join(o, 1)

    __radd__ = __add__

    def __sub__(self, o):
        return self._join(o, -1)

    def __rsub__(self, o):
        return G.of(o)._join(self, -1)

    def __neg__(self):
        return G({k: -v for k, v in self.p.items()}, self.m)

    def __mul__(self, o):
        o = G.of(o)
        p = {}
        for k, v in self.p.items():
            for l, w in o.p.items():
                e = tuple(i+j for i, j in zip(k, l))
                p[e] = p.get(e, 0) + v*w
        return G(p, self.m + o.m)

    __rmul__ = __mul__

    def __eq__(self, o):
        o = G.of(o)
        return self.p == o.p and (self.m == o.m or not self.p)

    def d(self, i):
        p = {}
        for k, v in self.p.items():
            if k[i]:
                e = tuple(n - (j == i) for j, n in enumerate(k))
                p[e] = p.get(e, 0) + k[i]*v
            if self.m:
                e = tuple(n + (j == i) for j, n in enumerate(k))
                p[e] = p.get(e, 0) - self.m*v
        return G(p, self.m)

    def poly(self, x):
        """Polynomial factor at a point. The Gaussian factor is positive."""
        return sum(v*Q(x[0])**k[0]*Q(x[1])**k[1]*Q(x[2])**k[2] for k, v in self.p.items())

    def integral(self):
        """Integral over R³ in units of (2π/m)^(3/2)."""
        if not self.p:
            return Q(0)
        if self.m < 1:
            raise ValueError("not integrable")

        def moment(n):
            if n % 2:
                return Q(0)
            out = Q(1)
            for j in range(1, n, 2):
                out *= j
            return out / Q(self.m)**(n // 2)

        return sum(v*moment(k[0])*moment(k[1])*moment(k[2]) for k, v in self.p.items())


X, Y, Z = (G({e: 1}) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
GAUSS = G({(0, 0, 0): 1}, 1)        # exp(-r²/2)


def grad(f):
    return tuple(f.d(i) for i in range(3))


def div(v):
    return v[0].d(0) + v[1].d(1) + v[2].d(2)


def curl(v):
    return (v[2].d(1) - v[1].d(2), v[0].d(2) - v[2].d(0), v[1].d(0) - v[0].d(1))


def dot(u, v):
    return u[0]*v[0] + u[1]*v[1] + u[2]*v[2]


def cross(u, v):
    return (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0])


def times(f, v):
    return tuple(G.of(f)*x for x in v)


def plus(u, v):
    return tuple(x + y for x, y in zip(u, v))


def clebsch(lam, beta):
    """PP (1.1)-(1.2): rotational velocity R = λ dβ and b = dual of dλ ∧ dβ."""
    return times(lam, grad(beta)), cross(grad(lam), grad(beta))


def helicity(pot, b):
    """∫ pot · b in units of (2π/m)^(3/2), m the weight of the product."""
    return dot(pot, b).integral()


# ---- the Clebsch plane: x = λ, y = β -------------------------------------------

def liouville_drift(xl, xb):
    """(dλ, dβ) components of L_X(λ dβ) for X = xl ∂_λ + xb ∂_β."""
    return X*xb.d(0), X*xb.d(1) + xl


def area_drift(xl, xb):
    """L_X(dλ ∧ dβ) / (dλ ∧ dβ)."""
    return xl.d(0) + xb.d(1)


def reparam(lam, dl, db, g1, g2):
    """(λ, β) -> (λ/g′(β), g(β)) on a jet; g1 = g′(β), g2 = g″(β). Returns λ, dλ, dβ."""
    return (lam/g1, tuple(x/g1 - lam*g2/g1**2*y for x, y in zip(dl, db)),
            tuple(g1*y for y in db))


# ---- contraction to uniform rest ---------------------------------------------

def scale(s, v):
    return tuple(s*x for x in v)


def contract_fields(f, s):
    """Every load times s, β fixed: q_s = 1 - s²(1 - q), Ω_s = sΩ."""
    return a.Fields(s*f.v0, scale(s, f.longitudinal), scale(s, f.slip), s*f.lam,
                    scale(s, f.dl), f.db)


def contract_rest(z, s):
    """The same path on the rest image only: H_s(U) = S(u, q_s) + sA."""
    return a.Channels(1 - s*s*(1 - z.q), scale(s, z.slip), scale(s, z.omega))


# ---- the q = κ r² touch -------------------------------------------------------

def rnorm(x):
    """Exact Euclidean norm of a rational point whose norm is rational."""
    n2 = sum(Q(v)**2 for v in x)
    p, q = isqrt(n2.numerator), isqrt(n2.denominator)
    if Q(p, q)**2 != n2:
        raise ValueError("irrational norm")
    return Q(p, q)


def radial_div(x, power):
    """Flat divergence of x r^power: trace of δ_ij r^p + p x_i x_j r^(p-2)."""
    r = rnorm(x)
    return 3*r**power + power*sum(Q(v)**2 for v in x)*r**(power - 2)
