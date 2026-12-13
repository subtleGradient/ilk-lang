"""Exact observer controls on lower tensors. No evolution or fitted state."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
OBLIQUE = (F(3, 5), 0, F(4, 5))
NORMAL = (F(4, 5), 0, -F(3, 5))


def form(a, m, b):
    return sum(x * y * m[i][j] for i, x in enumerate(a) for j, y in enumerate(b))


def unit(n):
    if len(n) != 3 or sum(x*x for x in n) != 1:
        raise ValueError("expected spatial unit vector")


def fixture(q, speed, axis, skew):
    """Congruence on a rest sample; speed is relative to observer, c=1."""
    unit(axis)
    if not 0 < q <= 1 or abs(speed) >= 1:
        raise ValueError("outside regular ledger or boost domain")
    gamma = {0: F(1), F(8, 17): F(17, 15), F(3, 5): F(5, 4)}[abs(speed)]
    assert gamma**2 * (1 - speed**2) == 1
    r = 1 / q
    rest = ((-q, skew, 0, 0), (-skew, r, 0, 0),
            (0, 0, r, skew), (0, 0, -skew, r))
    mixed = tuple(-gamma * speed * x for x in axis)
    basis = [(gamma, *mixed)]
    for i, x in enumerate(axis):
        basis.append((mixed[i], *(int(i == j) + (gamma-1)*x*y
                                  for j, y in enumerate(axis))))
    return tuple(tuple(form(a, rest, b) for b in basis) for a in basis)


def packing(lower):
    if len(lower) != 4 or any(len(row) != 4 for row in lower):
        raise ValueError("expected full 4x4 sample")
    return tuple(tuple(F(lower[i][j] + lower[j][i] - 2*(i == j), 4)
                       for j in range(1, 4)) for i in range(1, 4))


def resolve(e, lateral, axial):
    """Return lateral, axial, signed tensor shear and engineering shear."""
    unit(lateral)
    unit(axial)
    if sum(a*b for a, b in zip(lateral, axial)) != 0:
        raise ValueError("nonorthogonal plane axes")
    plus = tuple(a+b for a, b in zip(lateral, axial))
    minus = tuple(a-b for a, b in zip(lateral, axial))
    # Two factors of 1/sqrt(2) from the rotated unit vectors.
    shear = F(form(plus, e, minus), 2)
    return form(lateral, e, lateral), form(axial, e, axial), shear, 2*shear


def predict():
    rows = []
    for (axis, side), q, speed in product(
            [(Z, X), (OBLIQUE, NORMAL)], (F(1), F(1, 2), F(16, 25)),
            (F(0), F(8, 17), F(3, 5))):
        base = (1/q - 1)/2
        weight = (1/q - q)/(1 - speed**2)
        gap = weight * speed**2 / 2
        reference = None
        for v, skew in product((speed, -speed), (F(0), F(1, 32), -F(1, 32))):
            lower = fixture(q, v, axis, skew)
            e = packing(lower)
            if reference is None:
                reference = e
            assert e == reference
            for i, x in enumerate(axis, 1):
                raised = -(lower[0][i] + lower[i][0])/2
                assert raised == weight*v*x
                if not skew and q == 1-v*v:
                    assert raised == (1/q**2 - 1)*v*x
                for j, y in enumerate(axis):
                    assert e[i-1][j] == base*(i-1 == j) + gap*x*y
            for n in (X, Y, Z, OBLIQUE, NORMAL):
                projection = sum(a*b for a, b in zip(axis, n))
                assert form(n, e, n) == base + gap*projection**2 >= 0
            row = resolve(e, side, axis)
            assert row == (base, base+gap, -gap/2, -gap)
            assert resolve(e, axis, side)[3] == gap
            assert resolve(e, X, Z)[3] == gap*(axis[0]**2-axis[2]**2)
        rows.append((axis, q, speed, row))
    return tuple(rows)


def invalid_controls():
    for call in (
        *(lambda q=q: fixture(q, 0, Z, 0) for q in (-1, 0, 2)),
        *(lambda v=v: fixture(F(1), v, Z, 0) for v in (-1, 1, 2)),
        lambda: fixture(F(1), 0, (0, 0, 0), 0),
        lambda: packing((X, Y, Z)),
        lambda: resolve((X, Y, Z), Z, Z),
    ):
        try:
            call()
        except ValueError:
            continue
        raise AssertionError("invalid input accepted")


def compare(rows):
    pp = next(row for axis, q, v, row in rows
              if axis == Z and q == F(1, 2) and v == F(8, 17))
    amplitude, nu = F(4, 25), F(1, 3)
    lateral = nu*amplitude
    cm = resolve(((lateral, 0, 0), (0, lateral, 0), (0, 0, -amplitude)), X, Z)
    assert cm[3] == (1+nu)*amplitude == -pp[3] > 0
    assert cm[1] < 0 < pp[1]
    for label, row in (("PP", pp), ("CM", cm)):
        print(label, *row)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("checks require assertions")
    print("recipe", sha256(Path(__file__).read_bytes()).hexdigest())
    invalid_controls()
    predictions = predict()
    print("rows", len(predictions), sha256(repr(predictions).encode()).hexdigest(),
          flush=True)
    compare(predictions)
