"""Conditional interval test from ../sources/TENSOR-ROTATION-BOUND.md.

PP 100–125, 145–156, 190–203: multiply both sides of the loop inequality
by alpha**(3/2). This keeps signed flux rational in raw skew coordinates:

    |integral b.n dS| <= ell * integral sqrt(alpha³ (1-q) - |e|²) ds.

Only the square root needs rounding. This module neither reconstructs
enclosures from samples nor verifies the supplied frame or smooth extension.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import Optional, Tuple


def _exact(x):
    if type(x) not in (int, Fraction):
        raise ValueError("use int or Fraction, including for interval endpoints")
    return Fraction(x)


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self):
        object.__setattr__(self, "lo", _exact(self.lo))
        object.__setattr__(self, "hi", _exact(self.hi))
        if self.lo > self.hi:
            raise ValueError("reversed endpoints")

    def distance(self):
        return max(self.lo, -self.hi, Fraction(0))


Triple = Tuple[Interval, Interval, Interval]


@dataclass(frozen=True)
class Segment:
    """Whole-segment bounds on -U00 and (A01,A02,A03); None means unknown."""
    q: Optional[Interval]
    e: Optional[Triple]


@dataclass(frozen=True)
class Result:
    verdict: str
    flux: Interval                 # signed raw b flux, not circulation
    rim_hi: Optional[Fraction]      # raw allowance per unit ell
    ell_min: Optional[Fraction]     # necessary lower bound if rim_hi > 0
    failed_segment: Optional[int] = None


def _triple(box):
    if len(box) != 3 or not all(isinstance(x, Interval) for x in box):
        raise ValueError("three component intervals required")
    return box


def _sqrt_hi(x):
    # sqrt(n/d) = sqrt(n*d)/d. Preserve rational roots exactly, otherwise
    # round upwards with absolute excess less than 2^-96.
    d = x.denominator
    n = x.numerator * d
    k = isqrt(n)
    if k*k == n:
        return Fraction(k, d)
    return Fraction(isqrt(n << 192) + 1, d << 96)


def rectangle(*, plane, widths, heights, faces, rim, alpha, ell, coverage):
    """Test a filled simultaneous comoving rectangle with a C¹ primitive.

    The caller must attest coverage='whole' (all sampling, frame and
    reconstruction errors included). Point samples alone are inadmissible.
    Keep patch/frame/time and enclosure provenance with the inputs.

    plane xy/yz/zx selects the positive normal; yx/zy/xz reverse only
    the sign. In the positive chart, faces[row][col] bounds (A23,A31,A12)
    across a tile or its mean. Supply rim Segments in boundary walk order:
    bottom, right, top reversed, left reversed, one per grid edge.
    widths, heights and alpha are exact positive rationals. ell is a
    positive interval in the same units (ell/dx for cell coordinates)
    or None to request only a scale bound. No verdict asserts feasibility.
    """
    if coverage != "whole":
        raise ValueError("whole-tile and whole-segment enclosures required")
    normals = {"yz": 0, "zx": 1, "xy": 2}
    if plane not in ("yz", "zx", "xy", "zy", "xz", "yx"):
        raise ValueError("invalid plane")
    reverse = plane not in normals
    axis = normals[plane[::-1] if reverse else plane]
    w, h = tuple(map(_exact, widths)), tuple(map(_exact, heights))
    alpha = _exact(alpha)
    if not w or not h or min(*w, *h, alpha) <= 0:
        raise ValueError("positive dimensions and alpha required")
    if ell is not None and (not isinstance(ell, Interval) or ell.lo <= 0):
        raise ValueError("ell must be a positive interval or None")
    lengths = w + h + w[::-1] + h[::-1]
    if len(faces) != len(h) or len(rim) != len(lengths):
        raise ValueError("incomplete face or rim coverage")

    lo = hi = Fraction(0)
    for dy, row in zip(h, faces):
        if len(row) != len(w):
            raise ValueError("wrong face row width")
        for dx, box in zip(w, row):
            b = _triple(box)[axis]
            lo += dx * dy * b.lo
            hi += dx * dy * b.hi
    flux = Interval(-hi, -lo) if reverse else Interval(lo, hi)

    rim_hi = Fraction(0)
    failed = None
    for i, (length, edge) in enumerate(zip(lengths, rim)):
        if not isinstance(edge, Segment):
            raise ValueError("expected a Segment")
        q = edge.q
        if q is not None and (not isinstance(q, Interval) or not 0 <= q.lo <= q.hi <= 1
                              or q.hi == 0):
            raise ValueError("q must enclose a regular rest fraction in (0,1]")
        slip = 0 if edge.e is None else sum(x.distance()**2 for x in _triple(edge.e))
        reserve = alpha**3 * (1 - (0 if q is None else q.lo)) - slip
        if reserve < 0:
            if failed is None:
                failed = i
        else:
            rim_hi += length * _sqrt_hi(reserve)
    if failed is not None:
        return Result("local_failure", flux, None, None, failed)

    required = flux.distance()
    ell_min = required / rim_hi if rim_hi else None
    reject = required > 0 if not rim_hi else ell is not None and required > ell.hi * rim_hi
    return Result("loop_failure" if reject else "inconclusive", flux, rim_hi, ell_min)
