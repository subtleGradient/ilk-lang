"""lean_examples: writes the worked examples of ../laws/{number,string,encode}.ilk.lean from the reference, whose bytes
equal React's on every conform run (results/). Run: python3 lean_examples.py > /dev/stdout; paste is not needed, the
law files include the printed blocks verbatim (regenerate and diff when the reference changes)."""
import math
import sys
import flight_ref as F

def lean_str(b: bytes) -> str:
    s = b.decode("utf-8")
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'

def lean_bytes(b: bytes) -> str:
    """A Lean `Bytes` expression; runs of 16 or more equal bytes become List.replicate."""
    parts, lit, i = [], [], 0
    while i < len(b):
        j = i
        while j < len(b) and b[j] == b[i]:
            j += 1
        if j - i >= 16:
            if lit:
                parts.append("[" + ", ".join(map(str, lit)) + "]")
                lit = []
            parts.append(f"List.replicate {j - i} {b[i]}")
        else:
            lit += list(b[i:j])
        i = j
    if lit:
        parts.append("[" + ", ".join(map(str, lit)) + "]")
    return "(" + " ++ ".join(parts or ["[]"]) + " : Bytes)"

def bytes_expr(b: bytes) -> str:
    try:
        b.decode("ascii")
        if all(32 <= c < 127 or c == 10 for c in b) and len(b) < 200:
            return "ascii " + lean_str(b)
    except UnicodeDecodeError:
        pass
    return lean_bytes(b)

NUMS = [("0.1", 0.1), ("-0.1", -0.1), ("1/3", 1 / 3), ("123.456", 123.456), ("0.1 + 0.2", 0.1 + 0.2),
        ("1e21: the first exponent form", 1e21), ("the double below 1e21: still 21 digits", math.nextafter(1e21, 0)),
        ("1e-7: exponent form", 1e-7), ("1e-6: the last 0.0... form", 1e-6), ("1.5e-7", 1.5e-7), ("123e-20", 123e-20),
        ("the least subnormal", 5e-324), ("the greatest double", 1.7976931348623157e308),
        ("the least normal", 2.2250738585072014e-308), ("the greatest subnormal", 2.225073858507201e-308),
        ("2^53 (asymmetric interval)", 2.0**53), ("2^53 + 2", 2.0**53 + 2), ("1e23 (not exactly representable)", 1e23),
        ("2^-1000 (asymmetric interval)", 2.0**-1000), ("1e16", 1e16), ("100", 100.0), ("-1", -1.0), ("1e20", 1e20),
        ("2^1023 (asymmetric interval)", 2.0**1023), ("5e-310 (subnormal)", 5e-310)]
SPECIAL = [("+0", 0), ("-0", 1 << 63), ("NaN", 0x7FF8000000000000), ("NaN with sign and another payload", 0xFFF0000000000001),
           ("Infinity", 0x7FF0000000000000), ("-Infinity", 0xFFF0000000000000)]

def numbers():
    out = []
    for name, x in NUMS:
        b = F.f64_bits(x)
        out.append(f"  -- {name}\n  numberText 0x{b:016X} = ascii {lean_str(F.number_text(b))}")
    for name, b in SPECIAL:
        out.append(f"  -- {name}\n  numberText 0x{b:016X} = ascii {lean_str(F.number_text(b))}")
    return " ∧\n".join(out)

STRS = [("plain", "abc"), ("quote, backslash, slash", '"\\/'), ("the short escapes", "\b\f\n\r\t"),
        ("other controls: \\u00xx, lowercase", "\x00\x1f"), ("DEL and U+2028 as themselves", "\x7f\u2028"),
        ("2-, 3- and 4-byte UTF-8 as themselves", "é€😀"), ("a lone high surrogate", "\ud800"),
        ("a lone low surrogate", "\udfff"), ("low then high: two lone surrogates", "\udc00\ud800"),
        ("U+D7FF and U+E000 (not surrogates)", "\ud7ff\ue000")]

def strings():
    out = []
    for name, s in STRS:
        b = F.wtf8(s)
        out.append(f"  -- {name}\n  quote {lean_bytes(b)} = {bytes_expr(F.quote(b))}")
    return " ∧\n".join(out)

TEXT = [("1023 units: inline", "x" * 1023, False), ("1024 units: a text row", "x" * 1024, True),
        ("512 astral code points are 1024 units", "😀" * 512, True), ("1024 code points but 1023 units? no: 1023", "😀" * 511 + "a", False),
        ("1024 units with a lone surrogate: inline", "x" * 1023 + "\ud800", False),
        ("1024 three-byte units: 3072 bytes, a text row", "€" * 1024, True)]

def textrows():
    out = []
    for name, s, want in TEXT:
        b = F.wtf8(s)
        assert F.is_text_row(b) == want
        out.append(f"  -- {name}\n  isTextRow {lean_bytes(b)} = {'true' if want else 'false'}")
    return " ∧\n".join(out)

ARENAS = [("null", None), ("an empty array", []), ("an object with every scalar",
          {"a": [1, True, False, None, F.UNDEF], "b": "$x", "c": -0.0, "": "é"}),
          ("nested", [[1, [2, []]], {"k": {}}, "s"]),
          ("a key that is not escaped with $, and index keys first", {"0": "$", "1": "$$", "$k": 1}),
          ("a root string starting with $", "$a"),
          ("a text row: 1024 bytes, referenced as $1", {"t": "x" * 1024, "u": "y"}),
          ("two text rows, ids in pre-order; a $ string as a text row is not escaped", ["$" + "a" * 1023, ["b" * 1030]])]

def encodes():
    out = []
    for name, v in ARENAS:
        a = F.arena(v)
        out.append(f"  -- {name}\n  encode {lean_bytes(a)}\n    = {bytes_expr(F.encode(a))}")
    return " ∧\n".join(out)

def wellformed():
    good = [F.arena(v) for _, v in ARENAS]
    bad = []
    a = bytearray(F.arena({"a": 1, "b": 2})); a[16 + 16 * 3 + 8:16 + 16 * 3 + 9] = a[16 + 16 + 8:16 + 16 + 9]
    bad.append(("a duplicate key", bytes(a)))
    a = bytearray(F.arena({"x": 1, "0": 2}))   # the builder keeps insertion order; JavaScript would list "0" first
    bad.append(("an index key after a name key", bytes(a)))
    a = bytearray(F.arena([1, 2])); a[4] = 2
    bad.append(("a truncated array (count says 2 nodes, 3 needed)", bytes(a[:16 + 32])))
    a = bytearray(F.arena("ab")); a[-1] = 0x80
    bad.append(("a string that is not WTF-8", bytes(a)))
    pair = bytes([0xED, 0xA0, 0xBD, 0xED, 0xB8, 0x80])   # U+D83D U+DE00 as two 3-byte forms
    bad.append(("a split surrogate pair (must be one 4-byte code point)", F.arena("xxxxxx")[:-6] + pair))
    a = bytearray(F.arena(None)); a[17] = 1
    bad.append(("nonzero padding", bytes(a)))
    out = [f"  wellFormedArena {lean_bytes(g)} = true" for g in good]
    for name, b in bad:
        if F.validate(b) is None:
            continue
        out.append(f"  -- {name}\n  wellFormedArena {lean_bytes(b)} = false")
    return " ∧\n".join(out)

if __name__ == "__main__":
    which = sys.argv[1]
    print({"numbers": numbers, "strings": strings, "textrows": textrows, "encodes": encodes,
           "wellformed": wellformed}[which]())
