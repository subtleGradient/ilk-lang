#!/usr/bin/env python3
"""tables: the constant data of the WebAssembly encoder (impl/wasm/encode.wat), written between its markers.

    python3 ref/wasm/tables.py            rewrite the data segments in impl/wasm/encode.wat
    python3 ref/wasm/tables.py --check    exit 1 if they differ from what this writes

Layout (the addresses are the encoder's constants; encode.wat names them in its header comment):

    0      DIG   200 bytes   "00" "01" ... "99": two decimal digits per lookup
    256    HEX    16 bytes   "0123456789abcdef"
    288    LIT    59 bytes   null true false "$undefined" "$NaN" "$Infinity" "$-Infinity" "$-0"
    384    ESC   128 bytes   per ASCII byte: 0 copy it, 'u' write \\u00xx, else the letter after the backslash
    1024   G    9872 bytes   Schubfach's g(k) for k = -324 .. 292: two little-endian i64 per k, g1 then g0, where
                             g(k) = floor(10^-k 2^r) + 1 with r = 125 - floor(-k log2 10), 2^125 <= g < 2^126,
                             g1 = g >> 63, g0 = g mod 2^63

g is R. Giulietti's ("The Schubfach way to render doubles", 2020; the JDK's DoubleToDecimal); flog2pow10 is the same
integer approximation of floor(e log2 10) the encoder's code uses. Stdlib only.
"""
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parents[2]
WAT = PKG / "impl/wasm/encode.wat"
BEGIN, END = ";; tables:begin (ref/wasm/tables.py writes these lines; do not edit by hand)", ";; tables:end"
K_MIN, K_MAX = -324, 292
LIT = [b"null", b"true", b"false", b'"$undefined"', b'"$NaN"', b'"$Infinity"', b'"$-Infinity"', b'"$-0"']


def flog2pow10(e):
    return (e * 913124641741) >> 38


def g_of(k):
    r = 125 - flog2pow10(-k)
    if k <= 0:
        num, den = 10 ** (-k), 1
    else:
        num, den = 1, 10 ** k
    if r >= 0:
        num <<= r
    else:
        den <<= -r
    g = num // den + 1
    assert 1 << 125 <= g < 1 << 126, k
    return g


def esc():
    t = bytearray(128)
    for c in range(0x20):
        t[c] = ord("u")
    for c, ch in ((8, "b"), (9, "t"), (10, "n"), (12, "f"), (13, "r"), (0x22, '"'), (0x5C, "\\")):
        t[c] = ord(ch)
    return bytes(t)


def segments():
    """[(address, bytes)]."""
    g = bytearray()
    for k in range(K_MIN, K_MAX + 1):
        v = g_of(k)
        g += (v >> 63).to_bytes(8, "little") + (v & ((1 << 63) - 1)).to_bytes(8, "little")
    return [(0, b"".join(b"%02d" % i for i in range(100))), (256, b"0123456789abcdef"), (288, b"".join(LIT)),
            (384, esc()), (1024, bytes(g))]


def wat_string(b):
    return '"' + "".join(chr(x) if 0x20 <= x < 0x7F and chr(x) not in '"\\' else f"\\{x:02x}" for x in b) + '"'


def text():
    out = [BEGIN]
    for addr, b in segments():
        out.append(f"  (data (i32.const {addr})")
        for i in range(0, len(b), 32):
            out.append("    " + wat_string(b[i:i + 32]) + (")" if i + 32 >= len(b) else ""))
    out.append("  " + END)
    return "\n".join(out)


def main():
    src = WAT.read_text()
    m = re.search(re.escape(BEGIN) + r".*?" + re.escape(END), src, re.S)
    if not m:
        sys.exit(f"{WAT}: no tables markers")
    want = text()
    have = m.group(0)
    if "--check" in sys.argv:
        if have != want:
            print(f"{WAT}: tables differ from ref/wasm/tables.py; run it", file=sys.stderr)
            return 1
        print("tables: ok")
        return 0
    WAT.write_text(src[:m.start()] + want + src[m.end():])
    print(f"tables: wrote {sum(len(b) for _, b in segments())} bytes of data into {WAT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
