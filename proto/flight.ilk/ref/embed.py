#!/usr/bin/env python3
"""embed: keep the cells that flight's encode cell and program carry word for word in step with their own listings.

    python3 embed.py sync     rewrite the blocks in impl/aarch64/encode.ilk.a64.htm from the cells' listings, then the
                              program's encode block from encode's listing (wrapper lines inside it dropped), then fmt
    python3 embed.py check    exit 1 unless every embedded block's words equal its listing's (encode's, and with
                              `ilk elf --check`, the program's)

Why this exists (README, "Cells inside a cell"): a cell may not `bl`, and `ilk elf` embeds cells only in programs, with
no nesting of <ilk-gen> blocks. The encode cell holds the number, quote and textrow cells in one-level
`<ilk-gen use="cell" src=...>` blocks and enters them with `adr x30` + `b`, which is what `bl` does; `ilk elf`'s own
check refuses a cell path, so this script runs the same comparison (ilk/mc/elf.py `cells`) on it. The program embeds
encode's words with encode's wrapper lines dropped, so `ilk elf --check` compares them as one block.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
ROOT = PKG.parents[1]
sys.path.insert(0, str(ROOT / "ilk" / "mc"))
import elf  # noqa: E402
import mclist  # noqa: E402

ENCODE = PKG / "impl" / "aarch64" / "encode.ilk.a64.htm"
PROGRAM = PKG / "demo" / "flight.linux.ilk.a64.htm"


def check_cell(path: Path) -> list:
    lst = mclist.read_file(path)
    errs = []
    for a, b, src in elf.cells(path, lst):
        c = mclist.read_file(src)
        if (lst.words[a:b], lst.kinds[a:b]) != (c.words, c.kinds):
            errs.append(f"{path.name}: block {src.name} differs from its listing")
    return errs


def sync_program():
    """Every cell block of the program from its listing (as elf.sync does), with any wrapper lines inside the listing
    (encode's) and its notes dropped, labels renamed apart."""
    text = mclist.read_text(PROGRAM)
    lines = text.split("\n")
    out, i, k = [], 0, 0
    while i < len(lines):
        m = elf.CELL.fullmatch(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        j = lines.index("</ilk-gen>", i + 1)
        body = mclist.read_text((PROGRAM.parent / m[1]).resolve()).split("\n")
        body = body[body.index(next(l for l in body if l.startswith("<ilk-mc"))) + 1: body.index("</ilk-mc>")]
        body = [l for l in body if not l.startswith("<ilk-note>") and not l.startswith("<ilk-gen") and l != "</ilk-gen>"]
        k += 1
        body = [re.sub(r"\bL(\d+)\b", rf"c{k}_L\1", l) for l in body]
        out += [lines[i]] + body + ["</ilk-gen>"]
        i = j + 1
    PROGRAM.write_text("\n".join(out), encoding="utf-8")


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "sync":
        elf.sync(ENCODE)                  # the cells into encode (elf.sync takes any listing; it is check that refuses cells)
        sync_program()
        if mclist.cmd_fmt([str(PROGRAM)]):
            return 1
    errs = check_cell(ENCODE)
    try:
        elf.check(PROGRAM)
    except elf.ElfError as ex:
        errs.append(str(ex))
    print("\n".join(errs) if errs else "embedded cells equal their listings (encode, program)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
