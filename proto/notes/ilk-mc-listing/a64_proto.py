"""Prototype A64 encoding table: only the encodings the eight non-AMX aarch64 cells use (2026-12-09).
Each entry: (name, pattern MSB..LSB with 0/1 fixed bits and letters for fields, [(letter, kind), ...] in render order).
Not the trusted decoder (that is the Lean one); this exists to measure renderings and prove the table shape."""

T = [
    # integer, scalar
    ("add.e",   "10001011001 mmmmm ooo iii nnnnn ddddd", [("d", "XS"), ("n", "XS"), ("m", "X"), ("o", "U"), ("i", "U")]),
    ("sub.e",   "11001011001 mmmmm ooo iii nnnnn ddddd", [("d", "XS"), ("n", "XS"), ("m", "X"), ("o", "U"), ("i", "U")]),
    ("add.r",   "10001011 hh 0 mmmmm iiiiii nnnnn ddddd", [("d", "X"), ("n", "X"), ("m", "X"), ("h", "U"), ("i", "U")]),
    ("subs.r",  "11101011 hh 0 mmmmm iiiiii nnnnn ddddd", [("d", "X"), ("n", "X"), ("m", "X"), ("h", "U"), ("i", "U")]),
    ("orr.r",   "10101010 hh 0 mmmmm iiiiii nnnnn ddddd", [("d", "X"), ("n", "X"), ("m", "X"), ("h", "U"), ("i", "U")]),
    ("add.i",   "100100010 h iiiiiiiiiiii nnnnn ddddd", [("d", "XS"), ("n", "XS"), ("i", "U"), ("h", "U")]),
    ("subs.i",  "111100010 h iiiiiiiiiiii nnnnn ddddd", [("d", "X"), ("n", "XS"), ("i", "U"), ("h", "U")]),
    ("subs.iw", "011100010 h iiiiiiiiiiii nnnnn ddddd", [("d", "W"), ("n", "WS"), ("i", "U"), ("h", "U")]),
    ("and.i",   "100100100 N rrrrrr kkkkkk nnnnn ddddd", [("d", "XS"), ("n", "X"), ("N", "U"), ("r", "U"), ("k", "U")]),
    ("ubfm",    "1101001101 rrrrrr kkkkkk nnnnn ddddd", [("d", "X"), ("n", "X"), ("r", "U"), ("k", "U")]),
    ("movz",    "110100101 hh iiiiiiiiiiiiiiii ddddd", [("d", "X"), ("i", "U"), ("h", "U")]),
    ("movz.w",  "010100101 hh iiiiiiiiiiiiiiii ddddd", [("d", "W"), ("i", "U"), ("h", "U")]),
    ("movn.w",  "000100101 hh iiiiiiiiiiiiiiii ddddd", [("d", "W"), ("i", "U"), ("h", "U")]),
    ("movk.w",  "011100101 hh iiiiiiiiiiiiiiii ddddd", [("d", "W"), ("i", "U"), ("h", "U")]),
    ("madd",    "10011011000 mmmmm 0 aaaaa nnnnn ddddd", [("d", "X"), ("n", "X"), ("m", "X"), ("a", "X")]),
    ("csinv.w", "01011010100 mmmmm cccc 00 nnnnn ddddd", [("d", "W"), ("n", "W"), ("m", "W"), ("c", "C")]),
    ("adr",     "0 ll 10000 iiiiiiiiiiiiiiiiiii ddddd", [("d", "X"), ("A", "ADR")]),
    ("b",       "000101 iiiiiiiiiiiiiiiiiiiiiiiiii", [("i", "B26")]),
    ("b.c",     "01010100 iiiiiiiiiiiiiiiiiii 0 cccc", [("c", "C"), ("i", "B19")]),
    ("cbz",     "10110100 iiiiiiiiiiiiiiiiiii ttttt", [("t", "X"), ("i", "B19")]),
    ("ret",     "1101011001011111000000 nnnnn 00000", [("n", "X")]),
    # hello.ilk experiment (2026-12-09, Tom says it's okay): a supervisor call, for standalone programs only. ILK cells
    # stay syscall-free (\cap); a listing that uses svc is a program, not a cell.
    ("svc",     "11010100000 iiiiiiiiiiiiiiii 00001", [("i", "U")]),
    ("ldr.wr",  "10111000011 mmmmm ooo S 10 nnnnn ttttt", [("t", "W"), ("n", "XS"), ("m", "X"), ("o", "U"), ("S", "U")]),
    ("str.wr",  "10111000001 mmmmm ooo S 10 nnnnn ttttt", [("t", "W"), ("n", "XS"), ("m", "X"), ("o", "U"), ("S", "U")]),
    ("ldp.d+",  "0110110011 iiiiiii aaaaa nnnnn ttttt", [("t", "D"), ("a", "D"), ("n", "XS"), ("i", "S")]),
    ("ldp.d",   "0110110101 iiiiiii aaaaa nnnnn ttttt", [("t", "D"), ("a", "D"), ("n", "XS"), ("i", "S")]),
    ("stp.d",   "0110110100 iiiiiii aaaaa nnnnn ttttt", [("t", "D"), ("a", "D"), ("n", "XS"), ("i", "S")]),
    ("stp.d!",  "0110110110 iiiiiii aaaaa nnnnn ttttt", [("t", "D"), ("a", "D"), ("n", "XS"), ("i", "S")]),
    # SIMD integer
    ("add.v",   "0 q 001110 zz 1 mmmmm 100001 nnnnn ddddd", [("T", "ARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("sub.v",   "0 q 101110 zz 1 mmmmm 100001 nnnnn ddddd", [("T", "ARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("cmeq.v",  "0 q 101110 zz 1 mmmmm 100011 nnnnn ddddd", [("T", "ARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("cmge.v",  "0 q 001110 zz 1 mmmmm 001111 nnnnn ddddd", [("T", "ARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("cmeq.0",  "0 q 001110 zz 100000100110 nnnnn ddddd", [("T", "ARR"), ("d", "V"), ("n", "V")]),
    ("cmge.0",  "0 q 101110 zz 100000100010 nnnnn ddddd", [("T", "ARR"), ("d", "V"), ("n", "V")]),
    ("abs.v",   "0 q 001110 zz 100000101110 nnnnn ddddd", [("T", "ARR"), ("d", "V"), ("n", "V")]),
    ("and.v",   "0 q 001110001 mmmmm 000111 nnnnn ddddd", [("q", "Q"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("bic.v",   "0 q 001110011 mmmmm 000111 nnnnn ddddd", [("q", "Q"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("orr.v",   "0 q 001110101 mmmmm 000111 nnnnn ddddd", [("q", "Q"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("bit.v",   "0 q 101110101 mmmmm 000111 nnnnn ddddd", [("q", "Q"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("shl.v",   "0 q 0011110 iiiiiii 010101 nnnnn ddddd", [("q", "Q"), ("d", "V"), ("n", "V"), ("i", "U")]),
    ("dup.g",   "0 q 001110000 iiiii 000011 nnnnn ddddd", [("q", "Q"), ("d", "V"), ("n", "W"), ("i", "U")]),
    ("dup.e",   "0 q 001110000 iiiii 000001 nnnnn ddddd", [("q", "Q"), ("d", "V"), ("n", "V"), ("i", "U")]),
    ("ins.g",   "01001110000 iiiii 000111 nnnnn ddddd", [("d", "V"), ("i", "U"), ("n", "W")]),
    ("movi.s",  "0 q 00111100000 iii 0 hh 0 01 iiiii ddddd", [("q", "Q"), ("d", "V"), ("i", "U"), ("h", "U")]),
    ("movi.b",  "0 q 00111100000 iii 1110 01 iiiii ddddd", [("q", "Q"), ("d", "V"), ("i", "U")]),
    ("fmov.v",  "0 q 00111100000 iii 1111 01 iiiii ddddd", [("q", "Q"), ("d", "V"), ("i", "U")]),
    # SIMD float (s = sz)
    ("fadd",    "0 q 0011100 s 1 mmmmm 110101 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("fsub",    "0 q 0011101 s 1 mmmmm 110101 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("fmul",    "0 q 1011100 s 1 mmmmm 110111 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("fdiv",    "0 q 1011100 s 1 mmmmm 111111 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("fmax",    "0 q 0011100 s 1 mmmmm 111101 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("fmla",    "0 q 0011100 s 1 mmmmm 110011 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("fmls",    "0 q 0011101 s 1 mmmmm 110011 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("m", "V")]),
    ("fabs",    "0 q 0011101 s 100000111110 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V")]),
    ("fcmlt.0", "0 q 0011101 s 100000111010 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V")]),
    ("fcvtzs",  "0 q 0011101 s 100001101110 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V")]),
    ("frintn",  "0 q 0011100 s 100001100010 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V")]),
    ("fsqrt",   "0 q 1011101 s 100001111110 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V")]),
    ("fmla.e",  "0 q 0011111 s L M mmmm 0001 H 0 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("M", "VE")]),
    ("fmul.e",  "0 q 0011111 s L M mmmm 1001 H 0 nnnnn ddddd", [("T", "FARR"), ("d", "V"), ("n", "V"), ("M", "VE")]),
    # SIMD load/store (z = size, o = opcode: register count)
    ("ld1",     "0 q 0011000100000 0 oooo zz nnnnn ttttt", [("T", "ARR"), ("o", "U"), ("t", "V"), ("n", "XS")]),
    ("st1",     "0 q 0011000000000 0 oooo zz nnnnn ttttt", [("T", "ARR"), ("o", "U"), ("t", "V"), ("n", "XS")]),
    ("ld1+",    "0 q 001100110 mmmmm oooo zz nnnnn ttttt", [("T", "ARR"), ("o", "U"), ("t", "V"), ("n", "XS"), ("m", "X")]),
    ("st1+",    "0 q 001100100 mmmmm oooo zz nnnnn ttttt", [("T", "ARR"), ("o", "U"), ("t", "V"), ("n", "XS"), ("m", "X")]),
    ("ld1r+",   "0 q 001101110 mmmmm 110 0 zz nnnnn ttttt", [("T", "ARR"), ("t", "V"), ("n", "XS"), ("m", "X")]),
]

COND = "eq ne cs cc mi pl vs vc hi ls ge lt gt le al nv".split()
ARR = {(0, 0): "8b", (1, 0): "16b", (0, 1): "4h", (1, 1): "8h", (0, 2): "2s", (1, 2): "4s", (0, 3): "1d", (1, 3): "2d"}
FARR = {(0, 0): "2s", (1, 0): "4s", (1, 1): "2d"}   # (q, sz); (0, 1) is reserved and renders as q0s1


USES = {"ARR": "qz", "FARR": "qs", "VE": "MmHL", "ADR": "il", "B26": "i", "B19": "i"}   # pattern letters a kind reads


def compile_table():
    out = []
    for name, pat, fields in T:
        bits = pat.replace(" ", "")
        assert len(bits) == 32, (name, len(bits))
        mask = val = 0
        pos: dict = {}
        for k, ch in enumerate(bits):
            b = 31 - k
            if ch in "01":
                mask |= 1 << b
                val |= int(ch) << b
            else:
                pos.setdefault(ch, []).append(b)   # MSB first
        used = set()                               # every non-fixed bit is rendered by exactly one field
        for letter, kind in fields:
            used |= set(USES.get(kind, letter))
        assert used == set(pos), (name, sorted(used), sorted(pos))
        out.append((name, mask, val, pos, fields))
    for i, a in enumerate(out):                    # disjoint: no word matches two entries
        for b in out[i + 1:]:
            m = a[1] & b[1]
            assert (a[2] & m) != (b[2] & m), ("overlap", a[0], b[0])
    return out


TAB = compile_table()


def get(w, bits):
    v = 0
    for b in bits:
        v = (v << 1) | ((w >> b) & 1)
    return v


def sext(v, n):
    return v - (1 << n) if v >> (n - 1) else v


def decode(w):
    """word -> (name, [(kind, value), ...]) or None. Every non-fixed bit lands in exactly one rendered value."""
    for name, mask, val, pos, fields in TAB:
        if w & mask != val:
            continue
        vals = []
        for letter, kind in fields:
            if kind == "ARR":
                vals.append((kind, (get(w, pos["q"]), get(w, pos["z"]))))
            elif kind == "FARR":
                vals.append((kind, (get(w, pos["q"]), get(w, pos["s"]))))
            elif kind == "VE":                       # by-element: Rm = M:mmmm, index = H:L (sz=0)
                vals.append((kind, ((get(w, pos["M"]) << 4) | get(w, pos["m"]), (get(w, pos["H"]) << 1) | get(w, pos["L"]))))
            elif kind == "ADR":
                vals.append((kind, sext((get(w, pos["i"]) << 2) | get(w, pos["l"]), 21)))
            elif kind == "B26":
                vals.append((kind, sext(get(w, pos["i"]), 26) * 4))
            elif kind == "B19":
                vals.append((kind, sext(get(w, pos["i"]), 19) * 4))
            elif kind == "S":
                vals.append((kind, sext(get(w, pos[letter]), len(pos[letter]))))
            else:
                vals.append((kind, get(w, pos[letter])))
        return name, vals
    return None
