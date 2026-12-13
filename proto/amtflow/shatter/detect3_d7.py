"""Continuous signs for a moving segment pair; exact rationals in a coordinate tube."""
from fractions import Fraction as Q

from detect3_d4 import coefficients


def minus(x, y):
    return tuple(a-b for a, b in zip(x, y))


def volume(points):
    a, b, c, d = points
    return minus(b, a), minus(c, a), minus(d, a)


def area(x, y, axis):
    i, j = (axis+1) % 3, (axis+2) % 3
    return x[i]*y[j]-x[j]*y[i]


def signs(start, end, axis):
    """Bernstein controls: scalar triple product or four projected turns."""
    if axis is None:
        return (tuple(Q(v, 3) for v in coefficients(volume(start), volume(end))),)
    out = []
    for i, j, k in ((0, 1, 2), (0, 1, 3), (2, 3, 0), (2, 3, 1)):
        a, b = minus(start[j], start[i]), minus(start[k], start[i])
        c, d = minus(end[j], end[i]), minus(end[k], end[i])
        out.append((area(a, b, axis), Q(area(a, d, axis)+area(c, b, axis), 2),
                    area(c, d, axis)))
    return tuple(out)


def halve(row):
    """de Casteljau, preserving exact zeros."""
    left, right = [], []
    while row:
        left.append(row[0])
        right.append(row[-1])
        row = tuple(Q(a+b, 2) for a, b in zip(row, row[1:]))
    return tuple(left), tuple(reversed(right))


def classify(s):
    if len(s) == 1:
        return {1: "+", -1: "-", 0: "?"}[s[0]]
    ab, cd = s[0]*s[1], s[2]*s[3]
    if ab == 1 or cd == 1:
        return "outside"
    if ab == cd == -1:
        return "cross"
    return "?"


def predicate(start, end, axis, radius, open_left=False, depth=10):
    """Yield (l,r,verdict) for all normalized time, including uncertain leaves.

    Radius zero means exact discrete chords. None means no path information.
    A nonzero radius bounds every coordinate at *all* times.
    """
    if radius is None:
        yield Q(0), Q(1), "?"
        return
    if (type(radius) not in (int, Q) or radius < 0 or axis not in (None, 0, 1, 2)
            or any(type(v) not in (int, Q) or not 0 <= v <= 1
                   for p in (*start, *end) for v in p)):
        raise ValueError("need exact unit-cube coordinates and nonnegative tube")
    n = 3 if axis is None else 2
    error = (6 if n == 3 else 2)*((1+2*radius)**n-1)

    def strict(row, left):
        for sign in (1, -1):
            # A nonzero end control suffices for strict interior sign.
            if (sign*row[-1] > error and (left or sign*row[0] > error)
                    and all(sign*x >= error for x in row)):
                return sign
        return 0

    def visit(rows, l, r, remaining):
        result = classify([strict(row, open_left and l == 0) for row in rows])
        # Constant or wholly uncertainty-dominated rows cannot improve by splitting.
        if (result != "?" or not remaining or
                all(min(row) == max(row) or max(map(abs, row)) <= error for row in rows)):
            yield l, r, result
            return
        a, b = zip(*(halve(row) for row in rows))
        mid = (l+r)/2
        yield from visit(a, l, mid, remaining-1)
        yield from visit(b, mid, r, remaining-1)
    yield from visit(signs(start, end, axis), Q(0), Q(1), depth)
