"""State sufficiency witnesses for AMT-STATE.md. Exact, no tolerance.

W3 · same U, fixed bulk/shear split, orthogonal pairs with |Dλ| > 0 on both lifts.
The profile is λ = εΛ(x) with Λ = m(1+s²)/2 written through a parameter s, where
dx/ds = 4s²/(κ₀(1+s²)²). x(s) contains an arctan, but every field and every x-derivative
is rational in s, because d/dx = J(s) d/ds with J = κ₀(1+s²)²/(4s²). So all identities
below are exact rational-function identities in (t, s, y, z).

Conventions follow amt_spin_flux_gauge (c = t_p = 1, v₀ = 0, constant u, a = (a₀, -α t_p R)).

H1 · history pair for PROPOSED R1 (SC1-RELAX.md): equal density and stress, unequal heat.
"""
from fractions import Fraction as Q

import amt_spin_flux as sf
import amt_spin_flux_gauge as g

ALPHA, PC, TP = sf.ALPHA, sf.PC, sf.TP
Poly = g.Poly
T, S, Y, Z = (Poly.var(i) for i in range(4))   # slot 1 holds the profile parameter s, not x


class Rat:
    """num/den with Poly entries in (t, s, y, z); d(1) is d/dx = J(s) ∂_s."""

    J = None   # set per profile: Rat

    def __init__(self, num, den=None):
        self.num = num if isinstance(num, Poly) else Poly.const(num)
        self.den = den if den is not None else Poly.const(1)

    @staticmethod
    def of(x):
        return x if isinstance(x, Rat) else Rat(x)

    def __add__(self, o):
        o = Rat.of(o)
        return Rat(self.num*o.den + o.num*self.den, self.den*o.den)

    __radd__ = __add__

    def __neg__(self):
        return Rat(-self.num, self.den)

    def __sub__(self, o):
        return self + (-Rat.of(o))

    def __rsub__(self, o):
        return Rat.of(o) - self

    def __mul__(self, o):
        o = Rat.of(o)
        return Rat(self.num*o.num, self.den*o.den)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = Rat.of(o)
        return Rat(self.num*o.den, self.den*o.num)

    def __eq__(self, o):
        o = Rat.of(o)
        return self.num*o.den == o.num*self.den

    def __hash__(self):
        raise TypeError("unhashable")

    def is_zero(self):
        return self.num == Poly()

    def partial(self, i):
        return Rat(self.num.d(i)*self.den - self.num*self.den.d(i), self.den*self.den)

    def d(self, i):
        """Coordinate derivative: t, x, y, z."""
        return self.J*self.partial(1) if i == 1 else self.partial(i)

    def at(self, p):
        return self.num.at(p)/self.den.at(p)


ZERO = Rat(0)


def jacobian(k0):
    return Rat(Poly.const(k0)*(1 + S*S)*(1 + S*S), S*S*4)


def dot(u, v):
    return sum((a*b for a, b in zip(u, v)), ZERO)


def curl(v):
    return (v[2].d(2) - v[1].d(3), v[0].d(3) - v[2].d(1), v[1].d(1) - v[0].d(2))


def div(v):
    return v[0].d(1) + v[1].d(2) + v[2].d(3)


def q_of(s):
    """PP 151 ledger, c = 1, v₀ = 0."""
    return 1 - dot(s["L"], s["L"]) - (dot(s["V"], s["V"]) + dot(s["R"], s["R"]))*(1/ALPHA)


def w3(m, k0, e0, e1, sign=1):
    """Two lifts with the same U and split. sign = ±1 picks R′± (κ₀ → sign·κ₀ in its pair).

    Lift A: R = εΛ dy, pair (εΛ, y).
    Lift B: R′ = ε(sign·m s dx + (Λ - m) dy), pair (ε(Λ-m), β′) with dβ′ = (sign·m s/(Λ-m)) dx + dy,
            whose reparametrization (λ′e^{-σκ₀β′}, e^{σκ₀β′}/(σκ₀)) is orthogonal (σ = sign).
    Returns the lifts with a₀ as a gradient (a₀ itself contains log(1+s²)).
    """
    Rat.J = jacobian(k0)
    eps = Rat(T*e1 + e0)
    m = Q(m)
    lam_hat = Rat((1 + S*S)*(m/2))
    P = Rat(S*(sign*m))
    M = lam_hat - m
    V = (ZERO, lam_hat*(e1*TP), ZERO)
    zero3 = (ZERO, ZERO, ZERO)
    A = dict(L=zero3, V=V, R=(ZERO, eps*lam_hat, ZERO), grad_a0=(ZERO,)*4,
             pair=(eps*lam_hat, (ZERO, Rat(1), ZERO)))
    k = ALPHA*TP*e1
    B = dict(L=zero3, V=V, R=(eps*P, eps*M, ZERO),
             # ∂_μ a₀ = (∂_t, ∂_x, ∂_y, ∂_z) solving ∂_i a₀ = ∂_t a_i + αV_i; ∂_t a₀ = 0.
             grad_a0=(ZERO, P*(-k), Rat(m*k), ZERO),
             pair=(eps*M, (P/M, Rat(1), ZERO)))
    return A, B, dict(lam_hat=lam_hat, P=P, M=M, eps=eps, kappa=sign*Q(k0), m=m)


def potential(s):
    return tuple(r*(-ALPHA*TP) for r in s["R"])


def faraday_residual(s):
    """∂_i a₀ - ∂_t a_i - αV_i, i = x, y, z (zero for a Faraday-consistent a₀)."""
    a = potential(s)
    return tuple(s["grad_a0"][i+1] - a[i].d(0) - s["V"][i]*ALPHA for i in range(3))


def field_at(s, p, a0_value=Q(0)):
    """sf.Field jets of a = (a₀, -α t_p R) at p = (t, s, y, z). a₀'s value is an unstored constant."""
    a = (None,) + potential(s)
    first = [[s["grad_a0"][n] for n in range(4)]] + [[a[m].d(n) for n in range(4)] for m in (1, 2, 3)]
    val = (a0_value,) + tuple(x.at(p) for x in a[1:])
    da = sf.tensor(2, lambda m, n: first[m][n].at(p))
    dda = sf.tensor(3, lambda m, n, r: first[m][n].d(r).at(p))
    return sf.Field(val, da, dda, None)


# ---- H1: history pair under PROPOSED R1 ----

def simple_shear_phi(k):
    """Φ = (tr B − 3)/2 for B = F Fᵀ, F a unit simple shear of amount k at s = 1."""
    return Q(k)**2/2


def r1_rest(s, phi, heat, m):
    """Isotropic-memory rest state of R1: (b, e, c_T², c_L²), with B = I unless phi given."""
    s, heat, m = Q(s), Q(heat), Q(m)
    mu = ALPHA*s*s
    b = s*s/2 + mu*Q(phi)
    e = (m + heat)*s + b
    w_ = s*(m + heat + s)
    return dict(b=b, e=e, cT2=mu/w_, cL2=s*s/w_ + 4*mu/(3*w_))
