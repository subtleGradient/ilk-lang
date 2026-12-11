#!/usr/bin/env python3
"""elf: a whole program's machine-code listing -> a static Linux ELF executable. No assembler, no linker, no libc.

    ilk elf PROGRAM OUT        check PROGRAM, then write OUT (mode 755) and print its size and sha256
    ilk elf --check PROGRAM    check only: every embedded cell is word for word its own listing
    ilk elf --sync PROGRAM     rewrite every embedded cell from its own listing, then `ilk fmt` the program

The convention, written once (2026-12-11, for proto/tick.ilk; hello's demo is the same shape without cells):

  program    a listing (standard Arm assembly, `ilk fmt`) that is not a cell: it lives outside impl/<tier>/, for example
             PKG/demo/<name>.linux.ilk.a64.htm, so `svc` and `bl` are allowed. Its first word is the entry point. It is
             one listing: the binary's code and constant data are exactly its words, in order, and nothing else.
  cells      a cell the program calls is embedded, not linked: its words sit inside the program between
             `<ilk-gen use="cell" src="PATH">` and `</ilk-gen>`, PATH relative to the program file, and are called with
             `bl` to the label before the block. `check` refuses a block whose words differ from the words of the
             listing at PATH. So a proof or a check about the cell's own listing is about the very words the program
             runs (branches inside a cell are relative, so its words do not depend on where it sits), and a cell edit
             reaches the program only through `--sync`, which a reviewer sees in the program's diff.
  memory     one zero-filled read-write segment, declared by one annotation anywhere in the program:
             `<ilk-region name="bss" access="rw">ADDRESS SIZE</ilk-region>` (two numbers, decimal or 0x; ADDRESS a multiple
             of 4 KiB, at least 16 MiB above the code). The program reaches it by absolute address (`mov` of the
             address). No other writable memory exists besides the stack the kernel gives. Without the annotation the
             program has no segment but its code.
  layout     ELF64, little-endian, EM_AARCH64, ET_EXEC (not position independent): the file is mapped read+execute at
             0x400000 (the ELF header, three program headers, then the words: the entry is 0x4000e8); the bss segment
             read+write at ADDRESS; PT_GNU_STACK read+write, so the stack is not executable. No sections, no symbols:
             `objdump -d` needs `-b binary -m aarch64` and the offset; `ilk words` reads the listing instead.
  identity   the output is a pure function of the listing's words and the bss line: same listing, same bytes.

Reasons: one listing per program keeps "what runs" one file that `ilk words` turns into the code, with no symbol
resolution to trust; embedding keeps a cell's proof valid in the program; a fixed address needs no relocation.
"""
from __future__ import annotations

import hashlib
import os
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mclist  # noqa: E402

BASE = 0x400000
EHSZ, PHSZ, NPH = 64, 56, 3
ENTRY = BASE + EHSZ + NPH * PHSZ
CELL = re.compile(r'<ilk-gen use="cell" src="([^"<>&]+)">')
PAGE = 4096


class ElfError(Exception):
    pass


def cells(path: Path, lst) -> list:
    """[(first word, end word, source path)] of each embedded cell."""
    out = []
    for a, b, line in lst.gens:
        m = CELL.fullmatch(line)
        if m:
            out.append((a, b, (path.parent / m[1]).resolve()))
    return out


def bss(lst) -> "tuple | None":
    found = [t for its in lst.items.values() for (tag, attrs, t) in its if tag == "ilk-region" and dict(attrs).get("name") == "bss"]
    if not found:
        return None
    if len(found) > 1:
        raise ElfError("more than one bss region")
    m = re.fullmatch(r"\s*(0x[0-9a-fA-F]+|\d+)\s+(0x[0-9a-fA-F]+|\d+)\s*", found[0])
    if not m:
        raise ElfError(f"bss region `{found[0]}`: want `ADDRESS SIZE`")
    addr, size = int(m[1], 0), int(m[2], 0)
    if addr % PAGE or size <= 0 or addr < BASE + (1 << 24):
        raise ElfError(f"bss region {addr:#x} +{size}: the address must be page aligned and at least 16 MiB above the code")
    return addr, size


