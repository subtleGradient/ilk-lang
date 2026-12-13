"""Rational equilibrium and moving-virial controls, AST-HEAT-RETURN freeze 2f49a09."""
from fractions import Fraction as Q

import numpy as np

from ast_heat import Parcel, vector
from sc1_relax_check import ALPHA, ETA, I, dev


def equilibrium(y, d):
    """Return W/μ, λ and the three inverse metric entries in the optical stress axes."""
    a, b, c = map(Q, y)
    assert a*b*c == 1 and a <= b <= c and d > 0
    f = [Q(d)/(x+d) for x in (a, b, c)]
    pressure = (c-b)/(f[1]+f[2])
    W = (b-a+f[1]*pressure)/f[0]
    return W, pressure/W, tuple(1-x for x in f)


def axial(mass, null):
    """Generate exact currents using a unit field, then scale its quadratic weight."""
    y, d, volume = ((Q(1, 4), Q(2), Q(2)), Q(2), Q(6)) if null else (
        (Q(1, 2), Q(1, 2), Q(4)), Q(12), Q(50))
    root = Q(1, 2)
    gamma = np.diag([1/x for x in y])
    E = vector(0, Q(-1, 3) if null else 0, 0)
    p = Parcel(I*root, gamma, mass, d/root**2, root, volume, E, vector(0, 0, 1))
    W, lam, w = equilibrium(y, d)
    scale = W*p.body.mu/p.T[0, 0]
    assert p.body.s > scale*p.U
    assert not dev(p.body.mu*p.body.Y/2+scale*p.J @ gamma).any()
    return p.body, scale*p.T, lam, w


def budget(body, field, boost):
    """Total lab spatial trace less background and three times label excess."""
    g, q = boost[0, 0], boost[1:, 0]
    s, r = body.s, g-1
    n = s*g-1
    total = boost @ (body.T+field) @ boost.T
    V = np.trace(total[1:, 1:])-Q(3, 2)-3*n
    phi = (np.trace(body.Y)-3)/2
    base = (Q(3, 2)*(s-1+2*s*r/3)**2 + s*(body.m+body.heat+s/3)*r*r
            + s*(2*body.m-1+2*body.heat)*r)
    shear = body.mu*(3*phi+2*phi*(q @ q)-q @ dev(body.Y) @ q)
    field_lab = boost @ field @ boost.T
    trace = np.trace(field_lab[1:, 1:])
    assert V == base+shear+trace
    assert trace-field_lab[0, 0] == np.sum(ETA*field)
    assert V >= base-34*ALPHA*s*s*r*r
    return V, trace


def dilation(field, metric, velocity, gradient):
    """X=(0,x−vt), gradient=X·∂m. Compare direct Lie contraction with trace identity."""
    J = np.zeros((4, 4), dtype=object)
    J[1:, 0] = -velocity
    J[1:, 1:] = I
    assert np.sum(metric*field) == 0
    lie = gradient+J.T @ metric+metric @ J
    K = np.concatenate(([Q(1)], velocity))
    energy = -field[0] @ metric @ K
    return np.sum(field*lie)/2, energy, np.sum(field*gradient)/2
