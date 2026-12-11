#!/usr/bin/env python3
"""a64cell: take one AArch64 assembly cell's machine words out of the library ilk builds, as a Lean term.

    python3 ilk/a64cell.py PKG COL TIER [--check] [--out DIR]
    e.g.    ilk/a64cell.py proto/mayaz.ilk bias aarch64

It writes two files (with --check it compares them with what is on disk and writes nothing; exit 1 on a difference;
with --out DIR both go into DIR instead, for a copy of a package whose name would overwrite the real one's).
NAME is the package, column and tier in camel case (mayaz, bias, aarch64 -> MayazBiasAarch64; `cell_name` below):

    ilk/lean/IlkLean/A64/Cell/NAME.lean    the cell's words, and the source file and line of each word. A Lean module
                                           of its own that the library's root does not import: `ilk prove` splices its
                                           text into a proof's file (prove.py, cell_hook), the tests import it.
    ilk/lean/test/NAME.objdump.txt         objdump's reading of each word, for the decoder test

The files are committed, because Lean runs on hosts that cannot assemble AArch64. --check on an AArch64 host says
whether they still match the source.

What it does, in order. Each step is a few lines below; steps 2 and 4 are the trusted ones.

 1. Build the package the way `ilk check` does (ilk.py's write_build, into a temporary folder).
 2. Read the ELF symbol ilk_COL__TIER from that library: its `size` bytes are the cell (own ELF reader, no tools).
 3. Assemble the cell's source file alone with `as --gdwarf-2` and the same include folders, and read the same
    symbol from that object. Its bytes must equal step 2's, or the tool stops. So the line table of this object
    describes the words ilk built.
 4. Decode that object's DWARF line table (own decoder, versions 2 to 4) to rows (address, file, line). Each word
    gets the file and line of the last row at or before it inside the cell.
 5. Run `objdump -d` on the library over the symbol's address range, with every branch target rewritten relative
    to the cell's start. Its words must equal step 2's too.

A listing-only cell (no .s: impl/<tier>/<col>.ilk.a64.htm is the cell, ilk.Impl.listing) has no line table. Its
steps 3 and 4 are the listing instead: each word's file and line are the listing's own line that spells it. Its words
are still step 2's. For both kinds of cell the committed listing, when there is one, must hold step 2's words (the
listing gate's rule, mcgate.py), or the tool stops before writing anything; so a new cell's order is `ilk list PKG
--accept`, then this tool.

Linux/ELF, AArch64, on an AArch64 host (it runs the native `as`, `gcc` and `objdump`). Nothing here is heavy.
The line table is not trusted by any proof: it only says which instruction a `//@` annotation sits before, and a
wrongly placed annotation makes a proof fail. The words are trusted: they are what a proof is about.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent           # ilk/
REPO = HERE.parent
LEAN = HERE / "lean"


def cell_name(pkg, col: str, tier: str) -> str:
    """The Lean name of a cell's generated term: package, column and tier in camel case."""
    parts = [Path(pkg).name.removesuffix(".ilk"), col, tier]
    return "".join(w.capitalize() for p in parts for w in re.split(r"[^0-9A-Za-z]+", p) if w)


def cell_file(pkg, col: str, tier: str) -> Path:
    return LEAN / "IlkLean" / "A64" / "Cell" / f"{cell_name(pkg, col, tier)}.lean"


def file_words(path) -> list:
    """The words of a generated cell file (the `words` list `lean_file` writes), read back."""
    body = Path(path).read_text().partition("def words : List (BitVec 32) := [")[2].partition("]")[0]
    return [int(w, 16) for w in re.findall(r"0x[0-9a-f]{8}", body)]


def die(msg: str):
    print(f"a64cell: {msg}", file=sys.stderr)
    sys.exit(2)


# ---------------------------------------------------------------------------------------------------- ELF64 (step 2)

