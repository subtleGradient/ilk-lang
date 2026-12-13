"""Exact first-jet control for report/cm-front3/RATE-JET.md (Python 3)."""
from fractions import Fraction as F
from itertools import product


D = range(4)
ETA = (-1, 1, 1, 1)
ZERO = (F(0),) * 4


def matrix(entry):
    return tuple(tuple(entry(i, j) for j in D) for i in D)


def inverse(m):
    a = [list(row) + [F(i == j) for j in D] for i, row in enumerate(m)]
    for j in D:
        pivot = next(i for i in range(j, 4) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        a[j] = [x / a[j][j] for x in a[j]]
        for i in D:
            if i != j:
                a[i] = [x - a[i][j]*y for x, y in zip(a[i], a[j])]
    assert all(a[i][j] == (i == j) for i, j in product(D, repeat=2))
    return tuple(tuple(row[4:]) for row in a)


def fixture(g, p):
    """Lower tensor and lower x derivative. Other spatial derivatives vanish."""
    r = 1 / (1 - g*g)
    b = r*r - 1
    s = ((b-r, 0, 0, -b*g), (0, r, 0, 0), (0, 0, r, 0), (-b*g, 0, 0, r+b*g*g))
    dx = ((0, -b*p, 0, 0), (-b*p, 0, 0, b*g*p), ZERO, (0, b*g*p, 0, 0))
    return matrix(lambda i, j: F(s[i][j])), dx


def rows(s, dx, Q, Z, lc):
    """Divergence of T/Pc; Q and Z are independent trial rates."""
    q = 1 / s[2][2]
    b = 1 / (q*q) - 1
    g = -s[0][3] / b if b else F(0)  # rest representative, not frame recovery
    eta = matrix(lambda i, j: ETA[i] if i == j else 0)
    n = (-1, 0, 0, g)
    # S = eta/q + B n n, B=(1/q-q)/(1-z²). Differentiate BEFORE tying q to z.
    assert b == (1/q-q) / (1-g*g)
    assert s == matrix(lambda i, j: eta[i][j]/q + b*n[i]*n[j])
    db = (-(1 + 1/(q*q))*Q + 2*b*g*Z) / (1-g*g)
    dt = matrix(lambda i, j: -eta[i][j]*Q/(q*q) + db*n[i]*n[j]
                + b*Z*((i == 3)*n[j] + n[i]*(j == 3)))
    ds = (dt, dx, (ZERO,)*4, (ZERO,)*4)
    partial = tuple(sum(ETA[m]*ETA[v]*ds[m][m][v] for m in D) for v in D)
    if not lc:
        return partial

    inv = inverse(s)
    gamma = {}
    for a, i, j in product(D, repeat=3):
        gamma[a, i, j] = sum(inv[a][k] * (ds[i][j][k] + ds[j][i][k] - ds[k][i][j])
                             for k in D) / 2
    for i, j, k in product(D, repeat=3):
        assert ds[i][j][k] == sum(gamma[a, i, j]*s[a][k] + gamma[a, i, k]*s[j][a]
                                  for a in D)
    h = matrix(lambda i, j: ETA[i]*ETA[j]*(s[i][j] - eta[i][j]))
    return tuple(partial[v] + sum(gamma[m, m, a]*h[a][v] + gamma[v, m, a]*h[m][a]
                                  for m, a in product(D, repeat=2)) for v in D)


def solve(g, p, lc):
    s, dx = fixture(g, p)

    def evaluate(Q, Z):
        result = rows(s, dx, F(Q), F(Z), lc)
        assert result[1:3] == (0, 0)
        return result

    base = evaluate(0, 0)
    col_q, col_z = evaluate(1, 0), evaluate(0, 1)
    a, b, f = col_q[0]-base[0], col_z[0]-base[0], -base[0]
    c, d, h = col_q[3]-base[3], col_z[3]-base[3], -base[3]
    det = a*d-b*c
    if not det:
        assert not g and a == -1 and b == c == d == f == h == 0
        assert evaluate(0, -1) == ZERO
        return det, F(0), None, None

    Q, Z = (f*d-b*h)/det, (a*h-c*f)/det
    assert evaluate(Q, Z) == ZERO
    if not p:
        assert Q == Z == 0
    # Comparison only: solve each row on the tangent Q=-2g Z.
    tied = (f/(a-b/(2*g)), h/(c-d/(2*g)))
    for i, rate in zip((0, 3), tied):
        assert evaluate(rate, -rate/(2*g))[i] == 0
    return det, Q, Z, tied


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("operator g p rank determinant Q Z tangent_error envelope_error tied_Q0 tied_Qz")
    for lc, p in product((False, True), (F(-1, 16), F(0))):
        for size in (F(1, 8), F(1, 32), F(0)):
            for g in ((size, -size) if size else (size,)):
                det, Q, Z, tied = solve(g, p, lc)
                label = "LC" if lc else "partial"
                if not det:
                    print(label, g, p, 1, det, Q, "free", Q, Q, "n/a", "n/a")
                    continue
                if g > 0:
                    positive = (det, Q, Z, tied)
                else:
                    assert (det, Q, -Z, tied) == positive
                print(label, g, p, 2, det, Q, Z, Q+2*g*Z, Q-g*g*p, *tied)


if __name__ == "__main__":
    main()
