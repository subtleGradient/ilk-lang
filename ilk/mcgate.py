#!/usr/bin/env python3
"""mcgate: the listing gate. Every assembly cell of a tier that has an ISA table (mclist.TIER_ISA) must have a committed
listing (<col>.ilk.<isa>.htm beside the cell) whose words are the words the build produced. `ilk check`, `ilk build`,
`ilk prove` and `ilk list` ask this module; on any difference they refuse and print the difference as a listing diff.
`ilk list PKG --accept` writes the new listing (ilk.cmd_list), so the change shows up in `git diff` for review.

What is compared (design: proto/notes/ilk-mc-listing-design.md, section 8):
  ELF     the cell's bytes [symbol, symbol + size) and their $x/$d mapping marks: words and code/data kinds.
  Mach-O  no size and no marks: the bytes from the symbol to the next symbol of its section. They must start with the
          listing's words, and whatever follows must be alignment fill (zero words or nop). Words only; the kinds of
          the listing are taken as given. A listing that itself ends in nops therefore cannot be told from fill there.

A listing-only cell (no .s or .c, ilk.Impl.listing) is built from its listing (`listing_source` below), so the gate
passes for it unless the assembler disagrees with the table, which is what it would report.

Stdlib only. `python3 ilk/mcgate.py macho LIB SYMBOL...` prints a Mach-O cell's words (used to compare ELF and Mach-O).
"""
from __future__ import annotations

import difflib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "mc"))
import mclist  # noqa: E402

NOP = 0xD503201F
PAD = (0, NOP)


# ---------------------------------------------------------------------------------------------------- Mach-O

