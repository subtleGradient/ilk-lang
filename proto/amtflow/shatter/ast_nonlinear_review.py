"""Direct η-coordinate action jets for AST-NONLINEAR-REVIEW, freeze 4e83d49."""
from fractions import Fraction as Q

from law_finite import Jet
from law_nonlinear import cross, det3


def transpose(A):
    return list(zip(*A))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def matmul(A, B):
    return [[dot(row, col) for col in transpose(B)] for row in A]


def inverse(A):
    """Gauss-Jordan inverse and determinant; all pivots nonzero in the chosen frames."""
    n = len(A)
    rows = [list(row)+[Q(i == j) for j in range(n)] for i, row in enumerate(A)]
    det = Q(1)
    for i in range(n):
        pivot = rows[i][i]
        det *= pivot
        inv = pivot.recip() if isinstance(pivot, Jet) else Q(1)/pivot
        rows[i] = [x*inv for x in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [a-rows[j][i]*b for a, b in zip(rows[j], rows[i])]
    return [row[n:] for row in rows], det


def scale(x, v):
    return tuple(x*a for a in v)


I = range(3)
J = range(4)
ETA = (-1, 1, 1, 1)
P = ((1, Q(1, 5), 0), (0, Q(9, 10), Q(-1, 4)), (0, 0, Q(6, 5)))
# Tetrad spatial coframe R: rotation followed by unequal positive scales.
R = (scale(Q(6, 5), (Q(3, 5), Q(-4, 5), 0)),
     scale(Q(7, 6), (Q(4, 5), Q(3, 5), 0)), (0, 0, Q(8, 7)))
N = scale(Q(1, 3), (2, -2, 1))
Y = scale(Q(1, 3), (2, 1, -2))
Z = cross(N, Y)
VOLUME = det3(R)


def geometry(frozen):
    """Return tetrad wave amplitudes, η-coordinate metric, and strain increment."""
    z = [Jet(6, 0, [Q(i == j) for j in range(6)]) for i in range(6)]
    k = [-1]+[dot(col, N) for col in transpose(R)]
    psi = [[x+z[i]*k[j] for j, x in enumerate((0, *P[i]))] for i in I]
    dh = [[sum(psi[i][l]*psi[j][l]*ETA[l] for l in J)-dot(P[i], P[j]) for j in I] for i in I]
    M = matmul(transpose(R), R)
    pinv, _ = inverse(P)
    C = matmul(matmul(transpose(pinv), [[M[i][j]-int(i == j) for j in I] for i in I]), pinv)
    if not frozen:
        square = matmul(dh, dh)
        C = [[C[i][j]+dh[i][j]+square[i][j] for j in I] for i in I]
    pull = matmul(matmul(transpose(psi), C), psi)
    m = [[pull[i][j]+int(i == j)*ETA[i] for j in J] for i in J]
    return z, m, dh


def action(E, B, frozen=False):
    """ζ₁,ζ₂,ζ₃, a_Y,a_Z,a₀; coframe fixed while varying the action."""
    z, m, dh = geometry(frozen)
    gi, det = inverse(m)
    assert -det.c == VOLUME**2
    V = (-det/VOLUME**2).pow1(Q(1, 2))*VOLUME
    a = [z[3]*Y[i]+z[4]*Z[i] for i in I]
    e = [E[i]-a[i]-N[i]*z[5] for i in I]
    b = [x+y for x, y in zip(B, cross(N, a))]
    form = [[0]*4 for _ in J]
    for (i, j), x in zip(((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)), e+b):
        form[i][j], form[j][i] = x, -x
    frame = [[1, 0, 0, 0]]+[[0, *row] for row in R]
    form = matmul(matmul(transpose(frame), form), frame)
    raised = matmul(matmul(gi, form), gi)
    F = sum(form[i][j]*raised[i][j] for i in J for j in J)/4
    G = (form[0][1]*form[2][3]+form[0][2]*form[3][1]+form[0][3]*form[1][2])/V
    u = dh[0][0]+dh[1][2]
    w = dh[2][2]+dh[0][1]
    axion = V*w*G
    L = (-(1+u)*F + (2+w)*G + (1+w)*F*F/2 + (3+u)*F*G
         + (2-u)*G*G/2 + F*F*F + G*G*G)
    return V*L, V, F, G, dh, axion


def reduced(H):
    if H[5][5] <= 0:
        raise ValueError("nonpositive Gauss pivot")
    return [[H[i][j]-H[i][5]*H[5][j]/H[5][5] for j in range(5)] for i in range(5)]


def remainder(label):
    """Spatial m-tetrad remainder for the nonconstant C, without either outer-label term."""
    U = matmul(P, inverse(R)[0])
    p = [dot(row, N) for row in matmul(P, transpose(R))]
    dh = [[int(i == label)*p[j]+int(j == label)*p[i] for j in I] for i in I]
    return matmul(matmul(transpose(U), dh), U)
