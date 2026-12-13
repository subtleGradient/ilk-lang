"""Exact local controls for LIE-RATE.md. Derivative index first."""

from fractions import Fraction as F
from itertools import permutations
from math import isqrt

I = range(4)
SPACE = range(1, 4)


def matrix(entry):
    return tuple(tuple(entry(i, j) for j in I) for i in I)


ETA = matrix(lambda i, j: (-1 if i == 0 else 1) * (i == j))


def dot(a, b):
    if len(a) != len(b):
        raise ValueError("dimension mismatch")
    return sum(x*y for x, y in zip(a, b))


def det(m):
    total = 0
    for p in permutations(I):
        term = (-1)**sum(p[i] > p[j] for i in I for j in range(i))
        for i in I:
            term *= m[i][p[i]]
        total += term
    return total


def recover(jet):
    s, *ds = [matrix(lambda i, j: (m[i][j]+m[j][i])/2) for m in jet]
    square = -det(s)
    b = F(isqrt(square.numerator), isqrt(square.denominator))
    if b*b != square or b in (0, 1):
        raise ValueError("requires a positive rational reciprocal load distinct from one")
    den = s[0][0]+b
    x = (F(1), *(-s[0][i]/den for i in SPACE))
    slopes = []
    for h in ds:
        # Multilinearity: replace one row at a time.
        db = -sum(det(s[:i]+(h[i],)+s[i+1:]) for i in I)/(2*b)
        dw = tuple(-(h[0][i]+x[i]*(h[0][0]+db))/den for i in SPACE)
        slopes.append((-db/b**2, *dw))
    return 1/b, x, slopes


def ordered_terms(jet, x, slopes):
    u, *du = jet
    dx = [(0, *row[1:]) for row in slopes]
    transport = matrix(lambda i, j: sum(x[k]*du[k][i][j] for k in I))

    def slots(m):
        left = matrix(lambda i, j: sum(m[k][j]*dx[i][k] for k in I))
        right = matrix(lambda i, j: sum(m[i][k]*dx[j][k] for k in I))
        return matrix(lambda i, j: transport[i][j]+left[i][j]+right[i][j])

    return slots(u), transport, slots(matrix(lambda i, j: u[i][j]-ETA[i][j]))


def rate(m, q, e, f):
    def entry(a, d):
        return sum(a[i]*m[i][j]*d[j] for i in SPACE for j in SPACE)

    # Independent (ee, ef) entries of a symmetric traceless 2x2 matrix.
    return q*(entry(e, e)-entry(f, f))/4, q*(entry(e, f)+entry(f, e))/4


def fixture(q, x, slopes, sign):
    """Differentiate the projector explicitly; add six varying skew pairs."""
    lower = (-x[0], *x[1:])
    g2 = 1/(1-dot(x[1:], x[1:]))
    weight = (1/q-q)*g2

    def skew(k, i, j):
        return sign*F((i-j)*(1+(i+j+1)**k), 101)

    u = matrix(lambda i, j: ETA[i][j]/q + weight*lower[i]*lower[j] + skew(0, i, j))
    jet = [u]
    for k, (dq, *dw) in enumerate(slopes, 1):
        dl = (0, *dw)
        db = -dq/q**2
        dh = (db-dq)*g2 + 2*weight*g2*dot(x[1:], dw)
        jet.append(matrix(lambda i, j: (
            db*ETA[i][j] + dh*lower[i]*lower[j]
            + weight*(dl[i]*lower[j]+lower[i]*dl[j]) + skew(k, i, j)
        )))
    return jet


def reference(slopes, e, f):
    def along(a):
        return tuple(sum(a[j]*slopes[j][i] for j in SPACE) for i in I)

    de, df = along(e), along(f)
    return (dot(e, de)-dot(f, df))/2, (dot(f, de)+dot(e, df))/2


def check():
    e = tuple(F(i, 3) for i in (0, 2, 1, -2))
    f = tuple(F(i, 3) for i in (0, -2, 2, -1))
    rotated = tuple(tuple((a*y+b*z)/5 for y, z in zip(e, f))
                    for a, b in ((3, 4), (-4, 3)))
    dense = matrix(lambda i, j: F((-1)**i*(1+4*i+j), 23))
    probes = [dense] + [matrix(lambda i, j: F(i == k and j == l))
                        for k in I for l in I]
    for name, q, speed in (("rest", F(3, 4), 0), ("oblique", F(2, 3), 1)):
        x = (F(1), *(F(speed*i, 7) for i in (1, 2, 2)))
        count = dropped = deviation = 0
        for slopes in probes:
            for sign in (-1, 1):
                jet = fixture(q, x, slopes, sign)
                load, axis, derivatives = recover(jet)
                terms = ordered_terms(jet, axis, derivatives)
                if (load, axis, derivatives) != (q, x, list(slopes)):
                    raise AssertionError((name, sign, slopes, load, axis, derivatives))
                for a, d in ((e, f), rotated):
                    if (dot(a, a), dot(d, d), dot(a, d), dot(a, axis), dot(d, axis)) != (1, 1, 0, 0, 0):
                        raise AssertionError("invalid transverse basis")
                    full, adv, dev = [rate(m, load, a, d) for m in terms]
                    target = reference(slopes, a, d)
                    if full != target or adv != (0, 0) or dev != tuple((1-q)*v for v in target):
                        raise AssertionError((name, sign, slopes, a, d, full, adv, dev, target))
                    count += 1
                    dropped += adv != target
                    deviation += dev != target
        if not dropped or not deviation:
            raise AssertionError("negative control did not discriminate")
        print(f"{name}: {count} exact; misses: transport={dropped}, deviation={deviation}")


if __name__ == "__main__":
    check()
