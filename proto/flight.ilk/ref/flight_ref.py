"""flight_ref: the executable reference for `flight`, written from the laws (../laws/*.ilk.lean). Stdlib only.

    arena(value) -> bytes           build the input arena from a Python value (the host's job; the encoder never sees it)
    validate(arena) -> str | None   None when the arena meets the encoder's preconditions (laws: `WellFormed`), else why not
    encode(arena) -> bytes          the bytes React's Flight encoder writes for the value (laws: `encode`)
    stream(arena, piece) -> iter    the same bytes in pieces of `piece` bytes, from a resumable encoder that never holds
                                    more than one piece of output (laws: `StreamLaw`)
    number_text(bits) -> bytes      ECMA-262 Number::toString (NOTE 2's rule), the digits JSON.stringify writes
    bound(arena) -> int             the stated output bound (laws: `size_bound`)

Python values (the conform generator and tests use these): None, True, False, UNDEF, Num(bits) or float, str (code points;
a lone surrogate is a code point in D800-DFFF, and a high one followed by a low one is merged into one astral code point,
as a JS string would read them), list, and dict (insertion order; JS's own-key order is a precondition, see `js_order`).

The arena (README "The input arena"; laws `_flight.ilk.lean`): little-endian, three parts.

    header  16 bytes   u32 magic 0x31544c46 ("FLT1"), u32 node count N, u32 heap bytes H, u32 0
    nodes   16 N bytes one record per node in pre-order: u8 tag, u8 0, u16 0, u32 a, u64 b
    heap    H bytes    string bytes in WTF-8 (UTF-8, plus lone surrogates as their 3-byte form)

    tag  name       a                 b
    0    null       0                 0
    1    false      0                 0
    2    true       0                 0
    3    number     0                 IEEE-754 binary64 bits
    4    string     byte length       heap offset (< 2^32)
    5    array      item count        0             the items follow, each a whole value
    6    object     member count      0             each member follows: a key node, then a whole value
    7    undefined  0                 0
    8    key        byte length       heap offset   only as an object member's first node
"""
from __future__ import annotations

import struct

MAGIC = 0x31544C46
NULL, FALSE, TRUE, NUMBER, STRING, ARRAY, OBJECT, UNDEFINED, KEY = range(9)
TEXT_MIN_UNITS = 1024          # ReactFlightServer.js: `value.length >= 1024` (UTF-16 code units) and well-formed
MAX_DEPTH = 64                 # nesting the encoder must handle (README: decisions)


class _Undef:
    def __repr__(self):
        return "UNDEF"


UNDEF = _Undef()


class Num:
    """A number given by its exact binary64 bits (to reach every NaN payload and -0)."""
    __slots__ = ("bits",)

    def __init__(self, bits):
        self.bits = bits & (2**64 - 1)

    def __repr__(self):
        return f"Num(0x{self.bits:016x})"


def f64_bits(x: float) -> int:
    return struct.unpack("<Q", struct.pack("<d", x))[0]


# ---------------------------------------------------------------------------------------------------------- strings
def merge_pairs(s: str) -> str:
    """A JS string's code points: a high surrogate followed by a low one is one astral code point."""
    out, i = [], 0
    while i < len(s):
        c = ord(s[i])
        if 0xD800 <= c <= 0xDBFF and i + 1 < len(s) and 0xDC00 <= ord(s[i + 1]) <= 0xDFFF:
            out.append(chr(0x10000 + ((c - 0xD800) << 10) + (ord(s[i + 1]) - 0xDC00)))
            i += 2
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


def wtf8(s: str) -> bytes:
    return merge_pairs(s).encode("utf-8", "surrogatepass")


def wtf8_points(b: bytes):
    """Decode WTF-8 into code points (lone surrogates included). Assumes `wtf8_ok(b)`."""
    i, n = 0, len(b)
    while i < n:
        c = b[i]
        if c < 0x80:
            yield c
            i += 1
        elif c < 0xE0:
            yield ((c & 0x1F) << 6) | (b[i + 1] & 0x3F)
            i += 2
        elif c < 0xF0:
            yield ((c & 0x0F) << 12) | ((b[i + 1] & 0x3F) << 6) | (b[i + 2] & 0x3F)
            i += 3
        else:
            yield ((c & 0x07) << 18) | ((b[i + 1] & 0x3F) << 12) | ((b[i + 2] & 0x3F) << 6) | (b[i + 3] & 0x3F)
            i += 4


