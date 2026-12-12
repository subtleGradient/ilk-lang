"""schubfach: the number cell's algorithm in Python, with the cell's 64-bit arithmetic, checked against flight_ref.

The digits are R. Giulietti's Schubfach ("The Schubfach way to render doubles", 2020; the algorithm of the JDK's
DoubleToDecimal since JDK 19), changed in two places for ECMA-262 Number::toString:
  * the shortening step (one digit fewer: a multiple of 10 in units of 10^k) is tried whenever s >= 10. The JDK tries it
    only from s >= 100, because Java's Double.toString asks for at least two digits (Java prints 4.9E-324, JavaScript
    5e-324).
  * the output is ECMA's layout (to_string), not Java's.
Everything else is the JDK's: k from floor(q log10 2) (or floor(log10(3/4 2^q)) at the asymmetric interval), a 126-bit
g(k) = floor(10^-k 2^r) + 1 in two 63-bit halves, and rop, the 64 x 126 -> 64-bit product rounded to odd.

    digits(bits) -> (s, k)   x = s * 10^k, s without trailing zeros, for finite nonzero x
    table() -> [(g1, g0)]    for k = K_MIN .. K_MAX, the data words of the cell
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flight_ref as F  # noqa: E402

M64 = (1 << 64) - 1
MASK63 = (1 << 63) - 1
K_MIN, K_MAX = -324, 292
C_MIN = 1 << 52
Q_MIN = -1074


def asr(x, n):   # arithmetic shift of a signed 64-bit value
    return x >> n


def flog10pow2(q):
    return (q * 661971961083) >> 41


def flog10_three_quarters_pow2(q):
    return (q * 661971961083 - 274743187321) >> 41


def flog2pow10(e):
    return (e * 913124641741) >> 38


def g_of(k):
    """floor(10^-k * 2^r) + 1 with 2^125 <= g < 2^126."""
    r = 125 - flog2pow10(-k)
    if -k >= 0:
        num, den = 10 ** (-k) << max(r, 0), 1 << max(-r, 0)
    else:
        num, den = 1 << max(r, 0), (10 ** k) << max(-r, 0)
    g = num // den + 1
    assert 1 << 125 <= g < 1 << 126, k
    return g


def table():
    return [(g_of(k) >> 63, g_of(k) & MASK63) for k in range(K_MIN, K_MAX + 1)]


_T = None


def umulh(a, b):
    return (a * b) >> 64


def rop(g1, g0, cp):
    x1 = umulh(g0, cp)
    y0 = (g1 * cp) & M64
    y1 = umulh(g1, cp)
    z = (y0 >> 1) + x1                 # < 2^64: y0 >> 1 < 2^63, x1 < 2^63 (g0 < 2^63)
    vbp = y1 + (z >> 63)
    return vbp | (((z & MASK63) + MASK63) >> 63)


def digits(bits):
    global _T
    if _T is None:
        _T = table()
    E = (bits >> 52) & 0x7FF
    Fr = bits & ((1 << 52) - 1)
    if E == 0:
        c, q = Fr, Q_MIN
    else:
        c, q = Fr | C_MIN, E - 1075
    out = c & 1
    cb = c << 2
    cbr = cb + 2
    if c != C_MIN or q == Q_MIN:
        cbl = cb - 2
        k = flog10pow2(q)
    else:
        cbl = cb - 1
        k = flog10_three_quarters_pow2(q)
    h = q + flog2pow10(-k) + 2
    g1, g0 = _T[k - K_MIN]
    vb = rop(g1, g0, cb << h)
    vbl = rop(g1, g0, cbl << h)
    vbr = rop(g1, g0, cbr << h)
    s = vb >> 2
    r = None
    if s >= 10:
        sp10 = 10 * (s // 10)
        tp10 = sp10 + 10
        upin = vbl + out <= sp10 << 2
        wpin = (tp10 << 2) + out <= vbr
        if upin != wpin:
            r = (sp10 if upin else tp10, k)
    if r is None:
        t = s + 1
        uin = vbl + out <= s << 2
        win = (t << 2) + out <= vbr
        if uin != win:
            r = (s if uin else t, k)
        else:
            cmp = vb - ((s + t) << 1)
            r = (s if cmp < 0 or (cmp == 0 and s & 1 == 0) else t, k)
    s, k = r
    while s % 10 == 0:
        s //= 10
        k += 1
    return s, k


def number_text(bits):
    E = (bits >> 52) & 0x7FF
    if E == 0x7FF or bits & ((1 << 63) - 1) == 0:
        return F.number_text(bits)
    s, k = digits(bits)
    return (b"-" if bits >> 63 else b"") + F.to_string(s, k + len(str(s)))


if __name__ == "__main__":
    import random
    import math
    import struct
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import conform as C
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    r = random.Random(7)
    cases = [x.bits if isinstance(x, F.Num) else F.f64_bits(x) for x in C.hand_numbers()]
    for i in range(1, 4096):      # every small subnormal, and the powers of two
        cases.append(i)
    for e in range(1, 2047):
        cases.append(e << 52)
        cases.append((e << 52) | ((1 << 52) - 1))
        cases.append((e << 52) + 1)
    for _ in range(n):
        v = C.gen_number(r)
        cases.append(v.bits if isinstance(v, F.Num) else F.f64_bits(v))
    bad = 0
    for b in cases:
        if number_text(b) != F.number_text(b):
            bad += 1
            if bad < 10:
                print(hex(b), number_text(b), F.number_text(b))
    print(f"{len(cases)} numbers, {bad} differ")
