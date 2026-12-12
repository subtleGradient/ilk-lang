"""Transverse AMT wave currents: perturbation, linear and total. See AMT-WAVE-CURRENT.md.

Exact Fractions only. Lower skew A in, upper currents out, x^0 = ct, first
index = transport, second = the conserved charge (as in amt_channels). Reuses
the audited channel algebra; adds no channel, field or tuned coefficient.
PROPOSED AC-W2 is `wave(m, A)`; everything else is an audit instrument.
"""
from fractions import Fraction as Q

import amt_channels as a


def scale(k, v):
    return tuple(k*x for x in v)


def raise2(x):
    return a.transform(a.ETA, x)


def lower_vector(v):
    return tuple(a.ETA[i][i]*v[i] for i in range(4))


def minkowski(v, w=None):
    w = v if w is None else w
    return sum(a.ETA[i][i]*v[i]*w[i] for i in range(4))


def add(*xs):
    return a.matrix(lambda i, j: sum(x[i][j] for x in xs))


def times(k, x):
    return a.matrix(lambda i, j: k*x[i][j])


def eb(x):
    """Dimensionless (e, b) of lower skew A: A_0i = -e_i, (A_yz, A_zx, A_xy) = -b.

    For AMT data e = αV/c and b = α t_p Ω (yz, zx, xy), as in amt_channels.skew.
    """
    return (tuple(-x[0][i] for i in (1, 2, 3)), (-x[2][3], -x[3][1], -x[1][2]))


def from_eb(e, b):
    """Lower skew A from dimensionless (e, b); inverse of eb, layout of amt_channels.skew."""
    (ex, ey, ez), (bx, by, bz) = e, b
    return ((0, -ex, -ey, -ez), (ex, 0, -bz, by), (ey, bz, 0, -bx), (ez, -by, bx, 0))


def slip(m, x):
    """Physical V from lower A. Inverse of the U_0i entry, nothing else."""
    return tuple(-m.c*x[0][i]/m.alpha for i in (1, 2, 3))


def pair(x, y):
    """Upper x^{μα} y^ν_α - η^{μν} (x:y)/4 for lower x, y."""
    big_x, big_y = raise2(x), raise2(y)
    trace = Q(a.contract(x, y), 4)
    return a.matrix(lambda i, j: sum(big_x[i][k]*a.ETA[k][k]*big_y[j][k] for k in range(4))
                    - a.ETA[i][j]*trace)


def maxwell(x, dx=None):
    """Quadratic Maxwell form of A, or its derivative along dx. No coefficient."""
    if dx is None:
        return pair(x, x)
    return add(pair(dx, x), pair(x, dx))


def kappas(m):
    """Quadratic coefficients compared here. Only AC-W2 is proposed."""
    return {
        "AC-W2 PP stress work": m.pc/m.alpha,
        "CM photon inertia": 2*m.pc/m.alpha,
        "AC-W1 PP ledger": 2*m.pc/m.alpha**3,
    }


def wave(m, x, dx=None, kappa=None):
    """PROPOSED AC-W2 perturbation current κ M(A), κ = P_c/α unless given."""
    k = m.pc/m.alpha if kappa is None else kappa
    return times(k, maxwell(x, dx))


def linear(m, x, weight=1):
    """PP's skew current weight·P_c A (upper). Linear, so also its own derivative."""
    return times(weight*m.pc, raise2(x))


def background(m):
    """PP 269 vacuum stress Σ_vac = -P_c η, raised. Constant, so zero derivative."""
    return times(-m.pc, a.ETA)


def total(m, x, kappa=None, dx=None):
    """Σ_vac + P_c A + κ M(A), or its derivative along dx."""
    if dx is None:
        return add(background(m), linear(m, x), wave(m, x, kappa=kappa))
    return add(linear(m, dx), wave(m, x, dx, kappa))


