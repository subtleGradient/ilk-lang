"""Necessary slip cost from the lower skew sample alone, not a frame estimate.

PP 149–155, 164–176, 190–203: in a candidate rest frame the first triple
has squared norm x = alpha² v_perp²/c², hence the slip charge is x/alpha³.
Our bound: write e,b for the two lower triples. By PP 701 and the Pfaffian
term at 2298, d=b²-e² and p²=(e·b)² are invariant (the Pfaffian transforms
by det of the basis change). Thus x(x+d) >= p² by Cauchy-Schwarz.

Sharpness: put s=e²+b², r=hypot(d,2p). For e cross b nonzero take a basis
boost with time column gamma*(1,beta), beta=-2(e cross b)/(s+r). Then
|beta|²=(s-r)/(s+r); the transformed triples gamma*(e-beta cross b)
and gamma*(b+beta cross e) are parallel for r>0. For e=x and b=y the
shrinking boost points along -z, as in amt_reserve_oracle. For nonzero null data
the same direction at speed t<1 scales x by (1-t)/(1+t); x=0 would
force both triples zero, impossible under an invertible boost.
"""
from decimal import Decimal, localcontext
from fractions import Fraction
import math

import numpy as np


def _resolve(sample, alpha):
    """Decide cancellations exactly on represented inputs, before taking roots."""
    v = [Fraction(float(x)) for x in sample]
    d = sum(b*b - e*e for e, b in zip(v[:3], v[3:]))
    p = sum(e*b for e, b in zip(v[:3], v[3:]))
    if not p and d >= 0:
        return 0., bool(d or not any(v))
    with localcontext() as ctx:
        ctx.prec = 50
        d, p = (Decimal(x.numerator)/x.denominator for x in (d, p))
        r = (d*d + 4*p*p).sqrt()
        x = 2*p*p/(r+d) if d > 0 else (r-d)/2
        charge = float(x / Decimal.from_float(alpha)**3)
    if not math.isfinite(charge) or charge <= 0:
        raise ArithmeticError("positive slip floor outside float64 range")
    return charge, True


def slip_floor(skew, alpha):
    """Return (float64 infimum, bool attained), both shaped like sample axes.

    skew: float64 [6,...] in lower 01,02,03,23,31,12 order. alpha: positive
    finite scalar. Classification concerns these bits, not pre-rounding data.
    """
    a = np.asarray(skew)
    if a.shape[:1] != (6,) or a.dtype != np.float64 or not np.isfinite(a).all():
        raise ValueError("expected finite float64 lower skew [6,...]")
    if np.ndim(alpha) or np.asarray(alpha).dtype.kind not in "fiu":
        raise ValueError("expected real scalar alpha")
    alpha = float(alpha)
    if not 0 < alpha < math.inf:
        raise ValueError("expected finite positive alpha")

    # Keep products, their squares and final normalization within normal
    # range on the fast path. Extreme scales take the exact-sign path.
    v = a.reshape(6, -1)
    mag = abs(v)
    retry = np.any((mag > 2.**90) | ((mag != 0) & (mag < 2.**-90)), axis=0)
    if not 2.**-90 <= alpha <= 2.**90:
        retry[:] = True
    charge = np.empty(v.shape[1])
    attained = np.ones(v.shape[1], dtype=bool)
    with np.errstate(all="raise"):
        idx = np.flatnonzero(~retry)
        if idx.size:
            e, b = np.split(v[:, idx], 2)
            ee, bb = (e*e).sum(axis=0), (b*b).sum(axis=0)
            d, p = bb-ee, (e*b).sum(axis=0)
            # A six-term sum has absolute error below 8 eps times the
            # unsigned sum. Recompute well before sign becomes uncertain.
            # This switch changes precision only; never snap a value to 0.
            retry[idx] = ((abs(d) < (bb+ee)/1024) |
                          (abs(p) < abs(e*b).sum(axis=0)/1024))
            r = np.hypot(d, 2*p)
            x = (r-d)/2
            pos = d > 0
            x[pos] = 2*p[pos]**2/(r[pos]+d[pos])
            charge[idx] = x / alpha**3
    for i in np.flatnonzero(retry):
        try:
            charge[i], attained[i] = _resolve(v[:, i], alpha)
        except ArithmeticError as error:
            raise ArithmeticError(f"{error} at {np.unravel_index(i, a.shape[1:])}") from error
    return charge.reshape(a.shape[1:]), attained.reshape(a.shape[1:])
