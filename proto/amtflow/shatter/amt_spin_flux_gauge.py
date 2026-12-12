"""Same A, same U, same stored state: exact witnesses for AMT-SPIN-FLUX §Same A ≠ same U.

Polynomials in (t, x, y, z) with Fraction coefficients, c = t_p = 1 as in
amt_spin_flux. A state is a lift (L, V, R) with the u and v₀ = 0 of the
plane sector; U sees only q, V and Ω = dR. The 4-potential a = (a₀, -α t_p R)
is ours. Its a₀ solves ∂_i a₀ = ∂₀ a_i + αV_i, which is Faraday-consistent
Cauchy data at t = 0. Ampère then fixes ∂_t V, which no compared observable
uses.
"""
from fractions import Fraction as Q

import amt_spin_flux as sf

ALPHA, PC, TP = sf.ALPHA, sf.PC, sf.TP
VARS = 4


class Poly(dict):
    """Sparse polynomial {(et, ex, ey, ez): coefficient}."""

    @staticmethod
    def const(c):
        return Poly({(0, 0, 0, 0): Q(c)}) if c else Poly()

    @staticmethod
    def var(i):
        e = [0]*VARS
        e[i] = 1
        return Poly({tuple(e): Q(1)})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly.const(other)
        out = Poly(self)
        for k, v in other.items():
            out[k] = out.get(k, 0) + v
            if out[k] == 0:
                del out[k]
        return out

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, Poly) else Poly.const(-other))

    def __rsub__(self, other):
        return Poly.const(other) - self

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly({k: v*other for k, v in self.items() if v*other})
        out = Poly()
        for k1, v1 in self.items():
            for k2, v2 in other.items():
                k = tuple(a+b for a, b in zip(k1, k2))
                out[k] = out.get(k, 0) + v1*v2
                if out[k] == 0:
                    del out[k]
        return out

    __rmul__ = __mul__

    def d(self, i):
        out = Poly()
        for k, v in self.items():
            if k[i]:
                e = list(k)
                e[i] -= 1
                out[tuple(e)] = v*k[i]
        return out

    def at(self, point):
        total = Q(0)
        for k, v in self.items():
            term = v
            for p, e in zip(point, k):
                term *= Q(p)**e
            total += term
        return total


T, X, Y, Z = (Poly.var(i) for i in range(4))
ZERO = Poly()


def dot(u, v):
    return sum((a*b for a, b in zip(u, v)), ZERO)


def curl(v):
    return (v[2].d(2) - v[1].d(3), v[0].d(3) - v[2].d(1), v[1].d(1) - v[0].d(2))


def div(v):
    return v[0].d(1) + v[1].d(2) + v[2].d(3)


def grad(f):
    return (f.d(1), f.d(2), f.d(3))


class Lift(dict):
    """Keys: L, V, R (spatial covector triples of Poly), a0 (Poly), pair (λ, dβ) or None."""


def q_poly(s):
    """PP 151 ledger with c = 1, v₀ = 0."""
    return 1 - dot(s["L"], s["L"]) - (dot(s["V"], s["V"]) + dot(s["R"], s["R"]))*(1/ALPHA)


def potential(s):
    """Lower a_μ = (a₀, -α t_p R)."""
    return (s["a0"], *(r*(-ALPHA*TP) for r in s["R"]))


def field_at(s, point):
    """amt_spin_flux.Field jets (a, ∂a, ∂∂a) of the lift's potential at a point."""
    a = potential(s)
    return sf.Field(tuple(p.at(point) for p in a),
                    sf.tensor(2, lambda m, n: a[m].d(n).at(point)),
                    sf.tensor(3, lambda m, n, r: a[m].d(n).d(r).at(point)), None)


def a_tensor(s):
    """Lower A_μν = ∂_μ a_ν - ∂_ν a_μ as polynomials."""
    a = potential(s)
    return tuple(tuple(a[n].d(m) - a[m].d(n) for n in range(4)) for m in range(4))


def intended_a(s):
    """A from AMT channels: A_0i = -α V_i, A_ij = -α t_p (dR)_ij."""
    V, R = s["V"], s["R"]
    om = [[R[j-1].d(i) - R[i-1].d(j) if i and j else ZERO for j in range(4)] for i in range(4)]
    return tuple(tuple(
        ZERO if m == n else
        (V[n-1]*(-ALPHA) if m == 0 else (V[m-1]*ALPHA if n == 0 else om[m][n]*(-ALPHA*TP)))
        for n in range(4)) for m in range(4))


# ---- W1: magnitude-preserving rotation of R (non-orthogonal second pair) ----

def w1(e0, e1):
    eps = e0 + e1*T
    R1 = (ZERO, eps*(X*X+1)*Q(1, 2), ZERO)
    R2 = (eps*X, eps*(X*X-1)*Q(1, 2), ZERO)
    V = (ZERO, Poly.const(e1)*TP*X*X*Q(1, 2), ZERO)
    a01 = Poly.const(-ALPHA*TP*e1)*Y*Q(1, 2)
    a02 = Poly.const(-ALPHA*TP*e1)*X*X*Q(1, 2) + Poly.const(ALPHA*TP*e1)*Y*Q(1, 2)
    zero3 = (ZERO, ZERO, ZERO)
    return (Lift(L=zero3, V=V, R=R1, a0=a01, pair=(eps*(X*X+1)*Q(1, 2), (ZERO, Poly.const(1), ZERO))),
            Lift(L=zero3, V=V, R=R2, a0=a02, pair=None))


def w1_second_pair(e0, x):
    """(λ′, dβ′) for R2 at t = 0, β′ = y + ln|x²-1| (x² ≠ 1). dβ′ is rational."""
    return e0*(x*x-1)/2, (2*x/(x*x-1), Q(1), Q(0))


# ---- W2: load-partition trade with orthogonal pairs, time-dependent shift ----

def w2(c0, c1):
    cc = c0 + c1*T
    lam1 = cc*(1 + X*X*ALPHA)*Q(1, 2)
    lam2 = lam1 - cc
    V = (ZERO, Poly.const(c1*ALPHA*TP)*X*X*Q(1, 2), ZERO)
    zero3 = (ZERO, ZERO, ZERO)
    dbeta = (ZERO, Poly.const(1), ZERO)
    return (Lift(L=zero3, V=V, R=(ZERO, lam1, ZERO), a0=Poly.const(-ALPHA*TP*c1)*Y*Q(1, 2),
                 pair=(lam1, dbeta)),
            Lift(L=(cc*X, ZERO, ZERO), V=V, R=(ZERO, lam2, ZERO),
                 a0=Poly.const(ALPHA*TP*c1)*Y*Q(1, 2), pair=(lam2, dbeta)))


# ---- the published remaps on a polynomial plane state ----

def plane_state(d):
    """λ = d(1 + x + t), β = y, R = λ dy, V from Faraday."""
    lam = d*(1 + X + T)
    return lam


def shear_remap_q_shift(lam, c2):
    """(λ + c₂β, β) with β = y: |R′|² - |R|²."""
    return (lam + Y*c2)*(lam + Y*c2) - lam*lam


def beta_remap_q_shift(lam, c4):
    """(λ, β + 2c₄λ): R′ = λ(2c₄∂λ + dy); |R′|² - |R|²."""
    g = grad(lam)
    rp = (lam*g[0]*(2*c4), lam*(g[1]*(2*c4) + 1), lam*g[2]*(2*c4))
    return dot(rp, rp) - lam*lam
