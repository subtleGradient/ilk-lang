"""H1 exact tensor and principal-symbol controls, c = 1."""
from fractions import Fraction as F
from itertools import product


def dot(x, y):
    assert len(x) == len(y)
    return sum(a*b for a, b in zip(x, y))


def tensor(v, B, N):
    """Boost field-aligned temporal and spatial unit vectors (t,phi,r,z)."""
    gamma2 = 1/(1-v*v)
    s2 = N*N/gamma2
    u, h = (1, v, 0, 0), (v, 1, 0, 0)  # unit vectors divided by gamma
    e = (s2+B*B)/2
    T, J = {}, {}
    for i, j in product(range(4), repeat=2):
        T[i,j] = (2*e*gamma2*u[i]*u[j] + e*(i == j)*(-1 if i == 0 else 1)
                  - B*B*gamma2*h[i]*h[j])
        J[i,j] = B*gamma2*(u[i]*h[j]-h[i]*u[j])
    assert J[0,1] == B and J[1,0] == -B
    assert T[0,1] == N*N*v
    assert T[1,1]-T[2,2] == N*N*v*v-B*B
    for sign in (-1, 1):
        rel = T[0,0]-2*N+2
        assert rel-sign*J[0,1]*N*v == ((N-2)**2+(N*v-sign*B)**2)/2
    return T


def symbol(s, B, k):
    W, a = s*s+dot(B, B), dot(B, k)
    # Columns of the linear induction operator.
    L = [[a*(i == j)-B[i]*k[j] for i in range(3)] for j in range(3)]
    for i, j in product(range(3), repeat=2):
        M = W*(i == j)-B[i]*B[j]
        K = s*s*k[i]*k[j]+dot(L[i], L[j])
        assert W*K-a*a*M == (W*k[i]-a*B[i])*(W*k[j]-a*B[j])
    assert a*a < W*dot(k, k)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for speed, sign in product((F(3, 5), F(999999, 1000000)), (-1, 1)):
        v = sign*speed
        for B in (2*v, -2*v, F(0), v, 3*v):
            T = tensor(v, B, F(2))
            assert (T[1,1] == T[2,2] == T[3,3] == 2) == (abs(B) == 2*speed)
            assert tensor(v, B, F(0)) == tensor(-v, B, F(0))
    for B in ((0, 0, 0), (0, 0, 2), (1, -2, 3)):
        for k in ((0, 0, 1), (2, 1, 0), (1, -2, 3)):
            symbol(F(1, 3), B, k)
    print("H1: 20 boost/charge controls and 9 acoustic tensors passed")