class Elf:
    """The few parts of a little-endian ELF64 file this tool needs: sections, symbols, RELA entries."""

    def __init__(self, path: Path):
        self.path, self.data = path, Path(path).read_bytes()
        d = self.data
        if d[:6] != b"\x7fELF\x02\x01":
            die(f"{path}: not a little-endian ELF64 file")
        self.type, self.machine = struct.unpack_from("<HH", d, 16)
        if self.machine != 183:
            die(f"{path}: not AArch64 (e_machine {self.machine})")
        shoff, = struct.unpack_from("<Q", d, 0x28)
        shentsize, shnum, shstrndx = struct.unpack_from("<HHH", d, 0x3A)
        self.sections = []                  # dicts: name type addr offset size link info entsize
        for i in range(shnum):
            name, typ, _flags, addr, offset, size, link, info, _align, entsize = \
                struct.unpack_from("<IIQQQQIIQQ", d, shoff + i * shentsize)
            self.sections.append(dict(name=name, type=typ, addr=addr, offset=offset, size=size, link=link, info=info,
                                      entsize=entsize))
        strtab = self.sections[shstrndx]
        for s in self.sections:
            s["name"] = self._str(strtab, s["name"])

    def _str(self, strtab: dict, off: int) -> str:
        start = strtab["offset"] + off
        return self.data[start:self.data.index(b"\0", start)].decode()

    def section(self, name: str) -> "dict | None":
        return next((s for s in self.sections if s["name"] == name), None)

    def bytes_of(self, s: dict) -> bytes:
        return self.data[s["offset"]:s["offset"] + s["size"]]

    def symbols(self) -> list:
        """Every symbol of .symtab (or .dynsym when the file is stripped), in table order."""
        tab = next((s for s in self.sections if s["type"] == 2), None) or \
            next((s for s in self.sections if s["type"] == 11), None)
        if tab is None:
            die(f"{self.path}: no symbol table")
        out = []
        for off in range(tab["offset"], tab["offset"] + tab["size"], 24):
            name, _info, _other, shndx, value, size = struct.unpack_from("<IBBHQQ", self.data, off)
            out.append(dict(name=self._str(self.sections[tab["link"]], name), shndx=shndx, value=value, size=size))
        return out

    def marks(self, shndx: int, start: int, size: int) -> list:
        """The ELF mapping symbols ($x code, $d data) inside [start, start + size) of section shndx, as sorted
        (address, "x" or "d"). An assembler writes them and a library keeps them; a stripped file has none."""
        if not hasattr(self, "_marks"):
            self._marks = [(y["shndx"], y["value"], y["name"][1]) for y in self.symbols()
                           if y["name"][:2] in ("$x", "$d") and (len(y["name"]) == 2 or y["name"][2] == ".")]
        return sorted((v, k) for s, v, k in self._marks if s == shndx and start <= v < start + size)

    def cell(self, symbol: str) -> tuple:
        """(the symbol's bytes, its section index, its address or section offset)."""
        syms = [s for s in self.symbols() if s["name"] == symbol and 0 < s["shndx"] < 0xFF00]
        if len(syms) != 1:
            die(f"{self.path}: {len(syms)} defined symbols named {symbol}, need exactly 1")
        y = syms[0]
        sec = self.sections[y["shndx"]]
        rel = y["value"] if self.type == 1 else y["value"] - sec["addr"]     # ET_REL: an offset in the section
        if y["size"] == 0 or y["size"] % 4 or rel < 0 or rel + y["size"] > sec["size"]:
            die(f"{self.path}: {symbol} has size {y['size']} at {rel:#x} of {sec['name']} ({sec['size']} bytes)")
        start = sec["offset"] + rel
        return self.data[start:start + y["size"]], y["shndx"], y["value"]


# ------------------------------------------------------------------------------------------ DWARF line table (step 4)