def divergence(dj):
    """dj[μ] = ∂_μ J (upper). Returns ∂_μ J^{μν}."""
    return tuple(sum(dj[mu][mu][nu] for mu in range(4)) for nu in range(4))


def cyclic(dx):
    """(dA)_{λμν} for all λ<μ<ν, from dx[λ] = ∂_λ A (lower)."""
    return tuple(dx[l][i][j] + dx[i][j][l] + dx[j][l][i]
                 for l in range(4) for i in range(l+1, 4) for j in range(i+1, 4))


def observer_current(j, xi):
    """Energy current -J^{μν} ξ_ν seen by the unit observer ξ (upper)."""
    xl = lower_vector(xi)
    return tuple(-sum(j[mu][nu]*xl[nu] for nu in range(4)) for mu in range(4))


def observer_density(j, xi):
    """Energy-momentum density -ξ_μ J^{μν} seen by ξ (the other contraction)."""
    xl = lower_vector(xi)
    return tuple(-sum(xl[mu]*j[mu][nu] for mu in range(4)) for nu in range(4))


def future_causal(v):
    return v[0] > 0 and minkowski(v) <= 0


def energy(j):
    return j[0][0]


def energy_flux(m, j):
    return tuple(m.c*j[i][0] for i in (1, 2, 3))


def momentum(m, j):
    return tuple(j[0][i]/m.c for i in (1, 2, 3))


def stress_work(m, x, normal, weight=1):
    """Outgoing power n_j Π_ji V_i of the linear PP momentum flux Π = weight·P_c A^{ji}."""
    v = slip(m, x)
    big = raise2(x)
    return sum(normal[j-1]*weight*m.pc*big[j][i]*v[i-1]
               for j in (1, 2, 3) for i in (1, 2, 3))


def stored_rate(m, x, dx, weight=1):
    """-Π_ji ∂_j V_i: power of the linear PP stress into the medium per volume."""
    big = raise2(x)
    dv = tuple(slip(m, d) for d in dx)  # dv[μ][i] = ∂_μ V_i
    return -sum(weight*m.pc*big[j][i]*dv[j][i-1] for j in (1, 2, 3) for i in (1, 2, 3))


def ledger_load(m, z):
    """PP 4.1 load P_c(1-q) of audited channels. A state diagnostic, not a density here."""
    return m.pc*(1-z.q)


def plane(m, n, pol, right, left):
    """Clebsch-backed plane jets along unit n with polarization pol ⟂ n.

    β = pol·x, λ = p(z) + g(w), z, w = (n·x ∓ ct)/ℓ, V = (g' - p') pol, so the
    matrix-orientation pair holds (AMT-CHANNELS C1, σ = +1). right/left are
    (f, f', f'') at the point. Returns audited channels and ∂_0..∂_3 tangents.
    Raises outside 0 < q ≤ 1: a stop, never a clip.
    """
    if a.dot(n, n) != 1 or a.dot(pol, pol) != 1 or a.dot(n, pol) != 0:
        raise ValueError("unit n and unit polarization orthogonal to it required")
    ell = Q(m.c*m.tp)
    p, dp, ddp = right
    g, dg, ddg = left
    zero = (0, 0, 0)
    f = a.Fields(0, zero, scale(dg-dp, pol), p+g, scale((dp+dg)/ell, n), pol)
    d0 = a.Fields(0, zero, scale((ddp+ddg)/ell, pol), (dg-dp)/ell,
                  scale((ddg-ddp)/ell**2, n), zero)

    def dx(k):
        return a.Fields(0, zero, scale(n[k]*(ddg-ddp)/ell, pol), n[k]*(dp+dg)/ell,
                        scale(n[k]*(ddp+ddg)/ell**2, n), zero)

    z = a.forward(m, f)
    return z, (a.tangent(m, f, d0), *(a.tangent(m, f, dx(k)) for k in range(3)))


def jets(m, z, dz):
    """Lower A and ∂_μ A of audited channels."""
    return a.skew(m, z), tuple(a.skew(m, d) for d in dz)
