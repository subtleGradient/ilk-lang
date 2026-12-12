"""Exact local AMT audit, not a material solver. See AMT-CHANNELS.md.

Use integers and Fractions. Lower matrices are covariant, currents are
contravariant, x^0 = ct. Spatial entries and derivatives in Fields are
already in the fixed metric-rest triad. No field has a default.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from typing import NamedTuple


@dataclass(frozen=True)
class Medium:
    c: Q
    rho: Q
    alpha: Q
    tp: Q

    def __post_init__(self):
        if not (self.c > 0 and self.rho > 0 and self.alpha > 0 and self.tp > 0):
            raise ValueError("positive reference constants required")

    @property
    def pc(self):
        return self.rho * self.c**2 * Q(1, 2)


class Fields(NamedTuple):
    v0: Q
    longitudinal: tuple
    slip: tuple
    lam: Q
    dl: tuple
    db: tuple


class Channels(NamedTuple):
    q: Q
    slip: tuple
    omega: tuple  # yz, zx, xy


def dot(a, b):
    if len(a) != len(b):
        raise ValueError("incomplete vector")
    return sum(x*y for x, y in zip(a, b))


def wedge(a, b):
    ax, ay, az = a
    bx, by, bz = b
    return ay*bz-az*by, az*bx-ax*bz, ax*by-ay*bx


def split_mode(k, dh, bare):
    """One real sine/cosine coefficient of v - λ dβ. No harmonic inference."""
    if any(len(v) != 3 for v in (k, dh, bare)):
        raise ValueError("three rest components required")
    if not dot(k, k):
        raise ValueError("supply the physical harmonic split separately")
    w = tuple(x+y for x, y in zip(dh, bare))
    factor = Q(dot(k, w), dot(k, k))
    longitudinal = tuple(factor*x for x in k)
    return longitudinal, tuple(x-y for x, y in zip(w, longitudinal))


def admissible(q):
    if not 0 < q <= 1:
        raise ValueError(f"outside subcritical domain: q={q}")


def forward(m, f):
    """Use the unsimplified rotation speed, even for zero dλ."""
    if any(len(v) != 3 for v in (f.longitudinal, f.slip, f.dl, f.db)):
        raise ValueError("three rest components required")
    bulk = f.v0**2 + dot(f.longitudinal, f.longitudinal)
    shear = dot(f.slip, f.slip) + f.lam**2 * dot(f.db, f.db)
    q = 1 - Q(bulk, m.c**2) - Q(shear, m.alpha*m.c**2)
    admissible(q)
    return Channels(q, f.slip, wedge(f.dl, f.db))


def tangent(m, f, d):
    """Push a directional derivative of the primitive fields through the ledger."""
    bulk = f.v0*d.v0 + dot(f.longitudinal, d.longitudinal)
    shear = (dot(f.slip, d.slip) + f.lam*d.lam*dot(f.db, f.db)
             + f.lam**2 * dot(f.db, d.db))
    dq = -2 * (Q(bulk, m.c**2) + Q(shear, m.alpha*m.c**2))
    dw = tuple(a+b for a, b in zip(wedge(d.dl, f.db), wedge(f.dl, d.db)))
    return Channels(dq, d.slip, dw)


def matrix(entry):
    return tuple(tuple(entry(i, j) for j in range(4)) for i in range(4))


ETA = matrix(lambda i, j: (-1, 1, 1, 1)[i] if i == j else 0)


def combine(a, x, b, y):
    return matrix(lambda i, j: a*x[i][j] + b*y[i][j])


def transform(l, x):
    """l x l^T; use l=η for raising *both* indices."""
    return matrix(lambda i, j: sum(l[i][k]*dot(x[k], l[j]) for k in range(4)))


def contract(x, y):
    return sum(dot(row, raised) for row, raised in zip(x, transform(ETA, y)))


def skew(m, z):
    x, y, w = (Q(m.alpha*v, m.c) for v in z.slip)
    a, b, d = (m.alpha*m.tp*o for o in z.omega)
    return ((0, -x, -y, -w), (x, 0, -d, b), (y, d, 0, -a), (w, -b, a, 0))


def lower(m, z, dz=None):
    """Rest U or its derivative in the same constant frame."""
    admissible(z.q)
    if dot(z.slip, z.slip) > m.alpha*m.c**2*(1-z.q):
        raise ValueError("slip alone exceeds the supplied PP load")
    if dz is None:
        temporal, spatial = -z.q, Q(1, z.q)
        a = skew(m, z)
    else:
        temporal, spatial = -dz.q, Q(-dz.q, z.q**2)
        a = skew(m, dz)
    return matrix(lambda i, j: a[i][j] if i != j else (temporal if i == 0 else spatial))


def reconstruct(m, u):
    """Inverse on the rest-matrix image only. Never reconstruct the potentials."""
    v = tuple(Q(-m.c*x, m.alpha) for x in u[0][1:])
    omega = tuple(Q(-u[i][j], m.alpha*m.tp) for i, j in ((2, 3), (3, 1), (1, 2)))
    z = Channels(-u[0][0], v, omega)
    if lower(m, z) != u:
        raise ValueError("not a reciprocal AMT matrix in the supplied rest frame")
    return z


def current(m, u):
    return transform(ETA, combine(m.pc, u, -m.pc, ETA))


def face(m, j, normal, speed):
    """Coordinate energy and three momenta per area per time, positive outward."""
    if len(normal) != 3 or dot(normal, normal) != 1 or abs(speed) >= m.c:
        raise ValueError("unit spatial normal and timelike face required")
    n = (Q(-speed, m.c), *normal)
    en, *mom = (dot(n, col) for col in zip(*j))
    return (m.c*en, *mom)


class Balance(NamedTuple):
    energy_rate: Q
    incoming_power: Q
    momentum_rate: tuple
    force: tuple

    def residual(self):
        return (self.energy_rate-self.incoming_power,
                *(a-b for a, b in zip(self.momentum_rate, self.force)))


def balance(m, dj):
    """dj[μ] = ∂_μ J. Force is minus spatial divergence, not acceleration."""
    temporal = dj[0][0]
    incoming = tuple(-sum(dj[i][i][k] for i in (1, 2, 3)) for k in range(4))
    return Balance(m.c*temporal[0], m.c*incoming[0], temporal[1:], incoming[1:])


def levi_civita_terms(z, dz, j):
    """Connection terms in ∇_μ J^μν for diagonal S. Torsion-free comparison only."""
    admissible(z.q)
    inv = (Q(-1, z.q), z.q, z.q, z.q)

    def ds(k, i, r):
        if i != r:
            return 0
        return -dz[k].q if i == 0 else Q(-dz[k].q, z.q**2)

    def gamma(r, i, k):
        return Q(inv[r], 2)*(ds(i, k, r) + ds(k, i, r) - ds(r, i, k))

    return tuple(sum(gamma(i, i, k)*j[k][r] + gamma(r, i, k)*j[i][k]
                     for i in range(4) for k in range(4)) for r in range(4))


def proposed_wave1(m, a, da=None):
    """PROPOSED AC-W1, free waves only. Upper current or directional derivative.

    Input is lower A (no S). Replace the symmetric current by the quadratic
    Maxwell current with coefficient fixed by the PP pure-slip energy.
    """
    def product(x, y):
        # Lower x_{iα} y_j^α - η_{ij} x:y/4
        trace = Q(contract(x, y), 4)
        return matrix(lambda i, j: sum(x[i][k]*ETA[k][k]*y[j][k] for k in range(4))
                      - ETA[i][j]*trace)

    if da is None:
        linear, quadratic = a, product(a, a)
    else:
        linear = da
        quadratic = combine(1, product(da, a), 1, product(a, da))
    return transform(ETA, combine(m.pc, linear, 2*m.pc/m.alpha**3, quadratic))