def line_rows(elf: Elf) -> list:
    """Rows (section index, address, file path, line) of a relocatable object's .debug_line, DWARF 2 to 4."""
    sec = elf.section(".debug_line")
    if sec is None:
        die(f"{elf.path}: no .debug_line")
    d = bytearray(elf.bytes_of(sec))
    addr_sec = {}                           # offset in .debug_line -> section the relocated address is in
    rela = elf.section(".rela.debug_line")
    if rela is not None:
        syms = elf.symbols()
        for off in range(rela["offset"], rela["offset"] + rela["size"], 24):
            r_offset, r_info, r_addend = struct.unpack_from("<QQq", elf.data, off)
            if r_info & 0xFFFFFFFF != 257:  # R_AARCH64_ABS64, the only kind `as` uses here
                die(f"{elf.path}: .rela.debug_line has relocation type {r_info & 0xFFFFFFFF}")
            y = syms[r_info >> 32]
            struct.pack_into("<Q", d, r_offset, y["value"] + r_addend)
            addr_sec[r_offset] = y["shndx"]
    pos, rows = 0, []

    def u(n):
        nonlocal pos
        v = int.from_bytes(d[pos:pos + n], "little")
        pos += n
        return v

    def leb(signed=False):
        nonlocal pos
        v = shift = 0
        while True:
            b = d[pos]
            pos += 1
            v |= (b & 0x7F) << shift
            shift += 7
            if not b & 0x80:
                break
        return v - (1 << shift) if signed and b & 0x40 else v

    def cstr():
        nonlocal pos
        end = d.index(0, pos)
        s = d[pos:end].decode()
        pos = end + 1
        return s

    while pos < len(d):
        unit_end = u(4) + pos
        version = u(2)
        if not 2 <= version <= 4:
            die(f"{elf.path}: DWARF line table version {version} (this tool reads 2 to 4: use as --gdwarf-2)")
        prog_start = u(4) + pos
        min_inst = u(1)
        if version >= 4:
            u(1)                            # maximum_operations_per_instruction
        u(1)                                # default_is_stmt
        line_base = u(1)
        line_base -= 256 if line_base > 127 else 0
        line_range, opcode_base = u(1), u(1)
        lengths = [u(1) for _ in range(opcode_base - 1)]
        dirs = [""]
        while d[pos]:
            dirs.append(cstr())
        pos += 1
        files = [""]
        while d[pos]:
            name = cstr()
            di = leb()
            leb(), leb()
            files.append(name if name.startswith("/") or not dirs[di] else f"{dirs[di]}/{name}")
        pos = prog_start
        address, file, line, section = 0, 1, 1, None
        while pos < unit_end:
            op = u(1)
            if op >= opcode_base:           # special opcode
                adj = op - opcode_base
                address += adj // line_range * min_inst
                line += line_base + adj % line_range
                rows.append((section, address, files[file], line))
            elif op == 0:                   # extended opcode
                n = leb()
                at = pos
                sub = u(1)
                if sub == 1:                # end_sequence
                    address, file, line, section = 0, 1, 1, None
                elif sub == 2:              # set_address
                    section = addr_sec.get(pos)
                    address = u(n - 1)
                pos = at + n
            elif op == 1:                   # copy
                rows.append((section, address, files[file], line))
            elif op == 2:                   # advance_pc
                address += leb() * min_inst
            elif op == 3:                   # advance_line
                line += leb(signed=True)
            elif op == 4:                   # set_file
                file = leb()
            elif op == 8:                   # const_add_pc
                address += (255 - opcode_base) // line_range * min_inst
            elif op == 9:                   # fixed_advance_pc
                address += u(2)
            else:                           # no effect on address, file or line: skip its operands
                for _ in range(lengths[op - 1]):
                    leb()
        pos = unit_end
    return rows


# ------------------------------------------------------------------------------------------------------- the steps

def run(cmd, what: str) -> str:
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        die(f"{what} failed:\n{r.stderr}")
    return r.stdout


def objdump_cell(lib: Path, start: int, size: int) -> list:
    """[(offset, word, text)] of the `size` bytes at address `start`, from objdump. Text: mnemonic, a space, the
    operands; no comment. A branch target `ADDR <name+0xN>` becomes ADDR - start in hex, the offset from the cell's
    start (the name objdump picks may be the cell's or its bound alias)."""
    out = []
    dis = run(["objdump", "-d", f"--start-address={start:#x}", f"--stop-address={start + size:#x}", lib], "objdump")
    for ln in dis.splitlines():
        m = re.match(r"^\s*([0-9a-f]+):\t([0-9a-f]{8}) \t(.*)$", ln)
        if not m:
            continue
        text = m.group(3).split("//")[0]
        text = re.sub(r"\b([0-9a-f]+) <[^>]+>", lambda t: f"{int(t.group(1), 16) - start:#x}", text)
        mnemonic, _, operands = text.strip().partition("\t")
        out.append((int(m.group(1), 16) - start, int(m.group(2), 16), f"{mnemonic} {operands.strip()}".strip()))
    return out


def repo_path(f) -> str:
    """A file's name in the generated files: relative to the repository (the committed files must not name a host)."""
    f = Path(f)
    f = (f if f.is_absolute() else Path.cwd() / f).resolve()
    if REPO not in f.parents:
        die(f"{f} is outside the repository {REPO}")
    return str(f.relative_to(REPO))


