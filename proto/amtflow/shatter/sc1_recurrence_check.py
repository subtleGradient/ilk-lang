"""Rational local checks for SC1-RECURRENCE. Not a solution generator."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import numpy as np

from amt_channels_check import boost
from sc1_relax_check import ALPHA, ETA, GAMMA, I, MASSES, P, State, dev, inv, spatial


def same(a, b):
    for x in (a, b):
        assert all(isinstance(v, (Q, int)) for v in np.asarray(x, dtype=object).flat)
    assert np.array_equal(a, b), (a, b)


BOOSTS = [np.array(boost(h), dtype=object) for h in
          ((0, 0, 0), (Q(1, 5), 0, 0), (Q(1, 4), -Q(1, 5), Q(1, 7)))]


def budgets():
    count = 0
    for m, heat, root, L in product(MASSES, (Q(0), Q(2, 7)), (Q(1, 2), Q(1), Q(3, 2)), BOOSTS):
        psi = spatial(root*P)
        moved = psi @ ETA @ L.T @ ETA
        g, q = L[0, 0], L[1:, 0]
        s, r = root**3, g-1
        n, delta = s*g-1, s-1
        H, w = s*heat*g, s*(m+heat+s)
        reference = m+Q(1, 2)
        C = State(psi, GAMMA, m, heat, root).C
        for relaxed, gamma in ((False, GAMMA), (True, C)):
            a = State(moved, gamma, m, heat, root)
            phi = (np.trace(a.Y)-3)/2
            energy = a.T[0, 0]-reference
            pressure = np.trace(a.T[1:, 1:])-Q(3, 2)
            relative = energy-(m+1)*n
            same(pressure-energy, delta*(s+1-m)+2*ALPHA*s*s*phi-s*heat)
            B = inv(P) @ inv(gamma) @ inv(P).T
            same(relative, H+n*n/2+s*(m+heat)*g*r+s*s*(q@q)/2
                 +a.mu*(phi+2*phi*(q@q)-q@dev(B)@q))
            assert relative >= H+n*n/2+s*(m+heat)*g*r+s*s*(Q(1, 2)-2*ALPHA)*(q@q)+a.mu*phi
            assert (a.loss == 0) == relaxed
            if relaxed:
                same(pressure, 3*(s*s-1)/2+w*(q@q))
                V = (Q(3, 2)*(delta+Q(2, 3)*s*r)**2+s*(m+heat+s/3)*r*r
                     +s*(2*m-1+2*heat)*r)
                same(pressure-3*n, V)
                assert (V == 0) == (s == 1 and g == 1)
                assert V >= 0
                same(a.T[0, 1:]-(m+1)*s*q-s*heat*q, (w*g-s*(m+1+heat))*q)
                if g == 1 and s < 1:
                    assert pressure < 0 and n < 0 and relative > 0
                if g == 1 and s == 1:
                    same((energy, pressure, relative), (heat, Q(0), heat))
            count += 1
    return count


def cutoff(A, u, expected):
    """Differentiate the improved current explicitly at a jet.

    A[i,j]=partial_j u^i. Second derivatives need only commute for the
    cancellation, so test an arbitrary symmetric Hessian in each component.
    """
    w = u-ETA[:, 0]*(-1)
    theta = np.trace(A)
    v = np.array([Q(1, 3), Q(-2, 7), Q(1, 9)], object)
    # y = x-vt. Both first and second derivatives have temporal terms.
    J = np.column_stack((-v, I))
    phi = Q(3, 5)
    d = J.T @ np.array([Q(2), Q(-1), Q(3)], object)
    dd = J.T @ (P+P.T) @ J
    assert d[0] and dd[0, 0]
    grad = 2*phi*d
    hess = 2*np.outer(d, d)+2*phi*dd
    second = np.array([[(i+1)*(j+1)*(k+1)+Q(i+j+k, 7)
                        for j, k in product(range(4), repeat=2)] for i in range(4)], object).reshape(4, 4, 4)
    F = theta*w-A@w
    divergence = Q(0)
    improved = Q(0)
    for i in range(4):
        dF = A[i, i]*theta+w[i]*np.trace(second[:, :, i])
        dF -= sum(second[i, j, i]*w[j]+A[i, j]*A[j, i] for j in range(4))
        divergence += dF
        improved += grad[i]*F[i]+phi**2*dF
        improved += sum(hess[i, j]*w[i]*w[j]+grad[j]*(A[i, i]*w[j]+w[i]*A[j, i])
                        for j in range(4))
    same(divergence, expected)
    same(improved, phi**2*expected+4*phi*theta*(d@w)+w@hess@w)
    assert abs(4*phi*theta*(d@w)) <= (phi*theta)**2/3+12*(d@w)**2
    return improved


def jets():
    count = 0
    skew = P-P.T
    shear = dev(P+P.T)
    acceleration = np.array([Q(2, 7), Q(-1, 3), Q(1, 2)], object)
    for B, L in product((0*I, I, skew, shear, I+skew, I+skew+shear), BOOSTS):
        A0 = 0*ETA
        A0[1:, 0] = acceleration
        A0[1:, 1:] = B
        pull = ETA@L.T@ETA
        A = L@A0@pull
        u = L[:, 0]
        same(u@ETA@A, 0*u)
        theta = np.trace(B)
        S, W = dev((B+B.T)/2), (B-B.T)/2
        rhs = Q(2, 3)*theta**2+np.sum(W**2)-np.sum(S**2)
        same(np.trace(A)**2-np.trace(A@A), rhs)
        if np.array_equal(B, shear):
            assert rhs < 0
        if np.array_equal(B, skew):
            assert rhs > 0
        if np.array_equal(B, 0*I):
            same(A, -np.outer(A@u, ETA@u))
        improved = cutoff(A, u, rhs)
        if np.array_equal(B, I) and L[0, 0] != 1:
            assert improved != Q(9, 25)*rhs
        # D psi = -psi A by compatibility. Differentiate C at a nonorthogonal P.
        root = Q(3, 2)
        psi = spatial(root*P)@pull
        dpsi = -psi@A
        H = inv(psi@ETA@psi.T)
        dh = dpsi@ETA@psi.T+psi@ETA@dpsi.T
        same(np.trace(H@dh)/2, -theta)
        dC = root**2*(-H@dh@H-Q(2, 3)*theta*H)
        same(dC, 2*inv(P).T@S@inv(P))
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print(json.dumps(dict(freeze="03f14a2", budgets=budgets(), jets=jets(), exact=True,
                          files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                 for name in (Path(__file__).name, "sc1_relax_check.py", "amt_channels_check.py")})))
