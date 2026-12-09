#!/usr/bin/env python3
"""Write the sample listing proto/mayaz.ilk/impl/aarch64/bias.ilk.a64.htm from cells.json, with a few notes carried
over from bias.s and the footprint annotations of proto/notes/ilk-multifile-design.md §5, then parse it back and
check the round trip. Stdlib only; light."""
import html, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mclist_proto as mcl   # noqa: E402

OUT = HERE.parents[1] / "mayaz.ilk/impl/aarch64/bias.ilk.a64.htm"


def note(t):
    return f"<ilk-note>{html.escape(t, quote=False)}</ilk-note>"


def inv(name, t):
    return f'<ilk-inv name="{name}">{html.escape(t, quote=False)}</ilk-inv>'


def region(name, access, t):
    return f'<ilk-region name="{name}" access="{access}">{html.escape(t, quote=False)}</ilk-region>'


def main():
    c = json.loads((HERE / "cells.json").read_text())["cells"]["bias"]
    words, kinds, od = c["words"], list(c["kinds"]), c["objdump"]
    text = [l.split("\t", 2)[2] for l in od]

    def at(s, after=0):                       # index of the first objdump line containing s, from `after`
        return next(i for i in range(after, len(text)) if s in text[i])
    i_v28 = at("movi\tv28.4s")
    notes = {
        0: [note("additive masks, 4 columns per step: bg (global) and bl (local, |dpos| <= 64); 0 = may meet, -inf = may not"),
            note("x0 bg · x1 bl · x2 pos · x3 seg · x4 L · x5 Lq · x6 ld. Padded copies (pos 0, seg -1 beyond L) on the stack."),
            note("row bytes")],
        at("dup\tv31.4s"): [note("-inf")],
        at("mov\tv29.s[3]"): [note("v29 = 0 1 2 3")],
        at("cmeq\tv7.4s, v3.4s"): [note("eye")],
        at("orr\tv6.16b, v6.16b, v7.16b", at("cmeq\tv7.4s, v3.4s")): [note("global")],
        at("and\tv5.16b"): [note("local")],
    }
    annos = {
        at("mov\tx7, sp"): [region("pad", "rw", "sp .. sp + 8 * Lq")],
        at("cmp\tx9, x4"): [inv("copy", "sp + x6 = pre.sp ∧ x7 = sp ∧ x8 = sp + 4 * Lq ∧ x9 < Lq")],
        i_v28 + 2: [inv("row", "sp + x6 = pre.sp ∧ x7 = sp ∧ x8 = sp + 4 * Lq ∧ x9 < Lq ∧ x11 = 4 * ld")],
        at("ld1\t"): [inv("col", "row ∧ x17 < Lq ∧ x17 % 4 = 0 ∧ x15 = x7 + 4 * x17 ∧ x16 = x8 + 4 * x17 "
                                 "∧ x13 = bg + x9 * 4 * ld + 4 * x17 ∧ x14 = bl + x9 * 4 * ld + 4 * x17")],
    }
    assert text[i_v28 + 2].startswith("ldr\tw10, [x8"), text[i_v28 + 2]   # bias.s label 4:
    mcl.write(str(OUT), "ilk_bias__aarch64", words, kinds, notes, annos)
    t = time.perf_counter()
    cell, w2, k2, got = mcl.parse(str(OUT))
    ms = 1e3 * (time.perf_counter() - t)
    assert (cell, w2, k2) == ("ilk_bias__aarch64", words, kinds)
    bound = {i: [x[0] for x in v] for i, v in got.items()}
    print(f"{OUT.relative_to(HERE.parents[2])}: {len(words)} words round-trip; parsed in {ms:.1f} ms; bound {bound}")


if __name__ == "__main__":
    main()
