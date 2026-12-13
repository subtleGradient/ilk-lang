"""Exact finite-slab algebra on local R1 jets, not a trajectory or a lifetime fit."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import numpy as np

from sc1_recurrence_check import BOOSTS, same
from sc1_relax_check import ETA, GAMMA, I, MASSES, P, TAU, State, dev, inv, spatial


def dot(x, y):
    return np.sum(x*y)


def norm2(x):
    return dot(x, x)


def local(m, root, heat, L, gradient, relaxed):
    psi = spatial(root*P)
    a = State(psi, GAMMA, m, heat, root)
    if relaxed:
        a = State(psi, a.C, m, heat, root)
    B = inv(P)@a.g@inv(P).T
    d = dev(B)
    c = np.trace(B)/3-1
    theta = np.trace(gradient)
    spin = (gradient-gradient.T)/2
    S = dev((gradient+gradient.T)/2)
    # A prescribed first derivative of S in a nonrotating instantaneous rest triad.
    Sdot = dev(P.T@P+P@P.T)
    corot = Sdot-spin@S+S@spin
    G = dot(d, S)
    A0 = 0*ETA
    A0[1:, 0] = [Q(-1, 4), Q(3, 7), Q(4, 3)]
    A0[1:, 1:] = gradient
    # Recover Dd from the full stress jet instead of the rearranged B equation.
    # At instantaneous rest the derivative of the spatial boost block vanishes.
    dt, _, ds, _ = a.jet(-psi@A0, a.rate, a.loss/a.s)
    same(ds, -theta*a.s)
    Dd = -dev(dt[1:, 1:])/a.mu+2*theta*d
    DG = dot(Dd, S)+dot(d, Sdot)
    W = dev(-corot-theta*S-2*S@S+(B@S+S@B)/(2*TAU))
    A = L@A0@ETA@L.T@ETA
    u = L[:, 0]
    z = u+ETA[:, 0]
    F = theta*z-A@z
    J = F+G*u
    same(J[0], z[0]*np.trace(A[1:, 1:])-A[0, 1:]@u[1:]+u[0]*G)
    div_F = np.trace(A)**2-np.trace(A@A)
    div_J = div_F+theta*G+DG
    k = Q(2, 3)*theta**2+norm2(spin)+norm2(S)
    same(k+2*c*norm2(S), div_J+dot(d, W))
    assert k >= norm2(gradient) and c >= 0
    assert dot(d, W)**2 <= a.loss*(2*TAU/a.mu)*norm2(W)
    if not relaxed and (spin@S-S@spin).any():
        assert dot(d, spin@S-S@spin) != 0
    if np.array_equal(gradient, P-P.T):
        same(div_F, k)
        assert k > 0

    # Multiply by phi^2; differentiate the improved current pointwise.
    phi = Q(3, 5)
    p = np.array([Q(-1, 3), Q(1, 7), Q(2, 5), Q(-3, 4)], object)
    H = 2*np.outer(p, p)+phi*(L+L.T)
    dw = 2*phi*p
    extra = z@H@z+dw@(A@z+theta*z)
    div_new = phi**2*div_J+dw@J+extra
    test = phi*W-2*(p@u)*S
    same(phi**2*(k+2*c*norm2(S)), div_new+phi*dot(d, test)-4*phi*theta*(p@z)-z@H@z)
    assert abs(4*phi*theta*(p@z)) <= (phi*theta)**2/3+12*(p@z)**2
    assert (phi*dot(d, test))**2 <= a.loss*(2*TAU/a.mu)*phi**2*norm2(test)

    # Lab velocity-gradient and weak pressure-probe decompositions.
    q = u[1:]
    C = I+np.outer(q, q)/(u[0]+1)
    same(A[1:, 1:]+np.outer((A@u)[1:], q), C@gradient@C)
    T = L@a.T@L.T
    enthalpy = a.mass+2*a.b
    same(T[1:, 0], enthalpy*u[0]*q-a.mu*C@d@q)
    same(T[1:, 1:], a.b*I+enthalpy*np.outer(q, q)-a.mu*C@d@C)
    assert (a.b-a.s*a.s/2)**2 <= Q(9, 4)*a.mu**2*norm2(d)
    return k, div_J, a.loss, 2*TAU/a.mu*norm2(W)


def frequency():
    # Linear rest response Dd+d/tau=2S; harmonics are pairs of exact coefficients.
    for omega in (Q(1, 1000), Q(1), Q(1000)):
        S = np.array([Q(1), Q(0)], object)
        rot = np.array([[0, omega], [-omega, 0]], object)
        d = 2*TAU*(S-TAU*rot@S)/(1+(omega*TAU)**2)
        same(rot@d+d/TAU, 2*S)
        same(norm2(d)*(omega**2+1/TAU**2), 4*norm2(S))
        same(dot(d, S/TAU-rot@S), 2*norm2(S))
    # Exact slow roots with c_T*tau*k=h/(1+h²), tau*lambda=-h²/(1+h²).
    for h in (Q(1, 2), Q(1, 10), Q(1, 1000)):
        x, y = h/(1+h*h), -h*h/(1+h*h)
        same(y*y+y+x*x, Q(0))
        assert x*x <= -y <= 2*x*x
        same((h**3)**2/h**6, Q(1))  # amplitude h³, linear size h^-2: L² unchanged


def main():
    spin = P-P.T
    shear = dev(P+P.T)
    totals = [Q(0)]*4
    count = 0
    for args in product(MASSES, (Q(1, 2), Q(1)), (Q(0), Q(2, 7)), BOOSTS,
                        (0*I, I, spin, shear, I+spin+shear), (True, False)):
        row = local(*args)
        totals = [a+b for a, b in zip(totals, row)]
        count += 1
    k, divergence, loss, work = totals
    if k > divergence:
        assert (k-divergence)**2 <= loss*work
    frequency()
    print(json.dumps(dict(freeze="7d399c0", exact=True, jets=count, harmonics=3, slow_modes=3,
                          files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                 for name in (Path(__file__).name, "sc1_relax_check.py",
                                              "sc1_recurrence_check.py", "amt_channels_check.py")})))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
