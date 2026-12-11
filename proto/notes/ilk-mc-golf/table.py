"""The lab's encoding table: the prototype's 64 A64 encodings (../ilk-mc-listing/a64_proto.py, imported, not copied)
plus EXTRA rows the authoring tasks need (csel, cbnz, sub/ldr/str/ldrb/strb/stp/ldp with immediates). The extras
were checked against GNU as + objdump on gold (2026-12-09). The prototype's own load-time checks (32 bits,
disjoint entries, every non-fixed bit rendered exactly once) run again over the combined table.

Here the lab works at pattern-letter level: decode(w) -> (entry, {letter: value}); pack(entry, vals) -> w.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, "..", "ilk-mc-listing"), os.path.join(HERE, "proto")):   # repo, or a packet's .mc/proto
    if os.path.isdir(p):
        sys.path.insert(0, p)
import a64_proto as a64  # noqa: E402
import mclist_proto as mc  # noqa: E402

a64_float = mc.f32          # shortest float32 decimal, or None (render hex)

EXTRA = [
    ("sub.r",   "11001011 hh 0 mmmmm iiiiii nnnnn ddddd", [("d", "X"), ("n", "X"), ("m", "X"), ("h", "U"), ("i", "U")]),
    ("sub.i",   "110100010 h iiiiiiiiiiii nnnnn ddddd", [("d", "XS"), ("n", "XS"), ("i", "U"), ("h", "U")]),
    ("csel",    "10011010100 mmmmm cccc 00 nnnnn ddddd", [("d", "X"), ("n", "X"), ("m", "X"), ("c", "C")]),
    ("cbnz",    "10110101 iiiiiiiiiiiiiiiiiii ttttt", [("t", "X"), ("i", "B19")]),
    ("ldr.xi",  "1111100101 iiiiiiiiiiii nnnnn ttttt", [("t", "X"), ("n", "XS"), ("i", "U")]),
    ("str.xi",  "1111100100 iiiiiiiiiiii nnnnn ttttt", [("t", "X"), ("n", "XS"), ("i", "U")]),
    ("ldrb.i",  "0011100101 iiiiiiiiiiii nnnnn ttttt", [("t", "W"), ("n", "XS"), ("i", "U")]),
    ("strb.i",  "0011100100 iiiiiiiiiiii nnnnn ttttt", [("t", "W"), ("n", "XS"), ("i", "U")]),
    ("stp.x",   "1010100100 iiiiiii aaaaa nnnnn ttttt", [("t", "X"), ("a", "X"), ("n", "XS"), ("i", "S")]),
    ("ldp.x",   "1010100101 iiiiiii aaaaa nnnnn ttttt", [("t", "X"), ("a", "X"), ("n", "XS"), ("i", "S")]),
]


def _compile():
    saved = a64.T
    try:
        a64.T = saved + EXTRA
        return a64.compile_table()          # the prototype's checks, over the combined table
    finally:
        a64.T = saved


class Entry:
    __slots__ = ("name", "mask", "val", "pos", "fields", "kinds")

    def __init__(self, name, mask, val, pos, fields):
        self.name, self.mask, self.val, self.pos, self.fields = name, mask, val, pos, fields
        self.kinds = dict(fields)           # field letter -> kind (multi-letter kinds keyed by their own letter)

    def width(self, letter):
        return len(self.pos[letter])


ENTRIES = [Entry(*e) for e in _compile()]
BY_NAME = {e.name: e for e in ENTRIES}
USES = a64.USES
COND = a64.COND


def get(w, bits):
    v = 0
    for b in bits:
        v = (v << 1) | ((w >> b) & 1)
    return v


def decode(w):
    for e in ENTRIES:
        if w & e.mask == e.val:
            return e, {l: get(w, bits) for l, bits in e.pos.items()}
    return None


def pack(e, vals):
    """vals must give every pattern letter of e, each in range; else ValueError."""
    w = e.val
    for l, bits in e.pos.items():
        if l not in vals:
            raise ValueError(f"missing field {l}")
        v = vals[l]
        if not 0 <= v < 1 << len(bits):
            raise ValueError(f"field {l} out of range")
        for j, b in enumerate(bits):
            w |= ((v >> (len(bits) - 1 - j)) & 1) << b
    return w
