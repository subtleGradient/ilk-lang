"""Rational local controls for SC1-LIMIT. No evolution or discretization."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import numpy as np

from amt_channels_check import boost
from sc1_recurrence_check import BOOSTS, same
from sc1_relax_check import ALPHA, ETA, GAMMA, I, MASSES, P, TAU, State, dev, inv, spatial


def transport(state, L, velocity_gradient):
    """Compare differentiated pushforward against spacetime evolution."""
    u = L[:, 0]
    A = L@velocity_gradient@ETA@L.T@ETA
    acc = A@u
    proj = ETA@ETA+np.outer(u, ETA@u)
    theta = np.trace(A)
    X = state.R.T@state.H
    same(state.psi@X, I)
    same(X@state.psi, proj)
    dp = -state.psi@A
    dh = dp@state.R.T+state.R@dp.T
    dH = -state.H@dh@state.H
    dX = ETA@dp.T@state.H+state.R.T@dH
    M = proj@A+np.outer(u, ETA@acc)
    same(dX, M@X)
    g = state.g
    B = state.root**2*X@g@X.T
    dB = (-Q(2, 3)*theta*B+state.root**2*(dX@g@X.T+X@g@dX.T-X@g@state.rate@g@X.T))
    t = np.trace(B@ETA)
    same(t, np.trace(state.Y))
    same(B@ETA@u, 0*u)
    same(dB, M@B+B@M.T-Q(2, 3)*theta*B+(t*B/3-B@ETA@B)/TAU)
    rest = (ETA@L.T@ETA@B@ETA@L@ETA)[1:, 1:]
    S = dev((velocity_gradient[1:, 1:]+velocity_gradient[1:, 1:].T)/2)
    D = dev(rest)
    diss = np.trace(D@D)
    same(np.trace(dB@ETA), 2*np.trace(S@rest)-diss/TAU)
    same(state.loss, state.mu*diss/(2*TAU))
    phi = (t-3)/2
    assert 0 <= (t/3-1)**2 <= diss
    assert np.trace((rest-I)@(rest-I)) <= 4*diss
    assert diss <= np.trace((rest-I)@(rest-I)) <= 4*phi*(phi+2)
    return rest


def flux(state, L, rest):
    g, q = L[0, 0], L[1:, 0]
    s, m, mu, heat = state.s, state.m, state.mu, state.heat
    phi = (np.trace(rest)-3)/2
    D = dev(rest)
    n = s*g-1
    heat_lab = s*heat*g
    energy = state.T[0, 0]-m-Q(1, 2)-(m+1)*n
    current = state.T[1:, 0]-(m+1)*s*q
    C = I+np.outer(q, q)/(g+1)
    elastic = mu*(2*phi*g*q-C@D@q)
    same(current, (m*s*(g-1)+heat_lab+s*n)*q+elastic)
    k = Q(1, 2)-2*ALPHA
    common = heat_lab*g+n*n/2+m*s*g*(g-1)
    lower = common+k*s*s*(q@q)+Q(2, 3)*mu*phi*g*g
    upper = common+(Q(1, 2)+ALPHA)*s*s*(q@q)+6*mu*phi*g*g
    assert 0 <= lower <= energy
    assert current@current <= upper**2 <= (9*lower)**2
    assert elastic@elastic <= (mu*(6*phi*g*g+q@q))**2


def cutoff():
    # phi=f(t/T)b(x/R); exact Hessian of phi² vs product rule.
    f, b, ft, ftt = Q(2, 3), Q(3, 5), Q(-1, 4), Q(7, 8)
    db = np.array([Q(1, 3), Q(-2, 3), Q(4, 9)], object)
    ddb = P+P.T
    for T, R in product((Q(1), Q(8)), (Q(1), Q(13), Q(169))):
        grad = np.array([ft*b/T, *(f*db/R)], object)
        hess = 0*ETA
        hess[0, 0] = ftt*b/T**2
        hess[0, 1:] = hess[1:, 0] = ft*db/(T*R)
        hess[1:, 1:] = f*ddb/R**2
        square = 2*np.outer(grad, grad)+2*f*b*hess
        same(square[0, 0]*T**2, 2*b*b*(ft*ft+f*ftt))
        same(square[0, 1:]*T*R, 4*f*ft*b*db)
        same(square[1:, 1:]*R**2, 2*f*f*(np.outer(db, db)+b*ddb))
        assert 2/(T*R) <= 1/T**2+1/R**2
    # Scalar density k^-3 f(x/k) with integral-one f: not an R1 solution.
    for k in (2, 5, 13):
        peak_factor = Q(1, k**3)
        assert peak_factor < 1 and peak_factor*k**3 == 1


def main():
    high = np.array(boost((Q(9, 10), 0, 0)), object)
    strong = np.diag([Q(1, 16), Q(2), Q(8)])
    gradient = 0*ETA
    gradient[1:, 0] = [Q(-2, 5), Q(1, 7), Q(4, 5)]
    gradient[1:, 1:] = P+dev(strong)
    count = 0
    for m, root, heat, L, ref in product(MASSES, (Q(1, 8), Q(1), Q(2)), (Q(0), Q(11)),
                                         [*BOOSTS, high], (I, GAMMA, strong)):
        psi = spatial(root*P)@ETA@L.T@ETA
        a = State(psi, ref, m, heat, root)
        if ref is I:
            a = State(psi, a.C, m, heat, root)
        rest = transport(a, L, gradient)
        flux(a, L, rest)
        count += 1
    cutoff()
    print(json.dumps(dict(freeze="061a9aa", exact=True, jets=count, cutoff_pairs=6, scaling_examples=3,
                          files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                 for name in (Path(__file__).name, "sc1_relax_check.py",
                                              "sc1_recurrence_check.py", "amt_channels_check.py")})))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
