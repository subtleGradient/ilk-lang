"""Exact synthetic controls for the slip-only infimum, independent of slip_floor.

Asymmetric Tensor Preprint.tex: 145–156, 164–177, 187–203 give the budget,
timelike frame and mixed entries, hence charge x/alpha**3 for x = sum A0i².
701 gives the signed contraction; 2298 identifies the squared Pfaffian term.

Our certificate: let y = sum Aij² over spatial planes counted once. Under
proper Lorentz congruence y-x and Pf(A) are fixed (the latter scales by
det L). Cauchy gives xy >= Pf(A)², with equality for parallel triples,
including either zero. Decreasing x from equality would decrease y equally
and violate this inequality or nonnegativity. So read x directly in that
witness frame. For nonzero null samples x=y cannot vanish in any invertible
frame; the explicit shrinking sequence below proves infimum zero instead.
These witnesses say nothing about the actual comoving frame or rotation cost.
"""

from fractions import Fraction as Q
from typing import NamedTuple


class Control(NamedTuple):
    name: str
    skew: tuple  # lower 01,02,03,23,31,12
    alpha: Q
    charge: Q
    attained: bool


def transpose(a):
    return tuple(zip(*a))


def product(a, b):
    cols = transpose(b)
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in cols)
                 for row in a)


def congruence(a, frame):
    return product(transpose(frame), product(a, frame))


ETA = ((-1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def boost(k, axis):
    """k = exp(rapidity); the (time, axis) block has eigenvalues k, 1/k."""
    k = Q(k)
    assert k > 0 and sum(t*t for t in axis) == 1
    c, s = (k + 1/k)/2, (k - 1/k)/2
    frame = ((c, *(s*t for t in axis)),) + tuple(
        (s*u, *((i == j) + (c-1)*u*v for j, v in enumerate(axis)))
        for i, u in enumerate(axis))
    assert congruence(ETA, frame) == ETA
    return frame


def matrix(a, b, c, d, e, f):
    return ((0, a, b, c), (-a, 0, f, -e), (-b, -f, 0, d), (-c, e, -d, 0))


def planes(a):
    return (*a[0][1:], a[2][3], a[3][1], a[1][2])


def mixed_square(a):
    return sum(t*t for t in a[0][1:])


def invariants(a):
    raised = congruence(a, ETA)
    signed = sum(a[i][j]*raised[i][j] for i in range(4) for j in range(4))
    pf = a[0][1]*a[2][3] - a[0][2]*a[1][3] + a[0][3]*a[1][2]
    return signed, pf


Z = (0, 0, 1)
OBLIQUE = (Q(2, 3), Q(-1, 3), Q(2, 3))
SEEDS = (
    ("zero", (0, 0, 0, 0, 0, 0)),
    ("mixed", (1, 0, 0, 0, 0, 0)),
    ("spatial", (0, 0, 0, 0, 1, 0)),
    ("parallel", (1, -2, 3, 2, -4, 6)),
    ("anti", (4, 2, -2, -2, -1, 1)),
    ("equal", (0, 1, 0, 0, 1, 0)),
    ("null", (1, 0, 0, 0, 1, 0)),
)


def controls():
    """Frozen exact cases. For each alpha, stack skew tuples as columns [6,N]."""
    if not __debug__:
        raise RuntimeError("Oracle certificates require assertions enabled")
    frames = (("identity", boost(1, Z)), ("+z", boost(2, Z)),
              ("-z", boost(Q(1, 2), Z)), ("oblique", boost(4, OBLIQUE)),
              ("-oblique", boost(Q(1, 4), OBLIQUE)))
    for alpha in (Q(1, 2), Q(1, 4)):
        for name, entries in SEEDS:
            seed = matrix(*(Q(t, 64) for t in entries))
            signed, pf = invariants(seed)
            x = mixed_square(seed)
            attained = name != "null"
            if attained:
                assert x*(x + signed/2) == pf*pf
                floor = x
            else:
                assert x > 0 and signed == pf == 0
                # A = (dt + dz) wedge dx / 64. For every n, the first
                # factor is a left eigenvector with eigenvalue 2^-n and
                # dx is fixed. Thus every finite x_n = x*4^-n > 0.
                for n in (1, 2, 8, 32, 128):
                    k = Q(1, 2**n)
                    smaller = congruence(seed, boost(k, Z))
                    assert planes(smaller) == tuple(k*t for t in planes(seed))
                    assert mixed_square(smaller) == x*k*k > 0
                floor = Q(0)
            for label, frame in frames:
                sample = congruence(seed, frame)
                assert invariants(sample) == (signed, pf)
                assert mixed_square(sample) >= floor
                # Undoing the sampling boost recovers the witness or the
                # start of the limiting sequence, even for oblique frames.
                inverse = congruence(transpose(frame), ETA)
                assert congruence(sample, inverse) == seed
                skew = planes(sample)
                assert matrix(*skew) == sample
                assert all(Q(float(t)) == t for t in skew)
                yield Control(f"{name}/{label}", skew, alpha, floor/alpha**3, attained)


def compare(slip_floor, asarray):
    """Call compare(slip_floor, np.asarray); return all rows without tolerance."""
    cases = tuple(controls())
    for alpha in dict.fromkeys(c.alpha for c in cases):
        group = [c for c in cases if c.alpha == alpha]
        skew = asarray([[float(t) for t in row] for row in zip(*(c.skew for c in group))])
        charge, attained = slip_floor(skew, float(alpha))
        if charge.shape != attained.shape or charge.shape != (len(group),):
            raise ValueError((charge.shape, attained.shape))
        yield from zip(group, charge, attained)


if __name__ == "__main__":
    cases = tuple(controls())
    print(f"{len(cases)} exact controls: {sum(c.attained for c in cases)} attained, "
          f"{sum(not c.attained for c in cases)} limiting")
