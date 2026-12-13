"""Exact pointwise controls for COLD-COMBINED.md. No evolution or data files."""

from fractions import Fraction as R


AXES = range(4)
ETA = (-1, 1, 1, 1)
K_VALUES = (R(1, 2), R(1))
BETA = R(1, 1024)
F = R(1, 2**17)
ZERO = (0, 0, 0)


def matrix(entry):
    return tuple(tuple(entry(i, j) for j in AXES) for i in AXES)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def product(x, y):
    columns = tuple(zip(*y))
    return matrix(lambda i, j: dot(x[i], columns[j]))


def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**j * x * determinant([row[:j] + row[j+1:] for row in rows[1:]])
               for j, x in enumerate(rows[0]))


def minors(h):
    return tuple(determinant([row[:n] for row in h[:n]]) for n in range(1, 5))


def sample(d, e, b, direction, r):
    """Manufacture a lower sample by inverse boost, r = exp(rapidity)."""
    q = 1 - d
    x, y, z = e
    a, t, u = b
    h = R(1) / q
    rest = ((-q, x, y, z), (-x, h, u, -t), (-y, -u, h, a), (-z, t, -a, h))
    c, s = (r + R(1, r)) / 2, (r - R(1, r)) / 2
    assert dot(direction, direction) == 1

    def inverse(i, j):
        if i == j == 0:
            return c
        if i == 0 or j == 0:
            return -s * direction[i+j-1]
        return (i == j) + (c - 1) * direction[i-1] * direction[j-1]

    boost = matrix(inverse)
    return product(product(boost, rest), boost)


def fluxes(u, k):
    """Derive P0 and P1 solely from the common-chart sample and trace coefficient."""
    pi = matrix(lambda i, j: ETA[i] * ETA[j] * u[i][j] - (ETA[i] if i == j else 0))
    m = matrix(lambda i, j: (pi[i][j] + pi[j][i]) / 2)
    f = matrix(lambda i, j: pi[i][j] - m[i][j])
    invariant = sum(ETA[i] * ETA[j] * f[i][j]**2 for i in AXES for j in AXES)
    v = matrix(lambda i, j: ETA[i] * f[i][j])
    mv = product(m, v)
    q = matrix(lambda i, j: sum(f[i][l] * ETA[l] * f[j][l] for l in AXES))
    p0 = matrix(lambda i, j: pi[i][j] - k * mv[i][j]
                + (ETA[i] * invariant / 4 if i == j else 0))
    p1 = matrix(lambda i, j: pi[i][j] + q[i][j] - (k + 1) * mv[i][j])
    return p0, p1


def combined(pair, beta, *, wrong_slot=False):
    p0, p1 = pair
    signs = (1, -1, -1, -1)
    p = matrix(lambda i, j: p1[i][j] + beta * (p1[i][j] - p0[i][j])
               * signs[i if wrong_slot else j])
    return matrix(lambda i, j: (p[i][j] + p[j][i]) / 2)


def rest_row(d, e, b, k):
    h = d / (1 - d)
    x, y, z = e
    a, t, u = b
    cross = (y*u - z*t, z*a - x*u, x*t - y*a)
    return tuple(-p + (BETA * (d - h) - (k + 1) * (d + h)) * v / 2
                 for p, v in zip(cross, e))


def bounded():
    rotation = (0, 0, F)
    fixtures = (
        ("rotation", R(0), ZERO, rotation),
        ("tiny", R(1, 2**96), ZERO, rotation),
        ("mixed", R(1, 2**35), (F/3, -F/3, F/6), (F/3, 2*F/3, -2*F/3)),
        ("symmetric", R(1, 2**20), ZERO, ZERO),
    )
    direction = (R(2, 3), R(-1, 3), R(2, 3))
    for name, d, e, b in fixtures:
        assert dot(e, e) <= d / 2
        assert 2 * (dot(e, e) + dot(b, b)) <= R(1, 2**32)
        if name == "mixed":
            assert dot(e, e) == d / 2
        for r in (1, 2):
            u = sample(d, e, b, direction, r)
            if name == "rotation" and r == 2:
                assert any(u[0][i] != u[i][0] for i in range(1, 4))
            for k in K_VALUES:
                case = (name, r, k)
                pair = fluxes(u, k)
                h = combined(pair, BETA)
                ds = minors(h)
                assert min(ds) > 0, (case, ds)
                if r == 1:
                    assert h[0][1:] == rest_row(d, e, b, k), case
                    if name == "mixed":
                        assert combined(pair, BETA, wrong_slot=True) != h, case
                    if name == "rotation":
                        t = BETA / 2
                        diag = (t, 1-t, 1-t, t)
                        assert h == matrix(lambda i, j: F**2 * diag[i] if i == j else 0), case
                if name == "rotation":
                    for beta in (0, -BETA):
                        bad = minors(combined(pair, beta))
                        assert min(bad) <= 0, (case, beta, bad)
                print(f"{name} r={r} k={k}: ++++")


def growing():
    for r in (1, 2, 4, 8, 16, 32, 64, 128):
        g = F / r**2
        u = sample(0, ZERO, (0, 0, g), (1, 0, 0), r)
        a = (r**2 + R(1, r**2)) / 4
        for k in K_VALUES:
            ds = minors(combined(fluxes(u, k), BETA))
            ratio = ds[1] / g**4
            assert ratio == BETA * a * (1 - BETA * a), (r, k, ratio)
            if r <= 32:
                assert min(ds) > 0, (r, k, ds)
            else:
                assert ds[1] < 0, (r, k, ds)
            print(f"transverse r={r} k={k}: minor2/g^4={ratio}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O: assertions are the checks.")
    bounded()
    growing()
