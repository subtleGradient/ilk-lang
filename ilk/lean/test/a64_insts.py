#!/usr/bin/env python3
"""A cell's words spelled as the Lean model's `Inst` terms, the way a proof's `def insts` lists them (stdlib).

    python3 ilk/lean/test/a64_insts.py PKG COL        e.g. proto/tick.ilk slots: prints the `insts` list of its listing

Not trusted: a proof's `insts_ok` compares the list with the model's own decoder by `rfl`, so a slip here shows up
as a failure there. The spelling covers the encodings of tick's three cells and of their blind mutants; a word of any
other encoding is spelled `.unsupported 0x…#32`, which is what the model's decoder makes of a word outside its table.
Used by tick_mutants.py (a mutant's proof gets its own `insts`)."""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ILK = HERE.parent.parent
sys.path[:0] = [str(ILK), str(ILK / "mc")]


def decode(w: int) -> str:
    f = lambda hi, lo: (w >> lo) & ((1 << (hi - lo + 1)) - 1)   # noqa: E731
    r = lambda lo: f"0x{f(lo + 4, lo):02x}#5"                   # noqa: E731
    b = lambda bit: "true" if f(bit, bit) else "false"          # noqa: E731
    if w & 0xff800000 == 0xd2800000:
        return f".movz true 0x{f(22, 21):x}#2 0x{f(20, 5):04x}#16 {r(0)}"
    if w & 0xffc00000 == 0x52800000:
        return f".movz false 0x{f(22, 21):x}#2 0x{f(20, 5):04x}#16 {r(0)}"
    if w & 0xffe00000 == 0xeb000000:
        return f".subsShift {r(16)} 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xffe00000 == 0x8b000000:
        return f".addShift {r(16)} 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xffe00000 == 0xaa000000:
        return f".orrShift {r(16)} 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xff000010 == 0x54000000:
        return f".bCond 0x{f(23, 5):05x}#19 0x{f(3, 0):x}#4"
    if w & 0xffe08000 == 0x9b000000:
        return f".madd {r(16)} {r(10)} {r(5)} {r(0)}"
    if w & 0xffe08000 == 0x9b008000:
        return f".msub {r(16)} {r(10)} {r(5)} {r(0)}"
    if w & 0xffe0fc00 == 0x9ac00800:
        return f".udiv {r(16)} {r(5)} {r(0)}"
    if w & 0xffe0ec00 == 0xb8606800:
        return f".ldrW {r(16)} {b(12)} {r(5)} {r(0)}"
    if w & 0xffe0ec00 == 0xb8206800:
        return f".strW {r(16)} {b(12)} {r(5)} {r(0)}"
    if w & 0xffe0fc00 == 0x38606800:
        return f".ldrb {r(16)} {r(5)} {r(0)}"
    if w & 0xffe0fc00 == 0x38206800:
        return f".strb {r(16)} {r(5)} {r(0)}"
    if w & 0x9f000000 == 0x10000000:
        return f".adr 0x{f(30, 29):x}#2 0x{f(23, 5):05x}#19 {r(0)}"
    if w & 0xff800000 == 0x91000000:
        return f".addImm {b(22)} 0x{f(21, 10):03x}#12 {r(5)} {r(0)}"
    if w & 0xff800000 == 0x71000000:
        return f".subsImmW {b(22)} 0x{f(21, 10):03x}#12 {r(5)} {r(0)}"
    if w & 0xffc00000 == 0xd3400000:
        return f".ubfm 0x{f(21, 16):02x}#6 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xff800000 == 0x92000000 and reserved_logical(f(22, 22), f(15, 10)) is False:
        return f".andImm {b(22)} 0x{f(21, 16):02x}#6 0x{f(15, 10):02x}#6 {r(5)} {r(0)}"
    if w & 0xfc000000 == 0x14000000:
        return f".b 0x{f(25, 0):07x}#26"
    if w & 0xfffffc1f == 0xd65f0000:
        return f".ret {r(5)}"
    return f".unsupported 0x{w:08x}#32"


def reserved_logical(n: int, imms: int) -> bool:
    """DecodeBitMasks is Undefined (Decode.lean, decodeBitMasks with immediate = true)."""
    t = (n << 6) | (~imms & 0x3f)
    if t >> 1 == 0:
        return True
    length = max(i for i in range(7) if t >> i & 1)
    levels = (1 << length) - 1
    return imms & levels == levels


def insts_text(words) -> str:
    return "def insts : List Inst := [\n" + ",\n".join(f"  {decode(w)}" for w in words) + "\n]"


if __name__ == "__main__":
    import mclist
    pkg, col = Path(sys.argv[1]), sys.argv[2]
    lst = pkg / "impl" / "aarch64" / f"{col}.ilk.a64.htm"
    ws = list(mclist.words_of(lst))
    print(",\n".join(f"  {decode(w) + ',':44s}-- {i:2d}" for i, w in enumerate(ws)))
