"""Exact unloaded-rest control for report/cm-front3/COLD-JET.md."""
from fractions import Fraction as F
from itertools import combinations, product


D = range(4)
SPACE = range(1, 4)
ETA = (-1, 1, 1, 1)


def matrix(entry):
    return tuple(tuple(entry(i, j) for j in D) for i in D)


def mul(p, q):
    """Ordinary Taylor coefficients through degree three."""
    return tuple(sum(p[k] * q[n-k] for k in range(n+1)) for n in D)


def ray(slope):
    """Synthetic lower S on one ray. Build the projector before subtracting."""
    q = (1, 0, -sum(w*w for w in slope), 0)
    inv = [F(1)]
    for n in SPACE:
        inv.append(-sum(q[k] * inv[n-k] for k in range(1, n+1)))
    assert mul(q, inv) == (1, 0, 0, 0)
    # u_lower = gamma * (-1, W); gamma² = 1/q.
    n = [(-1, 0, 0, 0)] + [(0, w, 0, 0) for w in slope]
    s = {}
    for i, j in product(D, repeat=2):
        uu = mul(inv, mul(n[i], n[j]))
        h = (uu[0] + ETA[i]*(i == j), *uu[1:])
        for k, (space, time) in enumerate(zip(mul(inv, h), mul(q, uu))):
            s[k, i, j] = space - time
    return s


def fixture(columns):
    axes = tuple(ray(c) for c in columns)
    sums = {(a, b): ray(tuple(x+y for x, y in zip(columns[a], columns[b])))
            for a, b in combinations(D, 2)}
    return axes, sums


def recover(q2, mixed3):
    """Read one signed column from ordinary directional coefficients."""
    if q2 == 0:
        if any(mixed3):
            raise ValueError("mixed cubic without quadratic load")
        return (F(0),)*3
    column = tuple(x / (-2*q2) for x in mixed3)
    if sum(w*w for w in column) != -q2:
        raise ValueError("inconsistent quadratic and mixed cubic")
    return column


def directional(s):
    # At tied rest q and -S_00 agree through degree two only as needed here.
    return -s[2, 0, 0], tuple(-s[3, 0, i] for i in SPACE)


def gradients(axes, sums):
    """Differentiate both divergences from lower samples, in units of Pc."""
    eta = matrix(lambda i, j: ETA[i]*(i == j))
    assert all(s[0, i, j] == eta[i][j] and s[1, i, j] == 0
               for s in (*axes, *sums.values()) for i, j in product(D, repeat=2))
    ds = {(a, i, j): axes[a][1, i, j] for a, i, j in product(D, repeat=3)}
    dd = {}
    for a, b, i, j in product(D, repeat=4):
        if a == b:
            dd[a, b, i, j] = 2*axes[a][2, i, j]
        else:
            pair = sums[min(a, b), max(a, b)]
            dd[a, b, i, j] = pair[2, i, j] - axes[a][2, i, j] - axes[b][2, i, j]

    t = matrix(lambda i, j: ETA[i]*ETA[j]*(axes[0][0, i, j] - eta[i][j]))
    dt = {(a, i, j): ETA[i]*ETA[j]*ds[a, i, j] for a, i, j in product(D, repeat=3)}
    partial = matrix(lambda a, v: sum(ETA[m]*ETA[v]*dd[a, m, m, v] for m in D))

    # At this point S^{-1}=eta and dS^{-1}=0 since dS=0.
    g, dg = {}, {}
    for r, i, j in product(D, repeat=3):
        lift = F(ETA[r], 2)
        g[r, i, j] = lift*(ds[i, j, r] + ds[j, i, r] - ds[r, i, j])
        for a in D:
            dg[a, r, i, j] = lift*(dd[a, i, j, r] + dd[a, j, i, r] - dd[a, r, i, j])
    for v in D:
        flat = sum(dt[m, m, v] for m in D)
        cov = flat + sum(g[m, m, r]*t[r][v] + g[v, m, r]*t[m][r]
                         for m, r in product(D, repeat=2))
        assert flat == cov == 0

    def lc(a, v):
        return partial[a][v] + sum(
            dg[a, m, m, r]*t[r][v] + g[m, m, r]*dt[a, r, v]
            + dg[a, v, m, r]*t[m][r] + g[v, m, r]*dt[a, m, r]
            for m, r in product(D, repeat=2))

    return partial, matrix(lc), matrix(lambda a, r: dg[a, r, 0, 0])


def check(columns):
    axes, sums = fixture(columns)
    partial, lc, connection = gradients(axes, sums)
    data = tuple(map(directional, axes))
    recovered = tuple(recover(*d) for d in data)
    # Comparison only.
    gram = matrix(lambda a, b: sum(x*y for x, y in zip(columns[a], columns[b])))
    assert partial == lc == matrix(lambda a, b: 2*gram[a][b]), columns
    assert connection == matrix(lambda a, b: -gram[a][b]), columns
    assert recovered == columns, columns
    return partial, data


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cases = zeros = 0
    for size in (0, 1, 2):
        for support in combinations(list(product(D, SPACE)), size):
            columns = tuple(tuple(F((a, i) in support) for i in SPACE) for a in D)
            _, data = check(columns)
            zeros += sum(q2 == 0 for q2, _ in data)
            cases += 1

    rows = ((1, -2, 3, 1), (-2, 1, 1, 3), (3, 1, -2, 1))
    expected = ((14, -1, -5, -2), (-1, 6, -7, 2), (-5, -7, 14, 4), (-2, 2, 4, 11))
    for sign in (1, -1):
        columns = tuple(tuple(F(sign*x, 6) for x in col) for col in zip(*rows))
        partial, data = check(columns)
        assert matrix(lambda a, b: 18*partial[a][b]) == expected
        if sign == 1:
            positive = data
        else:
            assert data == tuple((q, tuple(-x for x in m)) for q, m in positive)
        cases += 1
    try:
        recover(F(0), (F(1), F(0), F(0)))
    except ValueError:
        print("inconsistent zero-column input rejected")
    else:
        raise AssertionError("accepted cubic without quadratic load")
    print(f"{cases} jets passed: partial, LC, dGamma_00; {4*cases} columns ({zeros} zero)")
    print("both oblique signs: 18 * gradient =", expected)


if __name__ == "__main__":
    main()