def wtf8_ok(b: bytes) -> bool:
    """Well-formed WTF-8: shortest-form sequences of code points 0..10FFFF, where a surrogate may appear only if it is
    not a high surrogate immediately followed by a low one (that pair must be written as one 4-byte sequence)."""
    i, n, prev_high = 0, len(b), False
    while i < n:
        c = b[i]
        if c < 0x80:
            ln, lo, cp = 1, 0, c
        elif 0xC2 <= c <= 0xDF:
            ln, lo = 2, 0x80
        elif 0xE0 <= c <= 0xEF:
            ln, lo = 3, 0x800
        elif 0xF0 <= c <= 0xF4:
            ln, lo = 4, 0x10000
        else:
            return False
        if i + ln > n:
            return False
        if ln > 1:
            cp = c & (0x7F >> ln)
            for j in range(1, ln):
                t = b[i + j]
                if t & 0xC0 != 0x80:
                    return False
                cp = (cp << 6) | (t & 0x3F)
            if cp < lo or cp > 0x10FFFF:
                return False
        if 0xDC00 <= cp <= 0xDFFF and prev_high:
            return False
        prev_high = 0xD800 <= cp <= 0xDBFF
        i += ln
    return True


def utf16_units(b: bytes) -> int:
    """JS `.length` of the string: every byte that starts a sequence counts 1, a 4-byte lead counts 2."""
    return sum(1 for c in b if c & 0xC0 != 0x80) + sum(1 for c in b if c >= 0xF0)


def well_formed(b: bytes) -> bool:
    """No lone surrogate (JS `isWellFormed`): in WTF-8, no ED followed by A0..BF. (Total over any bytes, as the textrow
    cell reads them; on well-formed WTF-8 only lone surrogates have this shape.)"""
    return not any(b[i] == 0xED and 0xA0 <= b[i + 1] <= 0xBF for i in range(len(b) - 1))


_SHORT = {0x08: b"\\b", 0x09: b"\\t", 0x0A: b"\\n", 0x0C: b"\\f", 0x0D: b"\\r", 0x22: b'\\"', 0x5C: b"\\\\"}


def quote(b: bytes) -> bytes:
    """JSON.stringify's QuoteJSONString (ECMA-262 25.5.2.3, well-formed JSON.stringify) then UTF-8: the short escapes,
    `\\u00xx` below 0x20, `\\udxxx` for a lone surrogate, every other code point as itself. Hex is lowercase. Total
    over any bytes, byte for byte what the quote cell does; the law (string.ilk.lean) speaks only of WTF-8."""
    out = bytearray(b'"')
    i, n = 0, len(b)
    while i < n:
        c = b[i]
        if c >= 0x20 and c != 0x22 and c != 0x5C and c != 0xED:
            j = i + 1
            while j < n and b[j] >= 0x20 and b[j] != 0x22 and b[j] != 0x5C and b[j] != 0xED:
                j += 1
            out += b[i:j]
            i = j
            continue
        if c in _SHORT:
            out += _SHORT[c]
            i += 1
        elif c < 0x20:
            out += b"\\u%04x" % c
            i += 1
        elif i + 3 > n:            # (not WTF-8: an ED with fewer than 2 bytes after it is copied alone, as the cell does)
            out += b[i:i + 1]
            i += 1
        elif b[i + 1] >= 0xA0:     # ED A0..BF xx: a lone surrogate D800..DFFF
            cp = 0xD000 | ((b[i + 1] & 0x3F) << 6) | (b[i + 2] & 0x3F)
            out += b"\\u%04x" % cp
            i += 3
        else:                      # ED 80..9F xx: an ordinary code point D000..D7FF
            out += b[i:i + 3]
            i += 3
    out += b'"'
    return bytes(out)


