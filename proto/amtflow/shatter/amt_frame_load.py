"""Pointwise PP §§2–3 load diagnostic on amt_sample's ten coordinates."""
from fractions import Fraction
from math import isqrt
from typing import NamedTuple

import numpy as np

import amt_sample


class FrameLoad(NamedTuple):
    known: np.ndarray
    charge: np.ma.MaskedArray
    margin: np.ma.MaskedArray


def _round(a, b, disc):
    """Round a+b√disc once; never turn a nonzero result into zero."""
    if not b:
        value = float(a)
    else:
        # When signs differ, divide the exact norm by the conjugate.
        # Its denominator adds like signs, even at exact cancellation.
        opposite = a*b < 0
        norm = a*a-b*b*disc if opposite else None
        if norm == 0:
            return 0.

        def evaluate(root):
            return norm/(a-b*root) if opposite else a+b*root

        # √(n/m) = √(nm)/m. Bound the integer root from both sides
        # until both endpoints round alike. Rational ties resolve exactly.
        n, m = disc.as_integer_ratio()
        bits = 80
        while True:
            square = (n*m) << (2*bits)
            r = isqrt(square)
            lo = evaluate(Fraction(r, m << bits))
            hi = evaluate(Fraction(r + (r*r != square), m << bits))
            if abs(lo) > abs(hi):
                lo, hi = hi, lo
            value = float(lo)
            try:
                if value == float(hi):
                    break
            except OverflowError:
                pass  # only the outer endpoint overflowed; refine
            bits *= 2
    if value == 0 and (a or b):
        raise ArithmeticError("nonzero result rounds to float64 zero")
    return value


def _dot(x, y):
    return sum(i*j for i, j in zip(x, y))


def _load(sample, alpha3):
    q, *entries = (Fraction(float(x)) for x in sample)
    p, e, b = entries[:3], entries[3:6], entries[6:]
    P, E = _dot(p, p), _dot(e, e)
    if not P:
        a, h, disc = E/alpha3, 0, 0
    else:
        # PP 164–177, 701. With k=dγ², p=kβ and w=p×b, the squared
        # Minkowski norm of i_u A is [k E - 2 e·w + P T/k]/d.
        # Use P/k=k-d before expanding k=(d+√disc)/2.
        d = 1/q-q
        disc = d*d+4*P
        x, y, z = p
        i, j, l = b
        w = (y*l-z*j, z*i-x*l, x*j-y*i)
        T = (_dot(w, w)-_dot(p, e)**2)/P
        a = (d*(E-T)-4*_dot(e, w))/(2*d*alpha3)
        h = (E+T)/(2*d*alpha3)
    return _round(a, h, disc), _round(1-q-a, -h, disc)


def frame_load(samples, alpha):
    """Return the S-frame slip deduction and 1-q minus that deduction.

    PP 145–156, 164–177, 190–203: the margin must accommodate ambient
    depletion, longitudinal and rotational costs together. Its sign is a
    necessary check only. No identification of frame speed with |dh|/c
    from the special shear-free example (425–435), no skew-only minimum.
    At q=1 S selects no frame; mask both readings, even for zero skew.
    """
    alpha = np.asarray(alpha)
    if (alpha.ndim or alpha.dtype.kind not in "iuf" or
            not np.isfinite(alpha) or alpha <= 0):
        raise ValueError("positive finite scalar modulus ratio required")
    alpha3 = Fraction(*alpha.item().as_integer_ratio())**3
    # Check chart membership without evaluating 1/q or |p| in float64.
    a = amt_sample._array(samples, (10,))
    if np.any((a[0] <= 0) | (a[0] > 1)):
        raise ValueError("require 0 < q <= 1")
    known = a[0] < 1
    if np.any(~known & np.any(a[1:4] != 0, axis=0)):
        raise ValueError("flat symmetric sector cannot carry mixed momentum")
    charge = np.ma.masked_all(a.shape[1:])
    margin = np.ma.masked_all(a.shape[1:])
    for index in np.ndindex(known.shape):
        if known[index]:
            try:
                charge[index], margin[index] = _load(a[(slice(None), *index)], alpha3)
            except ArithmeticError as exc:
                raise ArithmeticError(f"frame load at {index}: {exc}") from exc
    return FrameLoad(known, charge, margin)