def source_lines(ilk, prog, symbol: str, src: Path, cell: bytes, tmp: Path) -> list:
    """Steps 3 and 4 for a .s cell: [(file, line)] of each word of `cell`, from the source assembled alone."""
    # 3. the same source alone, with a line table
    obj = tmp / "cell.o"
    dirs = ilk.tier_dirs(prog, ilk.cpu_chain(prog))
    run(["as", "--gdwarf-2", *[f"-I{d}" for d in dirs], "-o", obj, src], f"as on {src}")
    elf = Elf(obj)
    alone, shndx, start = elf.cell(symbol)
    if alone != cell:
        die(f"{symbol}: assembled alone it has {len(alone)} bytes that differ from the {len(cell)} bytes in "
            f"ilk's library; the line table would not describe the built cell")
    # 4. the line of each word
    rows = sorted((a - start, f, ln) for s, a, f, ln in line_rows(elf) if s == shndx and start <= a < start + len(cell))
    lines = []
    for off in range(0, len(cell), 4):
        at = [(f, ln) for a, f, ln in rows if a <= off]
        if not at:
            die(f"{symbol}: no line-table row at or before offset {off:#x}")
        lines.append((repo_path(at[-1][0]), at[-1][1]))
    return lines


def extract(pkg: str, col: str, tier: str) -> dict:
    sys.path.insert(0, str(HERE))
    import ilk                              # ilk/ilk.py: the build is ilk's own, not a copy of its flags
    prog = ilk.parse(pkg)
    column = next((c for c in prog.columns if c.name == col), None)
    imp = column.impl(tier) if column else None
    if imp is None or imp.kind != "asm":
        die(f"{pkg}: no assembly cell {col}/{tier}")
    symbol, src = f"ilk_{col}__{tier}", imp.files[0]
    sys.path.insert(0, str(HERE / "mc"))
    import mcgate                           # the listing beside the cell (mcgate.listing_path), read by ilk/mc/mclist.py
    lst_path = mcgate.listing_path(imp, col, tier) if tier in mcgate.mclist.TIER_ISA else None
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # 1. ilk's build, with every column bound as far up the CPU chain as it has a cell (the unity source holds
        #    every tier's cells whatever the binding, so the binding does not change this cell's words)
        libs = ilk.write_build(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), tmp / "build")
        # 2. the cell's bytes in that library: the words, for a .s cell and a listing-only cell alike
        cell, _, address = Elf(libs["cpu"]).cell(symbol)
        words = [int.from_bytes(cell[i:i + 4], "little") for i in range(0, len(cell), 4)]
        # the committed listing must hold those words (the listing gate's rule; labels.listing_drift checks the
        # written file against it again later). A listing-only cell's listing is its source.
        lst = None
        if lst_path is not None and lst_path.is_file():
            try:
                lst = mcgate.mclist.read_file(lst_path)
            except mcgate.mclist.ListingError as ex:
                die(str(ex))
            if lst.words != words:
                die(f"{symbol}: the built words are not those of {ilk.rel(prog, lst_path)}; review `ilk list {prog.path}`"
                    f" and accept it before extracting")
        if imp.listing:
            # 3-4. a listing-only cell: its source is the listing, so each word's line is the listing line that spells it
            if lst is None:
                die(f"{symbol}: the listing {ilk.rel(prog, src)} is not readable as this tier's listing")
            lines = [(repo_path(src), n) for n in lst.lines]
        else:
            lines = source_lines(ilk, prog, symbol, src, cell, tmp)
        # 5. objdump's reading of the library's cell
        dis = objdump_cell(libs["cpu"], address, len(cell))
        if [(off, w) for off, w, _ in dis] != [(4 * i, w) for i, w in enumerate(words)]:
            die(f"{symbol}: objdump shows other words than the ELF reader took")
        tools = ilk.toolchain()
        return dict(symbol=symbol, src=ilk.rel(prog, src), pkg=prog.name, col=col, tier=tier, words=words, lines=lines,
                    listing=imp.listing, dis=dis, sha=hashlib.sha256(cell).hexdigest(), cell_hash=ilk.cell_hash(prog, column, tier),
                    tools=f"{tools.get('as')}; {tools.get('gcc')}")