class Macho:
    """The few parts of a little-endian 64-bit Mach-O image this gate needs: sections and defined symbols."""

    def __init__(self, path):
        self.path, self.data = Path(path), Path(path).read_bytes()
        d = self.data
        magic, _cpu, _sub, _ft, ncmds, _sz, _fl, _rs = struct.unpack_from("<8I", d, 0)
        if magic != 0xFEEDFACF:
            raise ValueError(f"{path}: not a thin little-endian 64-bit Mach-O file")
        self.sections, self.syms = [], []         # sections: (name, addr, size, offset); syms: (name, sect 1-based, addr)
        off, symtab = 32, None
        for _ in range(ncmds):
            cmd, size = struct.unpack_from("<2I", d, off)
            if cmd == 0x19:                       # LC_SEGMENT_64
                nsects, = struct.unpack_from("<I", d, off + 64)
                for j in range(nsects):
                    s = off + 72 + 80 * j
                    name = d[s:s + 16].split(b"\0")[0].decode()
                    addr, ssize, offset = struct.unpack_from("<QQI", d, s + 32)
                    self.sections.append((name, addr, ssize, offset))
            elif cmd == 0x2:                      # LC_SYMTAB
                symtab = struct.unpack_from("<4I", d, off + 8)
            off += size
        if symtab is None:
            raise ValueError(f"{path}: no symbol table")
        symoff, nsyms, stroff, _strsize = symtab
        for i in range(nsyms):
            strx, ntype, nsect, _desc, value = struct.unpack_from("<IBBHQ", d, symoff + 16 * i)
            if ntype & 0xE0 or ntype & 0x0E != 0x0E or nsect == 0:      # stabs, undefined and absolute ones
                continue
            end = d.index(b"\0", stroff + strx)
            self.syms.append((d[stroff + strx:end].decode(), nsect, value))

    def cell(self, symbol: str) -> list:
        """The words from `symbol` (C name; the leading underscore is added) up to the next symbol of its section, or
        the section's end."""
        hit = [s for s in self.syms if s[0] == "_" + symbol]
        if len(hit) != 1:
            raise ValueError(f"{self.path}: {len(hit)} defined symbols named _{symbol}, need exactly 1")
        _, nsect, start = hit[0]
        _name, addr, size, offset = self.sections[nsect - 1]
        stop = min([v for _, k, v in self.syms if k == nsect and v > start] + [addr + size])
        a, b = offset + start - addr, offset + stop - addr
        return [int.from_bytes(self.data[i:i + 4], "little") for i in range(a, a + (b - a) // 4 * 4, 4)]


# ---------------------------------------------------------------------------------------------------- the cells

def listing_path(imp, col: str, tier: str) -> Path:
    return imp.files[0].parent / f"{col}.ilk.{mclist.TIER_ISA[tier]}.htm"


def gated_cells(prog, tiers, cols=None) -> list:
    """[(column, tier, impl)] of the assembly cells in `tiers` (those built here) that have an ISA table."""
    return [(c, t, c.impl(t)) for t in tiers if t in mclist.TIER_ISA for c in prog.columns
            if (cols is None or c.name in cols) and c.impl(t) is not None and c.impl(t).kind == "asm"]


def elf_words(lib, cells) -> dict:
    """{(col, tier): (words, kinds)} from an AArch64 ELF library: kinds from the mapping symbols."""
    import a64cell
    elf = a64cell.Elf(Path(lib))
    out = {}
    for col, tier in cells:
        cell, shndx, start = elf.cell(f"ilk_{col}__{tier}")
        marks = elf.marks(shndx, start, len(cell))
        kinds = "".join(next((k for a, k in reversed(marks) if a <= start + 4 * i), "x") for i in range(len(cell) // 4))
        out[(col, tier)] = ([int.from_bytes(cell[i:i + 4], "little") for i in range(0, len(cell), 4)], kinds)
    return out


def library_words(lib, cells) -> dict:
    """The built words of each (col, tier): ELF with kinds, or Mach-O with kinds None."""
    magic = Path(lib).read_bytes()[:4]
    if magic == b"\x7fELF":
        return elf_words(lib, cells)
    m = Macho(lib)
    return {(col, tier): (m.cell(f"ilk_{col}__{tier}"), None) for col, tier in cells}


def shown(path) -> str:
    """A path as printed: relative to the working directory when it is below it."""
    try:
        return str(Path(path).resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(path)


def _diff(path, old_text: str, new_text: str) -> str:
    return "".join(f"    {l}\n" for l in difflib.unified_diff(old_text.splitlines(), new_text.splitlines(),
                                                             f"{shown(path)} (committed)", f"{shown(path)} (built)", n=2, lineterm=""))


def compare(path, cell: str, words, kinds):
    """None when the committed listing at `path` holds exactly the built words (and marks, where the object has them);
    else a message that ends in the listing diff. `kinds` None: Mach-O, words only, trailing fill allowed."""
    path = Path(path)
    if not path.is_file():
        return f"{shown(path)}: no listing (the build has {len(words)} words); review it with `ilk list PKG`, then `ilk list PKG --accept`"
    try:
        old = mclist.read_file(path)
    except mclist.ListingError as ex:
        return f"{ex}"
    n = len(old.words)
    if kinds is None:
        fill = words[n:]
        if words[:n] == old.words and all(w in PAD for w in fill):
            return None
        while len(words) > n and words[-1] in PAD:
            words = words[:-1]
        kinds = "".join(old.kinds) if len(words) == n else "x" * len(words)
    elif words == old.words and list(kinds) == list(old.kinds):
        return None
    items, _msgs = mclist.carry(old, words, list(kinds))
    new_text = mclist.render_listing(path, cell, words, kinds, items)
    return f"{shown(path)}: the build's words differ from the committed listing; the diff:\n" + _diff(path, path.read_text(encoding="utf-8"), new_text)


def check(prog, lib, tiers, cols=None) -> list:
    """The refusals (one message each) for the cells of `tiers` in the library `lib`; [] when every listing holds the
    built words."""
    cells = gated_cells(prog, tiers, cols)
    if not cells:
        return []
    built = library_words(lib, [(c.name, t) for c, t, _ in cells])
    out = []
    for c, t, imp in cells:
        w, k = built[(c.name, t)]
        msg = compare(listing_path(imp, c.name, t), f"ilk_{c.name}__{t}", w, k)
        if msg:
            out.append(msg)
    return out


# ---------------------------------------------------------------------------------------------------- listing-only

def listing_source(path, col: str, tier: str) -> str:
    """The assembly of a listing-only cell: the listing's words between CELL and ENDCELL. Code words are `.inst`, data
    words `.long`, so the assembler writes the same $x/$d marks `ilk list` read. Branches and `adr` are in-cell and
    already resolved to offsets, so nothing relocates. Raises mclist.ListingError (file:line) on a refused listing."""
    lst = mclist.read_file(path)
    sym = f"ilk_{col}__{tier}"
    if lst.cell != sym:
        raise mclist.ListingError(path, [(6, f"the cell is named {lst.cell}; this file's column and tier make it {sym}")])
    if bad := mclist.program_lines(lst):
        raise mclist.ListingError(path, [(n, f"`{op}` is for whole programs; a cell calls nothing, the system included") for n, op in bad])
    body = [f"{'.inst' if k == 'x' else '.long'} 0x{w:08x}" for w, k in zip(lst.words, lst.kinds)]
    return "\n".join([f"// generated by ilk from {Path(path).name}: the listing's words, nothing else. Do not edit.",
                      '.include "_abi.inc"', f"CELL {sym}", *body, f"ENDCELL {sym}", ""])


def words_blob(path) -> bytes:
    """What a listing-only cell's hash covers in place of source text: its words and code/data kinds, nothing else (a
    note or an annotation is not behaviour). Raises mclist.ListingError."""
    lst = mclist.read_file(path)
    return ("\n".join(f"{w:08x}{k}" for w, k in zip(lst.words, lst.kinds)) + "\n").encode()


def main(argv) -> int:
    if len(argv) >= 4 and argv[1] == "macho":
        m = Macho(argv[2])
        for s in argv[3:]:
            print(s, " ".join(f"{w:08x}" for w in m.cell(s)))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
