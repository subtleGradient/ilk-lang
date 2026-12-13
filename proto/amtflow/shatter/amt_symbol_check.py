"""Exact continuum symbol control. See report/cm-front3/SYMBOL.md for scope."""

from fractions import Fraction as F
from itertools import combinations, permutations


I = range(4)
ETA = (-1, 1, 1, 1)
PAIRS = ((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2))
LOADS = (F(1, 3), F(2, 3), F(99, 100), F(999999, 1000000))
CASES = {
    "zero": (0, 0, 0, 0),
    "static": (0, 1, 0, 0),
    "static-oblique": (0, 2, -3, 1),
    "temporal": (1, 0, 0, 0),
    "null": (1, 1, 0, 0),
    "null-oblique": (-3, 2, -2, 1),
    "timelike": (2, 1, 0, 0),
    "timelike-oblique": (4, 2, -2, 1),
    "spacelike": (1, 2, 0, 0),
    "spacelike-oblique": (2, 2, -2, 1),
}


def units(n):
    return [tuple(int(i == j) for i in range(n)) for j in range(n)]


def symbol(q, k, v):
    """Return D(U), cyclic(A), 4 Inc(U), D_spatial(A), D_time(A)."""
    if not 0 < q < 1:
        raise ValueError("loaded chart only")
    u = [[0] * 4 for _ in I]
    a = [[0] * 4 for _ in I]
    u[0][0] = -v[0]
    for i in range(1, 4):
        u[i][i] = -F(v[0]) / q**2
        u[0][i] = u[i][0] = -v[i]
    for (i, j), x in zip(PAIRS, v[4:]):
        a[i][j], a[j][i] = x, -x
        u[i][j] += x
        u[j][i] -= x
    return operators(k, u, a)


def operators(k, u, a):
    """Act on lower ordered matrices, independently of the tangent chart."""

    def div(m):
        return [sum(k[i] * ETA[i] * ETA[j] * m[i][j] for i in I) for j in I]

    cyclic = [k[i]*a[j][l] + k[j]*a[l][i] + k[l]*a[i][j]
              for i, j, l in combinations(I, 3)]
    # eta is diagonal: pair two epsilon permutations sharing the last index.
    inc = [0] * 16
    for r in I:
        terms = []
        for p in permutations(i for i in I if i != r):
            inversions = sum(x > y for x, y in combinations(p + (r,), 2))
            m, b, g = p
            terms.append((m, g, (-1)**inversions * k[b]))
        for m, g, x in terms:
            for n, d, y in terms:
                inc[4*m+n] += ETA[r] * x * y * u[g][d]
    skew = div(a)
    return div(u) + cyclic + inc + skew[1:] + skew[:1]


def reduce_rows(rows, n):
    """Gauss-Jordan over Q; return rank and right kernel basis."""
    a = [list(map(F, row)) for row in rows]
    pivots = []
    for j in range(n):
        r = len(pivots)
        h = next((i for i in range(r, len(a)) if a[i][j]), None)
        if h is None:
            continue
        a[r], a[h] = a[h], a[r]
        a[r] = [x / a[r][j] for x in a[r]]
        for i, row in enumerate(a):
            if i != r and row[j]:
                a[i] = [x - row[j]*y for x, y in zip(row, a[r])]
        pivots.append(j)
    basis = []
    for j, e in enumerate(units(n)):
        if j not in pivots:
            v = list(e)
            for i, col in enumerate(pivots):
                v[col] = -a[i][j]
            basis.append(v)
    return len(pivots), basis


def prediction(k, outputs):
    t, *s = k
    if not any(k):
        return units(10)
    if not t and outputs != 4:
        return [(0, *s, *(-x for x in s), 0, 0, 0)]
    if not any(s) and not outputs:
        return [(0, *e, *e, 0, 0, 0) for e in units(3)]
    if t*t != sum(x*x for x in s):
        return []
    # Spatial transverse vectors b; A = k wedge (0,b).
    h = next(i for i in range(3) if s[i])
    result = []
    for j in range(3):
        if j != h:
            b = [0] * 4
            b[j+1], b[h+1] = s[h], -s[j]
            result.append((0, 0, 0, 0, *(k[i]*b[l]-k[l]*b[i] for i, l in PAIRS)))
    return result


