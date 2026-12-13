"""Polynomial identity and signed balance controls; no field evolution."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from law_nonlinear import ALPHA, Jet


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))


def bateman(x, y, z, t):
    # Gaussian integers. All intermediate components < 2**53 on this grid.
    r2 = x*x+y*y+z*z
    N = r2-t*t+1+2j*t
    a, b = r2-t*t-1+2j*z, 2*(x-1j*y)
    da, db, dn = (2*x, 2*y, 2*z+2j, -2*t), (2, -2j, 0, 0), (2*x, 2*y, 2*z, -2*t+2j)
    P = [(a*v-b*u)*0.5 for u, v in zip(da, db)]

    def wedge(i, j):
        return N*(da[i]*db[j]-da[j]*db[i])-2*(dn[i]*P[j]-dn[j]*P[i])

    Z = [wedge((i+1)%3, (i+2)%3) for i in range(3)]
    assert all(wedge(3, i) == -1j*Z[i] for i in range(3))
    assert any(wedge(3, i) != 1j*Z[i] for i in range(3))
    assert dot(Z, Z) == 0
    S = 1+x*x+y*y+(t-z)**2
    assert dot(Z, [v.conjugate() for v in Z]) == 32*S*S
    if t == 0:
        for part in (lambda v: v.real, lambda v: v.imag):
            assert dot(list(map(part, P)), list(map(part, Z))) == 4*(1+r2)**2


def balance(sign):
    # Arbitrary spatial jets (columns are coordinate derivatives).
    A, V, grad = (1, 2, 3), (4, -1, 2), (3, 1, -2)
    dA, dV = ((2, 1, 3), (0, 4, -1), (2, 1, 0)), ((1, 0, 2), (3, 1, 1), (1, 2, 4))

    def curl(d):
        return tuple(d[i-2][i-1]-d[i-1][i-2] for i in range(3))

    B = curl(dA)
    dt = sign*(dot(V, B)+dot(A, curl(dV)))+dot(grad, B)
    div = sign*sum(cross(dA[i], V)[i]+cross(A, dV[i])[i] for i in range(3))-dot(grad, B)
    assert dt+div == 2*sign*dot(V, B) != dt-div
    assert dot(B, grad) != 0


def constitutive():
    # Signed parallel components along a compact azimuthal bump.
    E, B = Q(1, 20), Q(1, 10)
    e, b = Jet.var(0)+E, Jet.var(1)+B
    f, g = (b*b-e*e)*Q(1, 2), e*b
    a = ALPHA
    s = 1+a/10
    for r in (0, Q(1, 2), 1):
        eps, nu = a/2+(s-1)**2/a, a/2+r*(s-1)**2/a
        L = (eps*e*e-nu*b*b)*Q(1, 2)
        D, H = L.g[0], -L.g[1]
        assert (D, H) == (eps*E, nu*B)
        assert D*H > (a/2)**2*E*B
    for m in (Q(1, 2), Q(1)):
        need = 4*a*a/(m-4*a/3)
        for p, q in ((0, 0), (need, 0), (2*need, need)):
            for density in (1, s):
                K = a*density**2
                L = -K*f+(p*f*f+q*g*g)*Q(1, 2)
                D, H = L.g[0], -L.g[1]
                h, j = K-p*f.c, q*g.c
                assert (D, H) == (h*E+j*B, h*B-j*E)
                assert D*H == (h*h-j*j)*g.c+2*h*j*f.c
                if density != 1:
                    assert D*H > a*a*g.c
                elif p:
                    assert D*H < a*a*g.c
                else:
                    assert D*H == a*a*g.c


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for args in product(range(-4, 5), repeat=4):
        bateman(*args)
    for sign in (-1, 1):
        balance(sign)
    constitutive()
    print(json.dumps(dict(freeze="9184982", polynomial_grid=9**4, flux_signs=2, constitutive=15,
                          files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                 for name in (Path(__file__).name, "law_nonlinear.py")})))