# ---------------------------------------------------------------------------------------------------------- numbers
def _decode(bits):
    sign = bits >> 63
    E = (bits >> 52) & 0x7FF
    F = bits & ((1 << 52) - 1)
    if E == 0:
        return sign, F, -1074, E, F
    return sign, F | (1 << 52), E - 1075, E, F


def shortest(m: int, e: int):
    """For x = m * 2^e > 0, the (s, n) of ECMA-262 Number::toString step 5, NOTE 2's rule: k (the digit count of s) as
    small as possible such that rounding s * 10^(n-k) to binary64 (nearest, ties to even) gives x; among those s the one
    whose value is closest to x; on a tie, the even one. Exact integer arithmetic."""
    # Everything in units of 2^(e-2): x = 4m, the rounding interval is (lo, hi), closed iff m is even.
    X = 4 * m
    hi = X + 2
    lo = X - 1 if (m == 1 << 52 and e > -1074) else X - 2
    closed = m % 2 == 0
    sh = e - 2               # value = units * 2^sh

    def cmp_units(s, p, u):
        """sign of s*10^p - u*2^sh."""
        a, b = s, u
        if p >= 0:
            a *= 10 ** p
        else:
            b *= 10 ** (-p)
        if sh >= 0:
            b <<= sh
        else:
            a <<= -sh
        return (a > b) - (a < b)

    def inside(s, p):
        c1 = cmp_units(s, p, lo)
        c2 = cmp_units(s, p, hi)
        return (c1 > 0 or (closed and c1 == 0)) and (c2 < 0 or (closed and c2 == 0))

    # n0: the number of integer digits of x, so 10^(n0-1) <= x < 10^n0.
    num, den = (m << e, 1) if e >= 0 else (m, 1 << -e)
    n0 = len(str(num // den)) if num >= den else 0
    if num < den:
        # x < 1: find n0 <= 0 with 10^(n0-1) <= x
        n0 = 0
        while num * 10 ** (1 - n0) < den:
            n0 -= 1
    for k in range(1, 18):
        p = n0 - k
        if p >= 0:
            fl = num // (den * 10 ** p)
        else:
            fl = (num * 10 ** (-p)) // den
        best = None
        for s in (fl, fl + 1):
            if s <= 0 or not inside(s, p):
                continue
            if best is None:
                best = s
            else:
                # both inside: closest to x; tie -> even
                d1 = abs(cmp_dist(best, p, num, den))
                d2 = abs(cmp_dist(s, p, num, den))
                if d2 < d1 or (d2 == d1 and s % 2 == 0):
                    best = s
        if best is not None:
            s = best
            while s % 10 == 0:      # s * 10^p with trailing zeros is the same value with fewer digits
                s //= 10
                p += 1
            kk = len(str(s))
            return s, p + kk
    raise AssertionError("no 17-digit representation")


def cmp_dist(s, p, num, den):
    """(s*10^p - num/den) scaled by den * 10^max(0,-p): only compared with the same p."""
    if p >= 0:
        return s * 10 ** p * den - num
    return s * den - num * 10 ** (-p)


def to_string(s: int, n: int) -> bytes:
    """ECMA-262 Number::toString steps 6-10 for x > 0 with digits s and exponent n (radix 10)."""
    d = str(s)
    k = len(d)
    if k <= n <= 21:
        r = d + "0" * (n - k)
    elif 0 < n <= 21:
        r = d[:n] + "." + d[n:]
    elif -6 < n <= 0:
        r = "0." + "0" * (-n) + d
    else:
        ex = n - 1
        es = ("+" if ex >= 0 else "-") + str(abs(ex))
        r = d + "e" + es if k == 1 else d[0] + "." + d[1:] + "e" + es
    return r.encode()


def number_text(bits: int) -> bytes:
    """What React's Flight encoder writes for a number value, JSON quoting included: `$NaN`, `$Infinity`, `$-Infinity`
    and `$-0` as strings (ReactFlightServer.js serializeNumber), +0 as `0`, every other value as JSON.stringify's
    Number::toString."""
    sign, m, e, E, F = _decode(bits)
    if E == 0x7FF:
        if F:
            return b'"$NaN"'
        return b'"$-Infinity"' if sign else b'"$Infinity"'
    if m == 0:
        return b'"$-0"' if sign else b"0"
    s, n = shortest(m, e)
    return (b"-" if sign else b"") + to_string(s, n)


# ---------------------------------------------------------------------------------------------------------- the arena
def js_order(keys):
    """JS OrdinaryOwnPropertyKeys order: array indices (canonical decimal < 2^32 - 1) ascending, then the rest as given."""
    def is_index(k):
        return k.isdigit() and k.isascii() and (k == "0" or k[0] != "0") and int(k) < 2**32 - 1
    idx = sorted((k for k in keys if is_index(k)), key=int)
    return idx + [k for k in keys if not is_index(k)]


def arena(value) -> bytes:
    nodes, heap, cache = [], bytearray(), {}

    def put(b):
        off = cache.get(b)
        if off is None:
            off = cache[b] = len(heap)
            heap.extend(b)
        return off

    def node(tag, a=0, b=0):
        nodes.append(struct.pack("<BBHIQ", tag, 0, 0, a, b))

    def walk(v):
        if v is None:
            node(NULL)
        elif v is True:
            node(TRUE)
        elif v is False:
            node(FALSE)
        elif v is UNDEF:
            node(UNDEFINED)
        elif isinstance(v, Num):
            node(NUMBER, 0, v.bits)
        elif isinstance(v, (float, int)):
            node(NUMBER, 0, f64_bits(float(v)))
        elif isinstance(v, str):
            b = wtf8(v)
            node(STRING, len(b), put(b))
        elif isinstance(v, list):
            node(ARRAY, len(v))
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            node(OBJECT, len(v))
            for k, x in v.items():
                b = wtf8(k)
                node(KEY, len(b), put(b))
                walk(x)
        else:
            raise TypeError(type(v))

    walk(value)
    return struct.pack("<IIII", MAGIC, len(nodes), len(heap), 0) + b"".join(nodes) + bytes(heap)


def nodes_of(a: bytes):
    _, n, h, _ = struct.unpack_from("<IIII", a, 0)
    return [struct.unpack_from("<BBHIQ", a, 16 + 16 * i) for i in range(n)], a[16 + 16 * n:]


def validate(a: bytes):
    """None if `a` meets `WellFormed` (laws `_flight.ilk.lean`), else the first reason it does not."""
    if len(a) < 16:
        return "short header"
    magic, n, h, z = struct.unpack_from("<IIII", a, 0)
    if magic != MAGIC or z != 0:
        return "bad magic"
    if n == 0 or len(a) != 16 + 16 * n + h or n >= 2**31 or h >= 2**31:
        return "sizes"
    nodes, heap = nodes_of(a)
    pos = 0

    def value(depth):
        nonlocal pos
        if pos >= n:
            return "truncated"
        tag, z1, z2, x, y = nodes[pos]
        pos += 1
        if z1 or z2:
            return "nonzero pad"
        if tag in (NULL, FALSE, TRUE, UNDEFINED):
            return None if x == 0 and y == 0 else "nonzero field"
        if tag == NUMBER:
            return None if x == 0 else "nonzero field"
        if tag == STRING:
            return string(x, y)
        if tag in (ARRAY, OBJECT):
            if y != 0:
                return "nonzero field"
            if depth >= MAX_DEPTH:
                return "too deep"
            keys = []
            for _ in range(x):
                if tag == OBJECT:
                    if pos >= n or nodes[pos][0] != KEY:
                        return "member without key"
                    kt, k1, k2, kx, ky = nodes[pos]
                    pos += 1
                    if k1 or k2:
                        return "nonzero pad"
                    r = string(kx, ky)
                    if r:
                        return r
                    keys.append(bytes(heap[ky:ky + kx]))
                r = value(depth + 1)
                if r:
                    return r
            if tag == OBJECT:
                if len(set(keys)) != len(keys):
                    return "duplicate key"
                ks = [k.decode("utf-8", "surrogatepass") for k in keys]
                if js_order(ks) != ks:
                    return "keys not in JS order"
            return None
        return "bad tag %d" % tag

    def string(ln, off):
        if off + ln > h or off >= 2**32:
            return "string out of heap"
        if not wtf8_ok(heap[off:off + ln]):
            return "not WTF-8"
        return None

    r = value(0)
    if r:
        return r
    if pos != n:
        return "trailing nodes"
    return None


# ---------------------------------------------------------------------------------------------------------- encoding
def is_text_row(b: bytes) -> bool:
    """At least 1024 UTF-16 units and well-formed. From 3072 bytes on, WTF-8 has at least 1024 units, so the length
    decides (the textrow cell counts units only below 3072 bytes; the same answer on WTF-8, and total over any bytes)."""
    return len(b) >= TEXT_MIN_UNITS and (len(b) >= 3 * TEXT_MIN_UNITS or utf16_units(b) >= TEXT_MIN_UNITS) \
        and well_formed(b)


def hexid(i: int) -> bytes:
    return b"%x" % i


def pieces(a: bytes):
    """The output as a sequence of byte strings, produced in one forward pass per row kind with a stack of counts: the
    encoder's own structure. Pass 1 writes the text rows (strings of tag 4 that are text rows, in node order, ids 1..),
    pass 2 the model row 0. Nothing here holds the whole output."""
    nodes, heap = nodes_of(a)
    tid = 0
    for tag, _, _, x, y in nodes:
        if tag == STRING:
            b = heap[y:y + x]
            if is_text_row(b):
                tid += 1
                yield hexid(tid) + b":T" + hexid(len(b)) + b","
                yield bytes(b)
    yield b"0:"
    tid = 0
    stack = []              # per open container: [kind, values still to come, nothing written yet]
    for tag, _, _, x, y in nodes:
        if stack and (tag == KEY or stack[-1][0] == ARRAY):
            if not stack[-1][2]:
                yield b","
            stack[-1][2] = False
        if tag == KEY:
            yield quote(heap[y:y + x]) + b":"
            continue
        if tag == NULL:
            yield b"null"
        elif tag == FALSE:
            yield b"false"
        elif tag == TRUE:
            yield b"true"
        elif tag == UNDEFINED:
            yield b'"$undefined"'
        elif tag == NUMBER:
            yield number_text(y)
        elif tag == STRING:
            b = heap[y:y + x]
            if is_text_row(b):
                tid += 1
                yield b'"$' + hexid(tid) + b'"'
            elif b[:1] == b"$":
                yield quote(b"$" + bytes(b))
            else:
                yield quote(bytes(b))
        elif tag in (ARRAY, OBJECT):
            if x:
                yield b"[" if tag == ARRAY else b"{"
                stack.append([tag, x, True])
                continue
            yield b"[]" if tag == ARRAY else b"{}"
        # a value is complete: close every container it was the last value of
        while stack:
            stack[-1][1] -= 1
            if stack[-1][1]:
                break
            yield b"]" if stack.pop()[0] == ARRAY else b"}"
    yield b"\n"


def encode(a: bytes) -> bytes:
    return b"".join(pieces(a))


def stream(a: bytes, piece: int):
    """Fixed-size pieces of `encode(a)`: every piece is `piece` bytes except the last, which is 1..piece bytes."""
    buf = bytearray()
    for p in pieces(a):
        buf += p
        while len(buf) >= piece:
            yield bytes(buf[:piece])
            del buf[:piece]
    if buf:
        yield bytes(buf)


def bound(a: bytes) -> int:
    """`size_bound` (laws): 3 for `0:` and the newline, plus per node: a string or key 6L + 32 (the worst escape makes 6
    bytes of 1; a text row's header, its reference and its content fit in 2L + 32), any other node 32 (24 for the
    longest number, a comma and a bracket)."""
    nodes, _ = nodes_of(a)
    return 3 + sum(6 * x + 32 if t in (STRING, KEY) else 32 for t, _, _, x, _ in nodes)