def check(path) -> tuple:
    """(listing, bss) of a program whose embedded cells match their listings; ElfError otherwise."""
    path = Path(path)
    lst = mclist.read_file(path)
    if mclist.path_cell(path):
        raise ElfError(f"{path} is a cell (impl/<tier>/): a program lives elsewhere, e.g. demo/")
    errs = []
    for a, b, src in cells(path, lst):
        try:
            c = mclist.read_file(src)
        except (OSError, mclist.ListingError) as ex:
            errs.append(f"cell {src}: {ex}")
            continue
        if (lst.words[a:b], lst.kinds[a:b]) != (c.words, c.kinds):
            n = next((i for i, (x, y) in enumerate(zip(lst.words[a:b], c.words)) if x != y), min(b - a, len(c.words)))
            errs.append(f"cell {os.path.relpath(src, path.parent)}: the program's {b - a} words differ from the listing's "
                        f"{len(c.words)} (first at word {n}); `ilk elf --sync {path}` takes the listing's")
    if errs:
        raise ElfError("\n".join(errs))
    return lst, bss(lst)


def image(lst, seg) -> bytes:
    code = struct.pack(f"<{len(lst.words)}I", *lst.words)
    size = EHSZ + NPH * PHSZ + len(code)
    eh = (b"\x7fELF" + bytes([2, 1, 1, 0]) + bytes(8)
          + struct.pack("<HHIQQQIHHHHHH", 2, 183, 1, ENTRY, EHSZ, 0, 0, EHSZ, PHSZ, NPH, 0, 0, 0))
    ph = struct.pack("<IIQQQQQQ", 1, 5, 0, BASE, BASE, size, size, PAGE)
    if seg:
        ph += struct.pack("<IIQQQQQQ", 1, 6, 0, seg[0], seg[0], 0, seg[1], PAGE)
    else:   # keep three headers: an empty PT_NULL in its place
        ph += struct.pack("<IIQQQQQQ", 0, 0, 0, 0, 0, 0, 0, 0)
    ph += struct.pack("<IIQQQQQQ", 0x6474E551, 6, 0, 0, 0, 0, 0, 16)
    return eh + ph + code


def build(path, out) -> bytes:
    lst, seg = check(path)
    data = image(lst, seg)
    tmp = Path(str(out) + ".tmp")
    tmp.write_bytes(data)
    os.chmod(tmp, 0o755)
    os.replace(tmp, out)
    return data


def sync(path) -> int:
    """Replace each cell block's lines with its listing's body (labels renamed apart), then fmt. Returns blocks changed."""
    path = Path(path)
    text = mclist.read_text(path)
    lines, out, i, changed, k = text.split("\n"), [], 0, 0, 0
    while i < len(lines):
        m = CELL.fullmatch(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        j = lines.index("</ilk-gen>", i + 1)
        src = (path.parent / m[1]).resolve()
        body = mclist.read_text(src).split("\n")
        body = body[body.index(next(l for l in body if l.startswith("<ilk-mc"))) + 1: body.index("</ilk-mc>")]
        k += 1
        body = [re.sub(r"\bL(\d+)\b", rf"cell{k}_L\1", l) if not l.startswith("<ilk-") else l for l in body]
        body = [l for l in body if not l.startswith("<ilk-note>")]      # the cell's notes stay in its own listing
        changed += body != lines[i + 1:j]
        out += [lines[i]] + body + ["</ilk-gen>"]
        i = j + 1
    path.write_text("\n".join(out), encoding="utf-8")
    rc = mclist.cmd_fmt([str(path)])
    if rc:
        raise ElfError(f"{path}: fmt failed after sync")
    return changed


def main(argv) -> int:
    try:
        if argv[:1] == ["--check"] and len(argv) == 2:
            lst, seg = check(argv[1])
            print(f"{argv[1]}: ok, {len(lst.words)} words, {len(cells(Path(argv[1]), lst))} embedded cell(s) match, "
                  f"bss {'none' if not seg else f'{seg[0]:#x} +{seg[1]}'}")
            return 0
        if argv[:1] == ["--sync"] and len(argv) == 2:
            n = sync(argv[1])
            print(f"{argv[1]}: {n} cell block(s) changed")
            return 0
        if len(argv) == 2 and not argv[0].startswith("-"):
            data = build(argv[0], argv[1])
            print(f"wrote {argv[1]}: {len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()}")
            return 0
    except (ElfError, mclist.ListingError) as ex:
        print(f"elf: {ex}", file=sys.stderr)
        return 1
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