def built_words(prog, cells) -> dict:
    """The machine words of assembly cells as ilk builds them: {(col, tier): (words, kinds)} for each (col, tier) in
    `cells`, one build for all. `kinds` is a string of "x" (code) and "d" (data), from the library's mapping symbols
    (all "x" when it has none). This is what `ilk list` (ilk/mc/mclist.py) writes listings from; the words are step 2
    of `extract`, so they are the ones a proof is about. ELF only (an AArch64 Linux host)."""
    sys.path.insert(0, str(HERE))
    import ilk
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        libs = ilk.write_build(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), Path(tmp) / "build")
        elf = Elf(libs["cpu"])
        for col, tier in cells:
            cell, shndx, start = elf.cell(f"ilk_{col}__{tier}")
            marks = elf.marks(shndx, start, len(cell))
            kinds = "".join(next((k for a, k in reversed(marks) if a <= start + 4 * i), "x") for i in range(len(cell) // 4))
            out[(col, tier)] = ([int.from_bytes(cell[i:i + 4], "little") for i in range(0, len(cell), 4)], kinds)
    return out


LINES_FROM = {   # the comment over `lines`, by where they came from (a .s cell's text is unchanged by listing-only cells)
    False: "-- (file index, line) of each word, from the assembler's DWARF line table. A source line's instruction is the\n"
           "-- first word that carries its line number. Not trusted by any proof: it only places annotations.",
    True: "-- (file index, line) of each word: the listing line that spells it (a listing-only cell is its listing).\n"
          "-- Not trusted by any proof: it only places annotations.",
}


def lean_file(name: str, c: dict) -> str:
    files = sorted({f for f, _ in c["lines"]})
    words = ",\n".join("  " + ", ".join(f"0x{w:08x}" for w in c["words"][i:i + 8]) for i in range(0, len(c["words"]), 8))
    lines = ",\n".join("  " + ", ".join(f"({files.index(f)}, {ln})" for f, ln in c["lines"][i:i + 10])
                       for i in range(0, len(c["lines"]), 10))
    quoted = ", ".join(f'"{f}"' for f in files)
    return f"""-- Generated by ilk/a64cell.py from the library ilk builds. Do not edit: regenerate.
--   cell      {c['pkg']}:{c['col']}/{c['tier']}, symbol {c['symbol']}, source {c['src']}
--   words     {len(c['words'])} ({4 * len(c['words'])} bytes), sha256 {c['sha']}
--   built on  linux-aarch64 with {c['tools']}
--   ilk cell hash at generation: {c['cell_hash']}
namespace IlkLean.A64.Cell.{name}

def symbol : String := "{c['symbol']}"

-- sha256 of the cell's bytes (the words below, little-endian, in order)
def sha256 : String := "{c['sha']}"

-- Word i is at the cell's start + 4 i.
def words : List (BitVec 32) := [
{words}
]

-- The source files that `lines` names, by index.
def files : List String := [{quoted}]

{LINES_FROM[c.get("listing", False)]}
def lines : List (Nat × Nat) := [
{lines}
]

end IlkLean.A64.Cell.{name}
"""


def objdump_file(c: dict) -> str:
    head = f"# objdump -d of {c['symbol']} in ilk's build ({c['tools']}). offset, word, text; targets are cell offsets.\n"
    return head + "".join(f"{off:x}\t{w:08x}\t{text}\n" for off, w, text in c["dis"])


def shown(path: Path) -> str:
    return str(path.relative_to(REPO)) if REPO in path.parents else str(path)


def main(argv) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pkg")
    ap.add_argument("col")
    ap.add_argument("tier")
    ap.add_argument("--check", action="store_true", help="compare with the files on disk; write nothing")
    ap.add_argument("--out", type=Path, help="write (or --check) both files in this folder instead")
    a = ap.parse_args(argv[1:])
    c = extract(a.pkg, a.col, a.tier)
    name = cell_name(a.pkg, a.col, a.tier)
    outs = {cell_file(a.pkg, a.col, a.tier): lean_file(name, c),
            LEAN / "test" / f"{name}.objdump.txt": objdump_file(c)}
    if a.out:
        outs = {a.out.resolve() / p.name: t for p, t in outs.items()}
    bad = 0
    for path, text in outs.items():
        if a.check:
            same = path.is_file() and path.read_text() == text
            print(f"{'same' if same else 'DIFFERENT'}  {shown(path)}")
            bad += not same
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
            print(f"wrote {shown(path)}")
    print(f"{c['symbol']}: {len(c['words'])} words, sha256 {c['sha'][:16]}, {len(set(c['lines']))} source lines")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
