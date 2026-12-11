"""The lab's encoding table: the repository's table as it was on 2026-12-11, frozen in table-2026-12-11.toml
and read through ilk/mc/mclist.py, plus EXTRA rows that only the lab's tasks need (svc, csel, cbnz, udiv, msub, and sub/ldr/str/ldrb/strb/stp/ldp with
immediates; checked against GNU as + objdump). mclist's own load-time checks (32 bits, disjoint entries,
every non-fixed bit read by exactly one field, unique spellings) run over the combined table.

The lab works at pattern-letter level: decode(w) -> (entry, {letter: value}); pack(entry, vals) -> w.
"""
import os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
_IN_REPO = os.path.join(HERE, "..", "..", "..", "ilk", "mc")
if os.path.isdir(_IN_REPO):
    sys.path.insert(0, _IN_REPO)
import mclist as mc  # noqa: E402       (inside a packet's check.pyz it sits beside this file)

EXTRA = [   # name, op (H0 spelling), pattern, fields
    ("svc",    "svc",   "11010100000 iiiiiiiiiiiiiiii 00001", "i:U"),       # programs only; ILK cells stay syscall-free
    ("sub.r",  "sub",   "11001011 hh 0 mmmmm iiiiii nnnnn ddddd", "d:X n:X m:X h:U i:U"),
    ("sub.i",  "sub.i", "110100010 h iiiiiiiiiiii nnnnn ddddd", "d:XS n:XS i:U h:U"),
    ("csel",   "csel",  "10011010100 mmmmm cccc 00 nnnnn ddddd", "d:X n:X m:X c:C"),
    ("cbnz",   "cbnz",  "10110101 iiiiiiiiiiiiiiiiiii ttttt", "t:X i:B19"),
    ("ldr.xi", "ldr.x", "1111100101 iiiiiiiiiiii nnnnn ttttt", "t:X n:XS i:U"),
    ("str.xi", "str.x", "1111100100 iiiiiiiiiiii nnnnn ttttt", "t:X n:XS i:U"),
    ("ldrb.i", "ldrb",  "0011100101 iiiiiiiiiiii nnnnn ttttt", "t:W n:XS i:U"),
    ("strb.i", "strb",  "0011100100 iiiiiiiiiiii nnnnn ttttt", "t:W n:XS i:U"),
    ("udiv",   "udiv",  "10011010110 mmmmm 000010 nnnnn ddddd", "d:X n:X m:X"),
    ("msub",   "msub",  "10011011000 mmmmm 1 aaaaa nnnnn ddddd", "d:X n:X m:X a:X"),
    ("stp.x",  "stp",   "1010100100 iiiiiii aaaaa nnnnn ttttt", "t:X a:X n:XS i:S"),
    ("ldp.x",  "ldp",   "1010100101 iiiiiii aaaaa nnnnn ttttt", "t:X a:X n:XS i:S"),
]

H0_OP = {   # the op names of the one-letter syntax the listings had until 2026-12-11 (variants h0, h1), where not the entry's own name
    "add.r": "add", "subs.r": "subs", "orr.r": "orr", "ldp.d+": "ldp.dp", "stp.d!": "stp.dw", "add.v": "add",
    "sub.v": "sub", "cmeq.v": "cmeq", "cmge.v": "cmge", "cmeq.0": "cmeq.z", "cmge.0": "cmge.z", "abs.v": "abs",
    "and.v": "and", "bic.v": "bic", "orr.v": "orr", "bit.v": "bit", "shl.v": "shl", "dup.g": "dup", "ins.g": "ins",
    "movi.s": "movi", "fmov.v": "fmov", "fcmlt.0": "fcmlt.z", "fmla.e": "fmla.x", "fmul.e": "fmul.x", "ld1+": "ld1.p",
    "st1+": "st1.p", "ld1r+": "ld1r.p",
}
H0_OP |= {n: op for n, op, _, _ in EXTRA}


def _load():
    name = "table-2026-12-11.toml"
    try:
        base = __loader__.get_data(os.path.join(HERE, name)).decode()             # inside check.pyz
    except (OSError, AttributeError):
        base = open(os.path.join(HERE, name), encoding="utf-8").read()
    have = {l.split('"')[1] for l in base.split("\n") if l.startswith("name = ")}
    for n, op, pat, f in EXTRA:              # a row the repository's table has since gained wins over ours
        if n not in have:
            base += f'\n[[op]]\nname = "{n}"\npat = "{pat}"\nf = "{f}"\n'
    with tempfile.NamedTemporaryFile("w", suffix=".toml", encoding="utf-8") as t:
        t.write(base)
        t.flush()
        return mc.Isa(t.name)


ISA = _load()
COND = mc.COND
a64_float = mc.f32          # shortest float32 decimal, or None (render hex)


class Entry:
    __slots__ = ("name", "op", "val", "pos", "fields", "kinds", "enc")

    def __init__(self, enc):
        self.enc, self.name, self.val, self.pos, self.fields = enc, enc.name, enc.val, enc.pos, enc.fields
        self.op = H0_OP.get(enc.name, enc.name)
        self.kinds = dict(enc.fields)       # field letter -> kind (multi-letter kinds keyed by their own letter)

    def width(self, letter):
        return len(self.pos[letter])


ENTRIES = [Entry(e) for e in ISA.encs]
BY_NAME = {e.name: e for e in ENTRIES}


def get(w, bits):
    v = 0
    for b in bits:
        v = (v << 1) | ((w >> b) & 1)
    return v


def decode(w):
    for m, v, enc in ISA.pats:
        if w & m == v:
            e = BY_NAME[enc.name]
            return e, {l: get(w, bits) for l, bits in e.pos.items()}
    return None


def pack(e, vals):
    """vals must give every pattern letter of e, each in range and admitted by the entry's `where`; else ValueError."""
    w = e.val
    for l, bits in e.pos.items():
        if l not in vals:
            raise ValueError(f"missing field {l}")
        v = vals[l]
        if not 0 <= v < 1 << len(bits):
            raise ValueError(f"field {l} out of range")
        for j, b in enumerate(bits):
            w |= ((v >> (len(bits) - 1 - j)) & 1) << b
    if not any(w & m == v for m, v in e.enc.pats):
        raise ValueError("a field value this encoding does not admit")
    return w
