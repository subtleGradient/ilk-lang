"""Exact algebraic controls for AST-TRACE, freeze 98d46f2."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import prod


def det(u):
    def term(p):
        inversions = sum(i > j for k, i in enumerate(p) for j in p[k + 1:])
        return (-1)**inversions * prod(u[i][j] for i, j in enumerate(p))
    return sum(term(p) for p in permutations(range(4)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def evaluate(q, e, b):
    x, y, z = e
    i, j, k = b
    u = ((-q, x, y, z), (-x, 1/q, k, -j),
         (-y, -k, 1/q, i), (-z, j, -i, 1/q))
    sign = (-1, 1, 1, 1)
    norm = sum(sign[r]*sign[s]*u[r][s]**2 for r, s in product(range(4), repeat=2))
    volume = -det(u)
    assert sum(u[r][r] for r in range(4)) == -q + 3/q
    assert sum(u[r][r]*sign[r] for r in range(4)) == q + 3/q
    assert norm == q*q + 3/q**2 + 2*(dot(b, b) - dot(e, e))
    assert volume == (1-dot(e, e))/q**2 + dot(b, b) - dot(e, b)**2
    return norm, volume


def check():
    alpha = Q(1, 137)
    zero = (0, 0, 0)
    unit = (0, 0, 1)
    assert evaluate(Q(1), zero, unit) == (6, 2)
    # Lean 59 with independent slots; equal orthogonal strengths.
    assert evaluate(Q(1), (Q(1, 3), 0, 0), (0, Q(1, 3), 0)) == (4, 1)
    # Same strengths, parallel: contraction unchanged but determinant differs.
    assert evaluate(Q(1), unit, unit) == (4, 0)
    count = 0
    for q, direction, sign in product(
            (Q(9999, 10000), Q(16, 25), Q(1, 4), Q(1, 100)),
            ((1, 0, 0), unit, (Q(2, 3), Q(-2, 3), Q(1, 3))), (-1, 1)):
        d = 1-q
        # Allocate a positive part of the budget to slip. Other loads
        # need only fit the remainder; no evolution or global lift assumed.
        e = tuple(d*alpha**2*x for x in direction)
        assert dot(e, e) <= alpha**3*d
        for b in (zero, (0, 0, sign), (sign, 2, -3)):
            norm, volume = evaluate(q, e, b)
            assert norm >= 4 + (4-2*alpha**3)*d + 2*dot(b, b)
            assert volume >= (1-alpha**3*d)*(1/q**2+dot(b, b)) > 1
            if not dot(e, b):
                assert volume == 1/q**2 + dot(b, b) - dot(e, e)/q**2
            count += 1
    # Pure longitudinal load, beta=3/5, proposed gain Gamma=5/4.
    for sign in (-1, 1):
        norm, volume = evaluate(Q(16, 25), zero, (0, 0, sign*Q(5, 4)))
        assert norm > 6 and volume > 2
    print(f"PASS: {count} loaded rows; pure wedge, orthogonal, parallel and signed gain controls")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("checks require assertions")
    check()