def flat_symbol(k, v):
    """Fixed ambient, smooth zero-load rest: only six skew columns."""
    a = [[0] * 4 for _ in I]
    for (i, j), x in zip(PAIRS, v):
        a[i][j], a[j][i] = x, -x
    return operators(k, a, a)


def signed_checks():
    """Compare with TENSOR-SYMBOL.md, cdbaba2; use the first 24 rows only."""
    s = (2, 3, 6)
    zero = (0, 0, 0)
    cases = [(7, s, 8, 4), (-7, s, 8, 4), (0, s, 9, 6),
             (5, s, 10, 6), (1, zero, 7, 6), (0, zero, 0, 0)]

    def loaded(k, v):
        return symbol(F(1, 2), k, v)

    for w, space, lr, fr in cases:
        k = (-w, *space)
        for op, n, target in ((loaded, 10, lr), (flat_symbol, 6, fr)):
            rows = list(zip(*(op(k, e)[:24] for e in units(n))))
            rank, basis = reduce_rows(rows, n)
            if (rank != target or len(basis) != n - target
                    or any(any(op(k, v)[:24]) for v in basis)):
                raise ArithmeticError((k, n, rank, basis))
            if abs(w) == 7:
                b = tuple(F(x, w) for x in (-12, -18, 13))
                e = (0,) * (n - 6) + (3, -2, 0)
                if any(op(k, e + b)[:24]) or not any(op(k, e + tuple(-x for x in b))[:8]):
                    raise ArithmeticError(("cone orientation", k, n))
        print("signed", k, "loaded/flat ranks", lr, fr)

    # m=e=s means lower H_0i=2s_i, H_i0=0. Transposition negates e only.
    static = (0, *(-x for x in s))
    k = (0, *s)
    original = loaded(k, static + s + zero)[:24]
    swapped = loaded(k, static + static[1:] + zero)[:24]
    if any(original) or swapped != [-98] + [0] * 23:
        raise ArithmeticError(("mixed order", original, swapped))
    for m in units(3):
        neg = tuple(-x for x in m)
        if any(loaded((-1, *zero), (0, *neg, *neg, *zero))[:24]):
            raise ArithmeticError(("spatial mean", m))

    # A two-node period alternates; centered neighbors coincide even though
    # the continuum covector in this direction is nonzero (scale irrelevant).
    alternating = (1, -1, 1, -1)
    centered = [alternating[(i+1) % 4] - alternating[i-1] for i in range(4)]
    if any(centered) or not any(flat_symbol((0, 1, 0, 0), units(6)[0])[:24]):
        raise ArithmeticError("centered versus continuum zero")
    print("signed cones, swapped D^0=-98, mean, centered zero: pass")


def main():
    print("rank/nullity: total, +spatial skew, +full skew")
    for name, k in CASES.items():
        for q in LOADS:
            rows = list(zip(*(symbol(q, k, e) for e in units(10))))
            results = []
            for extra in (0, 3, 4):
                end = 24 + extra
                rank, basis = reduce_rows(rows[:end], 10)
                expected = prediction(k, extra)
                independent, _ = reduce_rows(expected, 10)
                results.append(f"{rank}/{len(basis)}")
                if (10 - rank != len(basis) or len(basis) != len(expected)
                        or independent != len(expected)
                        or any(any(symbol(q, k, v)[:end]) for v in basis + expected)):
                    raise ArithmeticError((name, q, extra, rank, basis, expected))
            print(name, q, *results)
    signed_checks()


if __name__ == "__main__":
    main()
