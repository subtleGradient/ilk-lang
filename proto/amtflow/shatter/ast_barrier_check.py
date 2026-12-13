"""Exact differential and scaling controls for AST-BARRIER; no time evolution."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from law_nonlinear import Jet


def trace(x):
    q = 1-x
    return (q*q+3*(q*q).recip()-4)*Q(1, 4)


def logjet(x):
    # Only derivatives enter; the value at the expansion point is subtracted.
    assert x.c > 0
    return x.apply(Q(0), 1/x.c, -1/x.c**2)


def load(v):
    # Pc=c=1, rho=2. Variables: speed, independent transverse speed, gradient.
    t, y, b = Jet.var(0)+v, Jet.var(1), Jet.var(2)+Q(2, 3)
    x = t*t+y*y
    D, q = x.c, 1-x.c
    stress = x/(1-x)
    inertia = 2+stress
    impulse = t+(logjet(1+t)-logjet(1-t))*Q(1, 2)
    work = (x-logjet(1-x))*Q(1, 2)
    assert impulse.g[0] == inertia.c
    assert work.g[0] == v*inertia.c
    assert work.g[0]-x.g[0] == v*stress.c
    assert (-logjet(1-x)-x).g[0] == stress.c*x.g[0]
    assert stress.g[0] == x.g[0]/q**2
    if v:
        assert stress.g[0] > x.g[0] and inertia.g[0] != 0
    L = trace(x)-b*b
    f1 = (3/q**3-q)/2
    f2 = (9/q**4+1)/2
    assert L.g[:3] == [2*v*f1, 0, -2*b.c]
    assert L.H[0][0] == 2*f1+4*D*f2 >= L.H[1][1] == 2*f1 >= -L.H[2][2] == 2
    H = v*L.g[0]-L.c
    assert H >= D+b.c**2 >= abs(v*L.g[2])
    assert H-b.c**2 >= D*f1 >= D/q**3
    assert L.H[0][2] == L.H[2][0] == 0
    # Treat the same positive load as spatial, repair the rest slope only.
    mixed = trace(t*t+y*y)-2*y*y
    assert mixed.H[1][1] == 2*f1-4
    if v == Q(1, 2):
        assert mixed.H[1][1] > 0
    if v == 0:
        assert mixed.H[1][1] == -2


def invariant(v, b):
    t, z = Jet.var(0)+v, Jet.var(1)+b
    X = t*t-z*z
    x = X.c
    q = 1-x
    if q <= 0:
        raise ValueError("outside scalar domain")
    L = (X+(((1-X)*(1-X)).recip()-1)*Q(1, 2))*Q(1, 2)
    p, pp = (1+1/q**3)/2, Q(3, 2)/q**4
    assert L.g[:2] == [2*p*v, -2*p*b]
    A, B, C = L.H[0][0], L.H[0][1], L.H[1][1]
    assert A > 0 and B == L.H[1][0] == -4*pp*v*b
    assert B*B-A*C == 4*p*(p+2*x*pp) > 0
    for sign in (-1, 1):
        assert A+2*sign*B+C == 4*pp*(v-sign*b)**2
    H = v*L.g[0]-L.c
    assert H >= p*(v*v+b*b) >= abs(v*L.g[1])
    assert x*p-L.c == (q-1)**2*(q+2)/(4*q**3)


def scaling():
    for k, p in product((1, 2), (1, Q(3, 2), 2, 3)):
        # Spatial shell volume ~ R^3, pole ~ R^(-kp).
        assert (3-k*p <= 0) == (p >= Q(3, k))
    for n in (2, 5, 11):
        delta = Q(1, n)
        width = delta**2
        assert width**3/delta**3 == delta**3
        assert 1/width > n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for speed in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(99, 100), Q(9999, 10000)):
        load(speed)
    pairs = [(Q(0), Q(3)), (Q(1), Q(2)), (Q(0), Q(0)), (Q(2), Q(2)),
             (Q(3, 4), Q(1, 3)), (Q(999, 1000), Q(0)), (Q(5, 4), Q(4, 5))]
    for pair in pairs:
        invariant(*pair)
    scaling()
    print(json.dumps(dict(freeze="edd89a7", exact=True, load=6, scalar=len(pairs), shells=8, shrinking=3,
                          files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                 for name in (Path(__file__).name, "law_nonlinear.py")})))
