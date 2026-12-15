#!/usr/bin/env python3
"""x64: the x86-64 half of the machine-code listings (<col>.ilk.x64.htm). Stdlib only; Python 3.11+ (tomllib).

mclist.py owns the file: the HTML, notes and annotations, generators, labels, `ilk fmt`, `ilk words` and the errors' shape.
It loads this module for the isa `x64` (mclist.isa), and the class X64 below answers what depends on the machine: what
a line's bytes are, and what line a byte string has. The table is ilk/mc/x64.toml (its format is written at its top);
nothing here is about one instruction. Design: proto/notes/ilk-mc-listing-design.md, section 15.

The convention, written once:

  unit       x86-64 has no fixed word, so a listing's "words" are its lines' byte strings: one unit per body line,
             1 to 15 bytes for an instruction, any number for data. `ilk words` prints one unit per line, in hex.
  kinds      x  an instruction        mov rax, [rdi+8]
             d  bytes                 .byte 0x48, 0x8b, 0x07
             s  text                  .ascii "Hello\\n"      printable ASCII, and \\n \\r \\t \\\\ \\" ; < > & are written
                                                             &lt; &gt; &amp; as in a note, because the file is HTML
  spelling   Intel's, as GNU `objdump -d -M intel` prints it, except that
               - a jump or call target, and what `[rip+...]` names, is a label when it is a line of the listing (its end
                 included); any other target is `.+N` bytes from the instruction's own start, and `[rip+N]` is objdump's;
               - a number is decimal: unsigned for an 8- or 16-bit operand, signed for a wider one, and hex (unsigned,
                 as wide as the operand) once it reaches 16777216 either side of zero. An offset in `[...]` is decimal;
               - `[rbp]` and `[r13]` have no `+0`, `[rdi+rsi]` no `*1`, and nothing follows as a comment;
               - `qword ptr` (byte, word, dword) is lower case and stands only where no register gives the size:
                 `mov rax, [rdi]`, `mov qword ptr [rdi], 5`, `movzx eax, byte ptr [rdi]`;
               - `rep movsb`, `rep stosb`, `movsb`, `stosb`, `lodsb` are written by name (objdump spells out their operands).
  canonical  a line means the bytes GNU `as` makes from it: among the table's rows that read the line the shortest
             encoding, the earlier row when two are as short (so `mov rax, rbx` is 48 89 d8, `add eax, 1000` is 05 …,
             `mov rax, 1` is 48 c7 c0 …, and a jump is 2 bytes when its target is within reach). A jump to a label is
             as short as the whole listing allows: all start short and grow until every one reaches, as `as` does.
             Bytes that are an instruction of the table in any other encoding (a needless REX, the other direction's
             opcode, a wider offset or number than needed, a long jump that could be short) are `.byte`, the whole
             instruction on one line. So are bytes outside the table.
  data       is what its author says it is: a `.byte` or `.ascii` line is never read as an instruction, and no line
             the reader takes as an instruction is written back as data. `units` (bytes with no listing, as from a
             build) takes every byte for code: an instruction where the bytes are canonical, else `.byte`.
  reading    lenient, as for Arm (mclist.py): any spacing and case, hex or decimal or 'c', `qword ptr` where it is not
             needed, `.long`, `.quad`, `.short`, other names for a condition (`jz`), `sal`, `mov` for `movabs`. It
             never guesses: `mov [rdi], 5` has no size, `mov eax, dword [rdi]` means `[rdi+4]` to GNU as and `[rdi]`
             to NASM, `mov rax, msg` is a load to one and an address to the other. Those are errors that say what to write.
  exact      units -> text -> units is the identity, and units(bytes) joined is bytes, for every byte string.
"""
from __future__ import annotations

import re
import tomllib
from pathlib import Path

import mclist
from mclist import Bad, Ctx

HERE = Path(__file__).resolve().parent
NAMES = {64: "rax rcx rdx rbx rsp rbp rsi rdi r8 r9 r10 r11 r12 r13 r14 r15".split(),
         32: "eax ecx edx ebx esp ebp esi edi".split() + [f"r{i}d" for i in range(8, 16)],
         16: "ax cx dx bx sp bp si di".split() + [f"r{i}w" for i in range(8, 16)],
         8: "al cl dl bl spl bpl sil dil".split() + [f"r{i}b" for i in range(8, 16)]}
REGS = {n: (size, i) for size, ns in NAMES.items() for i, n in enumerate(ns)}
PTR = {8: "byte", 16: "word", 32: "dword", 64: "qword"}
BYTES = {v: k // 8 for k, v in PTR.items()}
IMMS = ("ib", "sb", "ub", "iz", "iv")
RELS = {"rel8": 1, "rel32": 4}
TAIL = {"ib": ("ib", "sb", "ub"), "iz": ("iz",), "iv": ("iv",), "cb": ("rel8",), "cd": ("rel32",)}
DECIMAL = 1 << 24                       # a number this far from zero is written in hex
TEXT = {10: "\\n", 13: "\\r", 9: "\\t", 92: "\\\\", 34: '\\"'}
UNTEXT = {"n": 10, "r": 13, "t": 9, "\\": 92, '"': 34}
RAW = 8                                 # bytes on a `.byte` line that `units` makes of bytes outside the table


class Reg:
    __slots__ = ("size", "num")

    def __init__(self, size, num):
        self.size, self.num = size, num


class Imm:
    __slots__ = ("x",)

    def __init__(self, x):
        self.x = x


class Mem:
    """`[base+index*scale+disp]`, or `[rip+disp]` and `[rip+label]` (rip; `to` is the label's name when read from text)."""
    __slots__ = ("size", "base", "index", "scale", "disp", "rip", "to")

    def __init__(self, size=None, base=None, index=None, scale=1, disp=0, rip=False, to=None):
        self.size, self.base, self.index, self.scale, self.disp, self.rip, self.to = size, base, index, scale, disp, rip, to


class To:
    """A target: a label's name, or `off` bytes from the instruction's own start."""
    __slots__ = ("name", "off")

    def __init__(self, name=None, off=0):
        self.name, self.off = name, off


class Name:
    """A word that is neither a register nor a number: a label, where one may stand."""
    __slots__ = ("name",)

    def __init__(self, name):
        self.name = name


def _sext(v, n):
    return v - (1 << n) if v >> (n - 1) else v


def _no(msg, rank, fix=None, soft=False, kind=""):
    """A Bad for operand `rank` of a row. soft: only this row can't hold the operand (another may); kind: for the advice."""
    ex = Bad(msg, fix)
    ex.rank, ex.soft, ex.kind = rank, soft, kind
    return ex


def number(s: str) -> int:
    """A number as an author writes one: decimal, 0x hex, or one character in quotes."""
    s = s.strip()
    if m := re.fullmatch(r"'(.)'", s):
        if not 32 <= ord(m[1]) < 127:
            raise Bad(f"`{s}` is not one ASCII character")
        return ord(m[1])
    if s.startswith("#"):
        raise Bad(f"`{s}`: an x86 number has no `#`", s[1:].strip())
    if re.fullmatch(r"[0-9][0-9a-fA-F]*[hH]", s):
        fix = "0x" + (s[:-1].lstrip("0").lower() or "0")
        raise Bad(f"`{s}`: write hex as `{fix}`", fix)
    return mclist.number(s.replace(" ", ""))


def show(p: int, n: int) -> str:
    """The one way to write the n-bit pattern p."""
    if n <= 16:
        return str(p)
    v = _sext(p, n)
    return str(v) if -DECIMAL < v < DECIMAL else hex(p)


def _split(rest: str) -> list:
    """The operands of a line: split at commas outside `[...]` and outside a quoted character."""
    out, cur, depth, i = [], "", 0, 0
    while i < len(rest):
        ch = rest[i]
        if ch == "'" and rest[i + 2:i + 3] == "'":
            cur += rest[i:i + 3]
            i += 3
            continue
        depth += (ch == "[") - (ch == "]")
        if ch == "," and depth <= 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
        i += 1
    return out + [cur.strip()] if cur.strip() or out else out


class Enc:
    """One table row, compiled."""

    def __init__(self, o: dict):
        self.name, self.cls, self.asm, self.enc = o["name"], o["class"], o["asm"], o["enc"]
        self.also = o.get("also", "").split()
        self.program = o.get("use") == "program"
        self.prefix = int(o["prefix"], 16) if "prefix" in o else None
        self.args = o["args"].split()
        self.d64 = o["sizes"] == "d64"
        self.sizes = [64] if self.d64 else [int(s) for s in o["sizes"].split()]
        self.fixed = self.d64 or self.sizes == [8]          # the size is the row's own: no prefix chooses it
        self.opcode, self.plus, self.digit, self.modrm, tail = [], None, None, False, None
        for t in o["enc"].split():
            if m := re.fullmatch(r"([0-9a-f]{2})(?:\+(r|cc))?", t):
                self.opcode.append(int(m[1], 16))
                self.plus = m[2] or self.plus
            elif m := re.fullmatch(r"/([0-7r])", t):
                self.modrm, self.digit = True, None if m[1] == "r" else int(m[1])
            elif t in TAIL and tail is None:
                tail = t
            else:
                raise ValueError(f"{self.name}: `{t}` in enc is not read")
        self.rm = next((a for a in self.args if a in ("rm", "rr", "m") or re.fullmatch(r"rm(8|16|32)", a)), None)
        self.last = self.args[-1] if self.args and (self.args[-1] in IMMS or self.args[-1] in RELS) else None
        says = [("r" in self.args, self.modrm and self.digit is None), (self.rm is not None, self.modrm), ("o" in self.args, self.plus == "r"),
                ("{cc}" in self.asm, self.plus == "cc"), (self.last in TAIL.get(tail, ()), tail is not None), (self.last is None, tail is None)]
        if any(a != b for a, b in says) or not set(self.args) <= {"r", "o", "a", "cl", "one", "rm", "rr", "m", "rm8", "rm16", "rm32", *IMMS, *RELS}:
            raise ValueError(f"{self.name}: enc `{o['enc']}` and args `{o['args']}` do not describe one another")
        self.keyword = not any(a in ("r", "o", "a") for a in self.args)     # no register gives the size: memory says it

    def opcodes(self):
        """Every byte string this row's opcode can be, with the value of its `+r` or `+cc`."""
        n = {"r": 8, "cc": 16, None: 1}[self.plus]
        return [(bytes(self.opcode[:-1] + [self.opcode[-1] + k]), k) for k in range(n)]


class X64:
    """x64.toml compiled for use: read a line, write a unit, lay a listing out, take bytes apart."""
    name, zero = "x64", b""

    def __init__(self, path: Path):
        d = tomllib.loads(Path(path).read_text(encoding="utf-8"))
        self.path, self.missing, self.instead, self.alias = Path(path), d.get("missing", {}), d.get("instead", {}), d.get("alias", {})
        self.encs = [Enc(o) for o in d["op"]]
        if len({e.name for e in self.encs}) != len(self.encs):
            raise ValueError(f"{path}: duplicate entry names")
        self.cc = [names.split()[0] for names in d["cc"]]
        self.at: dict = {}                      # (prefix, opcode bytes) -> [(row, the value of +r or +cc)]
        self.by_name: dict = {}                 # a name as written -> [(row, condition or None)], in table order
        for e in self.encs:
            for op, k in e.opcodes():
                for other, _ in self.at.setdefault((e.prefix, op), []):
                    if set(e.sizes) & set(other.sizes) and e.fixed == other.fixed and (e.digit == other.digit or None in (e.digit, other.digit)):
                        raise ValueError(f"{path}: {e.name} and {other.name} match the same bytes")
                    if e.modrm != other.modrm or e.fixed != other.fixed:
                        raise ValueError(f"{path}: {e.name} and {other.name} share an opcode and differ in shape")
                self.at[e.prefix, op].append((e, k))
            for asm in [e.asm, *e.also]:
                for k, names in enumerate(d["cc"]) if "{cc}" in asm else [(None, "")]:
                    for cc in names.split() or [""]:
                        self.by_name.setdefault(asm.replace("{cc}", cc), []).append((e, k))
        for a, b in self.alias.items():
            self.by_name[a] = self.by_name[b]
        self.one_size = {n: len({tuple(e.sizes) for e, _ in rows}) == 1 and len(rows[0][0].sizes) == 1 for n, rows in self.by_name.items()}
        self._decoded: dict = {}

    # -------------------------------------------------------------------------------------------- bytes -> text

    def decode(self, buf: bytes, p: int = 0):
        """The instruction at buf[p:], by its structure alone: (row, size, condition, operands, length), or None when
        the table has no such instruction or the bytes end inside it. `operands` is None for a combination the listing
        can't spell (ah, an address with no base register, a register where only memory may stand)."""
        n, i, p66, pf3 = len(buf), p, False, False
        while i < n and i - p < 3 and buf[i] in (0x66, 0xf3):
            p66, pf3 = p66 or buf[i] == 0x66, pf3 or buf[i] == 0xf3
            i += 1
        rex = 0
        if i < n and 0x40 <= buf[i] <= 0x4f:
            rex = buf[i]
            i += 1
        op = buf[i:i + (2 if buf[i:i + 1] == b"\x0f" else 1)]
        rows = self.at.get((0xf3 if pf3 else None, bytes(op)))
        i += len(op)
        if not rows or (rows[0][0].modrm and i >= n):
            return None
        modrm = buf[i] if rows[0][0].modrm else 0
        psize = 64 if rex & 8 else 16 if p66 else 32
        e, low = next(((e, k) for e, k in rows if e.digit in (None, modrm >> 3 & 7) and (e.fixed or psize in e.sizes)), (None, 0))
        if e is None:
            return None
        size = e.sizes[0] if e.fixed else psize
        R, X, B = rex >> 2 & 1, rex >> 1 & 1, rex & 1
        ok, rmop = True, None
        if e.modrm:
            i += 1
            mod, rm = modrm >> 6, modrm & 7
            want = int(e.rm[2:]) if len(e.rm) > 2 else None if e.rm == "m" else size
            if mod == 3:
                rmop = Reg(want, rm | B << 3)
                ok = e.rm != "m"
            else:
                m = rmop = Mem(want)
                ok, dsize = e.rm != "rr", (0, 1, 4)[mod]
                if rm == 4:
                    if i >= n:
                        return None
                    sib, i = buf[i], i + 1
                    m.scale, m.index, m.base = 1 << (sib >> 6), (sib >> 3 & 7) | X << 3, sib & 7 | B << 3
                    if m.index == 4:
                        m.index, ok = None, ok and m.scale == 1
                    if sib & 7 == 5 and mod == 0:
                        ok, dsize = False, 4                # no base register
                elif rm == 5 and mod == 0:
                    m.rip, dsize = True, 4
                else:
                    m.base = rm | B << 3
                if i + dsize > n:
                    return None
                m.disp, i = int.from_bytes(buf[i:i + dsize], "little", signed=True), i + dsize
        isz = {None: 0, "ib": 1, "sb": 1, "ub": 1, "iz": 2 if size == 16 else 4, "iv": size // 8, "rel8": 1, "rel32": 4}[e.last]
        if i + isz > n:
            return None
        raw, i = int.from_bytes(buf[i:i + isz], "little", signed=e.last not in ("ib", "ub", "iv")), i + isz
        ops = []
        for a in e.args:
            if a == "r":
                ops.append(Reg(size, (modrm >> 3 & 7) | R << 3))
            elif a == "o":
                ops.append(Reg(size, low | B << 3))
            elif a == "a":
                ops.append(Reg(size, 0))
            elif a == "cl":
                ops.append(Reg(8, 1))
            elif a == "one":
                ops.append(Imm(1))
            elif a in RELS:
                ops.append(To(off=i - p + raw))
            elif a in IMMS:
                ops.append(Imm(raw & (1 << (8 if a in ("ib", "ub") else size)) - 1))
            else:
                ops.append(rmop)
        if any(isinstance(o, Reg) and o.size == 8 and 4 <= o.num < 8 and not rex for o in ops):
            ok = False                                      # ah, ch, dh, bh
        return e, size, low if e.plus == "cc" else None, ops if ok else None, i - p

    def _unit(self, w: bytes):
        """decode for a whole unit, remembered: a listing is rendered and laid out more than once."""
        d = self._decoded.get(w)
        if d is None and w not in self._decoded:
            if len(self._decoded) > 1 << 16:
                self._decoded.clear()
            d = self._decoded[w] = self.decode(w)
        return d

    def text(self, d, c: Ctx):
        """The line of a decoded instruction, or None when it has none."""
        e, size, cc, ops, length = d
        if ops is None:
            return None
        out = []
        for a, o in zip(e.args, ops):
            if isinstance(o, Reg):
                out.append(NAMES[o.size][o.num])
            elif isinstance(o, To):
                out.append(c.by_offset.get(c.at + o.off) or f".{o.off:+d}")
            elif isinstance(o, Imm):
                out.append(str(o.x) if a in ("ub", "one") else show(o.x, 8 if a == "ib" else size))
            else:
                if o.rip:
                    inner = "rip" + (f"+{c.by_offset[c.at + length + o.disp]}" if c.at + length + o.disp in c.by_offset else f"{o.disp:+d}" if o.disp else "")
                else:
                    inner = NAMES[64][o.base] + (f"+{NAMES[64][o.index]}" + (f"*{o.scale}" if o.scale > 1 else "") if o.index is not None else "") \
                        + (f"{o.disp:+d}" if o.disp else "")
                out.append((f"{PTR[o.size]} ptr " if a != "m" and (a != "rm" or e.keyword) else "") + f"[{inner}]")
        return (e.asm.replace("{cc}", self.cc[cc]) if cc is not None else e.asm) + (" " + ", ".join(out) if out else "")

    def spell(self, w: bytes, c: Ctx):
        """The line of one instruction's bytes, or None: not an instruction of the table, or more bytes than one."""
        d = self._unit(bytes(w))
        return self.text(d, c) if d and d[4] == len(w) else None

    def line(self, w: bytes, k: str, c: Ctx) -> str:
        """A unit's one line."""
        if k == "d":
            return ".byte " + ", ".join(f"0x{b:02x}" for b in w)
        if k == "s":
            t = "".join(TEXT.get(b) or chr(b) for b in w)
            return '.ascii "' + t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") + '"'
        s = self.spell(w, c)
        if s is None:
            raise ValueError(f"{w.hex()} is not an instruction of the table: its unit must be data")
        return s

    def offsets(self, words) -> list:
        """The byte offset of each unit, and of the end."""
        out, at = [], 0
        for w in words:
            out.append(at)
            at += len(w)
        return out + [at]

    def labels(self, words, kinds) -> dict:
        """{offset: L<n>} of the unit boundaries (the end included) that a jump, a call or a `[rip+...]` names."""
        offs = self.offsets(words)
        ends, tg = set(offs), set()
        for w, k, at in zip(words, kinds, offs):
            d = self._unit(w) if k == "x" else None
            for o in d[3] or () if d else ():
                t = at + o.off if isinstance(o, To) else at + d[4] + o.disp if isinstance(o, Mem) and o.rip else None
                if t in ends:
                    tg.add(t)
        return {t: f"L{j + 1}" for j, t in enumerate(sorted(tg))}

    def word_text(self, w: bytes) -> str:
        return w.hex()

    def units(self, buf: bytes):
        """Bytes with no listing -> (units, kinds), every byte taken for code: an instruction where the bytes are the
        canonical ones for their line, a `.byte` line for any other instruction of the table, and up to 8 bytes a line
        for the rest. A jump that is longer than the whole listing needs is `.byte` too: found by reading the result back."""
        words, kinds, raw, p, c = [], [], bytearray(), 0, Ctx()
        buf = bytes(buf)

        def flush():
            if raw:
                words.append(bytes(raw))
                kinds.append("d")
                raw.clear()
        while p < len(buf):
            d = self.decode(buf, p)
            if d is None:
                raw.append(buf[p])
                p += 1
                if len(raw) == RAW:
                    flush()
                continue
            flush()
            w = buf[p:p + d[4]]
            s = self.text(d, c)
            try:
                same = s is not None and self.read(s, c) == w
            except Bad:
                same = False
            words.append(w)
            kinds.append("x" if same else "d")
            p += d[4]
        flush()
        while True:
            offs, lab, c = self.offsets(words), self.labels(words, kinds), Ctx()
            c.by_offset, lines = lab, []
            for w, k, at in zip(words, kinds, offs):
                c.at = at
                lines.append((0, self.line(w, k, c)))
            again = self.assemble(lines, {name: offs.index(t) for t, name in lab.items()})[0]
            long = next((i for i, (a, b) in enumerate(zip(again, words)) if len(a) != len(b)), None)
            if long is None:
                if again != words:
                    raise AssertionError("x64.units: a listing of these bytes does not read back")
                return words, kinds
            kinds[long] = "d"

    # -------------------------------------------------------------------------------------------- text -> bytes

    def operand(self, t: str):
        """One operand's text -> Reg, Imm, Mem, To or Name; or Bad."""
        low = t.lower()
        if low in REGS:
            return Reg(*REGS[low])
        if m := re.fullmatch(r"(?:(byte|word|dword|qword)\s+ptr\s*)?\[(.*)\]", t, re.I | re.S):
            return self._mem(m[2], m[1] and 8 * BYTES[m[1].lower()])
        if m := re.fullmatch(r"(byte|word|dword|qword)\s*(\[.*\])", t, re.I):
            fix = f"{m[1].lower()} ptr {m[2]}"
            raise Bad(f"write `{fix}`: without `ptr`, GNU as reads `{m[1]}` as the number {BYTES[m[1].lower()]}, so it and NASM disagree", fix)
        if "%" in t or t.startswith("$") or "(" in t:
            raise Bad(f"`{t}` is AT&T spelling. Here a register is plain `rax`, a number plain `5`, memory `[rdi+8]`, and the destination comes first")
        if re.fullmatch(r"[xw]([0-9]|[12][0-9]|30|zr)|wsp", low):
            raise Bad(f"`{t}` is an Arm register. x86-64's are rax rcx rdx rbx rsi rdi rbp rsp and r8 to r15 (eax, r8d: their low 32 bits)")
        if low in ("ah", "bh", "ch", "dh"):
            raise Bad(f"`{t}` is not read: shift the value down and use `{low[0]}l`")
        if m := re.fullmatch(r"(offset|short|near|far)\s+(\S+)", t, re.I):
            raise Bad(f"leave out `{m[1]}`" + (": the shortest jump that reaches is chosen" if m[1].lower() != "offset" else ""), m[2])
        if re.fullmatch(r"\.(\s*[-+]\s*\w+)?", t):
            return To(off=mclist.number(t[1:].replace(" ", "") or "0"))
        if re.fullmatch(r"[0-9]+[bf]", low):
            raise Bad(f"`{t}`: numbered labels are not read; name the label, like `loop:` and `jmp loop`")
        if re.match(r"[-+#']|[0-9]", t):
            return Imm(number(t))
        if re.fullmatch(r"[A-Za-z_.$][\w.$]*", t):
            return Name(t)
        raise Bad(f"`{t}` is not a register, a number, `[memory]` or a label" if t else "an operand is missing")

    def _mem(self, inner: str, size):
        if m := re.fullmatch(r"\s*rel\s+(\S+)\s*", inner, re.I):
            raise Bad(f"`[rel {m[1]}]` is NASM's spelling: write `[rip+{m[1]}]`", f"[rip+{m[1]}]")
        body = re.sub(r"\s+", "", inner)
        terms = re.findall(r"[-+]?[^-+]+", body)
        if not terms or "".join(terms) != body:
            raise Bad(f"`[{inner}]` is not an address: write `[rdi]`, `[rdi+8]`, `[rdi+rsi*4]` or `[rip+name]`", "[rdi]")
        m, regs = Mem(size), []
        for t in terms:
            neg, x = t[0] == "-", t.lstrip("+-")
            scaled = re.fullmatch(r"(\w+)\*(\w+)", x)
            if scaled:
                r, k = (scaled[1], scaled[2]) if scaled[1].lower() in REGS else (scaled[2], scaled[1])
                if r.lower() not in REGS or neg or m.index is not None:
                    raise Bad(f"`{x}` in `[{inner}]`: one register may be scaled, as in `[rdi+rsi*4]`")
                if number(k) not in (1, 2, 4, 8):
                    raise Bad(f"`*{k}` is not a scale: a register in an address is taken times 1, 2, 4 or 8")
                m.index, m.scale = self._areg(r, inner), number(k)
                if m.index == 4:
                    raise Bad("rsp can't be the scaled register of an address")
            elif x.lower() == "rip":
                m.rip = True
            elif x.lower() in REGS:
                if neg:
                    raise Bad(f"`-{x}`: a register can't be subtracted in an address")
                regs.append(self._areg(x, inner))
            elif re.match(r"[0-9']", x):
                m.disp += -number(x) if neg else number(x)
            elif re.fullmatch(r"[A-Za-z_.$][\w.$]*", x) and not neg and m.to is None:
                m.to = x
            else:
                raise Bad(f"`{x}` in `[{inner}]` is not a register, a number or a label")
        if m.rip and (regs or m.index is not None):
            raise Bad(f"`[{inner}]`: rip stands alone with a label or a number, as in `[rip+name]`")
        if m.to is not None and not m.rip:
            fix = f"[rip+{m.to}]"
            raise Bad(f"`[{inner}]` would be a fixed address, and a listing has none: write `{fix}`", None if regs or m.index is not None else fix)
        if len(regs) > 2 - (m.index is not None):
            raise Bad(f"`[{inner}]` has too many registers: a base, and one more that may be scaled")
        if regs:
            m.base = regs[0]
        if len(regs) == 2:
            m.index = regs[1]
            if m.index == 4:                    # only rsp can't be the second: the two swap, as in GNU as
                m.base, m.index = m.index, m.base
            if m.index == 4:
                raise Bad(f"`[{inner}]`: rsp twice")
        if m.base is None and not m.rip:
            raise Bad(f"`[{inner}]` has no base register: an address is `[register]`, `[register+number]` or `[register+register*4]`")
        if not -(1 << 31) <= m.disp < 1 << 31:
            raise Bad(f"the offset in `[{inner}]` does not fit in 32 bits")
        return m

    def _areg(self, r, inner):
        size, num = REGS[r.lower()]
        if size != 64:
            raise Bad(f"`{r}` in `[{inner}]`: an address is made of 64-bit registers, like `[{NAMES[64][num]}]`", f"[{NAMES[64][num]}]")
        return num

    def encode(self, e: Enc, cc, ops, texts, c: Ctx) -> bytes:
        """The bytes of row e with these operands, or Bad (with `rank`: the operand at fault)."""
        if len(ops) != len(e.args):
            raise _no("", -1)
        sizes = {}
        for k, (a, o) in enumerate(zip(e.args, ops)):
            if a in ("r", "o", "a", "rm", "rr") and isinstance(o, Reg) or a == "rm" and isinstance(o, Mem) and o.size:
                sizes.setdefault(o.size, k)
        if len(sizes) > 1:
            (s1, k1), (s2, k2) = sorted(sizes.items(), key=lambda t: t[1])[:2]
            raise _no(f"`{texts[k1]}` is {s1} bits and `{texts[k2]}` is {s2}: the operands of `{e.asm}` are one size", k2, kind="mixed")
        if sizes:
            size, k = next(iter(sizes.items()))
            if size not in e.sizes:
                raise _no(f"`{e.asm}` has no {size}-bit form here", k, soft=True, kind="size")
        elif len(e.sizes) == 1 and (self.one_size[e.asm] or not any(isinstance(o, Mem) and a != "m" for a, o in zip(e.args, ops))):
            size = e.sizes[0]
        else:
            k = next(k for k, o in enumerate(ops) if isinstance(o, Mem))
            raise _no(f"`{texts[k]}`: say how many bytes, since no register does: `byte ptr {texts[k]}` (1), `word ptr` (2), `dword ptr` (4) or `qword ptr` (8)", k, kind="nosize")
        rex, rex8, opc, regf, rmop, imm, rel = 8 if size == 64 and not e.fixed else 0, False, list(e.opcode), e.digit or 0, None, b"", None
        if cc is not None:
            opc[-1] += cc
        for k, (a, o) in enumerate(zip(e.args, ops)):
            t = texts[k]
            if isinstance(o, Reg) and o.size == 8 and 4 <= o.num < 8:
                rex8 = True
            if a in ("r", "o", "a", "cl"):
                want = 8 if a == "cl" else size
                if not isinstance(o, Reg):
                    what = "a shift count is a number or `cl`" if a == "cl" else f"`{t}`: this operand of `{e.asm}` is a register"
                    raise _no(what, k, soft=a != "cl" or isinstance(o, Imm), kind="reg")
                if o.size != want or a == "a" and o.num or a == "cl" and o.num != 1:
                    raise _no("a shift count is a number or `cl`" if a == "cl" else f"`{t}` is not {NAMES[want][0]}", k, "cl" if a == "cl" else None, soft=a == "a")
                if a == "r":
                    regf, rex = o.num & 7, rex | o.num >> 3 << 2
                elif a == "o":
                    opc[-1], rex = opc[-1] + (o.num & 7), rex | o.num >> 3
            elif a == "one":
                if not isinstance(o, Imm) or o.x != 1:
                    raise _no("", k, soft=True)
            elif a in IMMS:
                if not isinstance(o, Imm):
                    raise _no(f"`{t}`: this operand of `{e.asm}` is a number", k, soft=True, kind="imm")
                imm = self._imm(a, o.x, size, t, k)
            elif a in RELS:
                if not isinstance(o, (To, Name)):
                    raise _no(f"`{t}`: `{e.asm}` goes to a label", k, soft=True, kind="rel")
                rel = o
            else:
                want = int(a[2:]) if len(a) > 2 else size
                if isinstance(o, Reg):
                    if a == "m":
                        raise _no(f"`{t}`: this operand of `{e.asm}` is memory, like `[{t}]`", k, f"[{NAMES[64][o.num]}]")
                    if o.size != want:
                        raise _no(f"`{t}` is {o.size} bits: this operand of `{e.asm}` is {want}", k, NAMES[want][o.num], soft=True, kind="size")
                elif isinstance(o, Mem):
                    if a == "rr":
                        raise _no(f"`{t}`: `{e.asm}` takes a register here: load the address first", k)
                    if len(a) > 2 and o.size is None:
                        raise _no(f"`{t}`: say how many bytes: `{PTR[want]} ptr {t}`", k, f"{PTR[want]} ptr {t}", soft=True, kind="nosize")
                    if a != "m" and o.size not in (None, want):
                        raise _no(f"`{t}` is {o.size} bits: this operand of `{e.asm}` is {want}", k, soft=True, kind="size")
                else:
                    what = f"`{t}` is a label. Its address is taken with `lea`: `lea rsi, [rip+{t}]`" if isinstance(o, Name) and o.name in c.by_name else \
                        f"`{t}` is not a register, a number or a label of this listing (a listing has no names for numbers: write the number)" \
                        if isinstance(o, Name) else f"`{t}`: this operand of `{e.asm}` is a register or memory"
                    raise _no(what, k, soft=not isinstance(o, Name), kind="name" if isinstance(o, Name) else "rm")
                rmop = o
        pre = bytes(([e.prefix] if e.prefix else []) + ([0x66] if size == 16 and not e.fixed else []))
        tail, fix = b"", None
        if rmop is not None:
            if isinstance(rmop, Reg):
                tail, rex = bytes([0xc0 | regf << 3 | rmop.num & 7]), rex | rmop.num >> 3
            elif rmop.rip:
                tail, fix = bytes([regf << 3 | 5]), rmop
            else:
                b, x, d = rmop.base, rmop.index, rmop.disp
                mod = 0 if d == 0 and b & 7 != 5 else 1 if -128 <= d < 128 else 2
                rex |= b >> 3 | (x or 0) >> 3 << 1
                if x is None and b & 7 != 4:
                    tail = bytes([mod << 6 | regf << 3 | b & 7])
                else:
                    tail = bytes([mod << 6 | regf << 3 | 4, (rmop.scale.bit_length() - 1) << 6 | (4 if x is None else x & 7) << 3 | b & 7])
                tail += d.to_bytes((0, 1, 4)[mod], "little", signed=True)
        head = pre + (bytes([0x40 | rex]) if rex or rex8 else b"") + bytes(opc) + tail
        total = len(head) + (4 if fix else 0) + len(imm) + RELS.get(e.last, 0)
        if fix:
            d = fix.disp
            if fix.to is not None:
                c.used = True
                if fix.to not in c.by_name:
                    raise _no(self._nolabel(fix.to, c), len(ops), kind="label")
                d += c.by_name[fix.to] - (c.at + total)
            if not -(1 << 31) <= d < 1 << 31:
                raise _no(f"`{fix.to or d}` is too far away", len(ops))
            head += d.to_bytes(4, "little", signed=True)
        if rel is None:
            return head + imm
        k = len(ops) - 1
        if rel.name is not None:
            c.used = True
            if rel.name not in c.by_name:
                near = self._nolabel(rel.name, c)
                raise _no(near, k, kind="label")
            off = c.by_name[rel.name] - c.at
        else:
            off = rel.off
        n = 8 * RELS[e.last]
        if not -(1 << n - 1) <= off - total < 1 << n - 1 or n == 8 and c.wide:
            raise _no(f"`{texts[k]}` is too far away", k, soft=n == 8)
        return head + (off - total).to_bytes(n // 8, "little", signed=True)

    def _nolabel(self, name, c):
        if re.fullmatch(r"[-+]?[0-9]\w*", name):
            return f"`{name}`: assemblers disagree on a bare number here (an address or a distance); use a label, or `.+8` for 8 bytes on"
        near = [x for x in c.by_name if x.lower() == name.lower()] or mclist._difflib().get_close_matches(name, c.by_name, 1, 0.8)
        return f"no line `{name}:` in this listing: add it where the jump should land" + (f" (labels now: {', '.join(list(c.by_name)[:8])})" if c.by_name else "") \
            + (f". Nearest: `{near[0]}`" if near else "")

    def _imm(self, a, x, size, t, k) -> bytes:
        n = 8 if a in ("ib", "ub") else size
        if a == "ub":
            if not 0 <= x < 256:
                raise _no(f"`{t}` is not in 0..255", k)
            return bytes([x])
        if not -(1 << n - 1) <= x < 1 << n:
            raise _no(f"`{t}` does not fit in {n} bits", k, soft=a == "sb" or size < 64)
        v = _sext(x & (1 << n) - 1, n)
        if a == "sb":
            if not -128 <= v < 128:
                raise _no("", k, soft=True)
            return bytes([v & 255])
        if a == "iz" and n == 64:
            if not -(1 << 31) <= v < 1 << 31:
                raise _no(f"`{t}` does not fit: a number in a 64-bit instruction is 32 bits, sign-extended. Put it in a register first, with `mov`", k, kind="wide")
            n = 32
        return (v & (1 << n) - 1).to_bytes(n // 8, "little")

    def _parse(self, line: str):
        """(name, [operand text]) of an instruction line."""
        m = re.match(r"\s*((?:rep\s+)?[A-Za-z_.][\w.]*)\s*(.*?)\s*$", line, re.S)
        if not m:
            raise Bad(f"`{line.strip()}` is not an instruction")
        return re.sub(r"\s+", " ", m[1].lower()), _split(m[2])

    def _tries(self, line: str, c: Ctx):
        """Every row that the line's name has, against the line: (bytes or None, [(Bad, row)], name, operand texts, operands)."""
        name, texts = self._parse(line)
        rows = self.by_name.get(name)
        if rows is None:
            return None, None, name, texts, None
        ops = [self.operand(t) for t in texts]
        best, fails = None, []
        for e, cc in rows:
            try:
                b = self.encode(e, cc, ops, texts, c)
            except Bad as ex:
                fails.append((ex, e))
                continue
            if best is None or len(b) < len(best):
                best = b
        return best, fails, name, texts, ops

    def read(self, line: str, c: Ctx) -> bytes:
        """One instruction line -> its bytes, or Bad that says what to write."""
        try:
            best, fails, name, texts, ops = self._tries(line, c)
        except Bad as ex:
            raise Bad(self._explain(line, c, ex)) from None
        if best is None:
            raise Bad(self._explain(line, c, None, fails, name, texts, ops))
        return best

    def _canon(self, line, c):
        """The canonical line of a line that reads, or None."""
        try:
            b = self._tries(line, c)[0]
        except Bad:
            return None
        return b and self.spell(b, Ctx(c.at, c.by_name, {v: k for k, v in reversed(c.by_name.items())}))

    def _near(self, lines, c, n=3):
        got = list(dict.fromkeys(y for x in lines if x and (y := self._canon(x, c))))[:n]
        return "Nearest: " + " or ".join(f"`{y}`" for y in got) if got else ""

    def _example(self, name, c, texts=()):
        """A line of this name that reads, with the author's operands where they fit."""
        regs = iter("rax rbx rcx rdx".split())
        for e, _ in self.by_name.get(name, ()):
            ops = []
            for k, a in enumerate(e.args):
                have = texts[k] if k < len(texts) else ""
                kind = "reg" if a in ("r", "o", "rm", "rr") or a[:2] == "rm" else "mem" if a == "m" else "imm" if a in IMMS or a == "one" else a
                ok = have and (kind == "reg" and have.lower() in REGS or kind == "mem" and have.startswith("[") or kind == "imm" and re.match(r"-?[0-9]", have))
                ops.append(have if ok else {"reg": next(regs, "rsi"), "mem": "[rdi]", "imm": "1", "a": "rax", "cl": "cl"}.get(kind, next(iter(c.by_name), ".+0")))
            if y := self._canon(f"{name} {', '.join(ops)}".strip(), c):
                return y
        return None

    def _explain(self, line, c, ex=None, fails=None, name=None, texts=None, ops=None) -> str:
        """Why a line does not read, and the nearest lines that do."""
        s = line.strip()
        join = lambda *parts: ". ".join(p.rstrip(".") for p in parts if p)      # noqa: E731
        plain = re.sub(r"'.'", "0", s)
        if "%" in plain or re.search(r"(^|[\s,])\$", plain) or re.search(r"[\w,\s]\(", plain):
            return join("this is AT&T spelling (`%`, `$`, source first). Listings use Intel spelling: the destination first, registers and numbers plain, memory as `[rdi+8]`",
                        self._near([self._att(plain)] + [self._att(plain, k) for k in (1, 0)], c, 1))
        try:
            name, texts = self._parse(s)
        except Bad as bad:
            return str(bad)
        rest = s[re.match(r"\s*(?:rep\s+)?[\w.]+", s, re.I).end():]
        reads = lambda x: self._canon(x, c)         # noqa: E731
        # slips of the line as a whole
        if rest.lstrip().startswith(",") and (y := reads(name + " " + rest.lstrip()[1:])):
            return f"no comma after the instruction's name: `{y}`"
        if s.endswith(",") and (y := reads(s.rstrip(" ,"))):
            return f"no comma at the end: `{y}`"
        for k in reversed([m.start() for m in re.finditer(r"\s+", s)]):
            tail = s[k:].strip()
            if re.match(r"[#(<>=*!-]*\s*[A-Za-z]", tail) and tail.split()[0].lower().strip(",") not in REGS and "ptr" not in tail.lower()[:10] \
                    and (y := reads(s[:k].rstrip(" ,"))):
                return f"`{tail}` is not part of the instruction. A comment starts with `//`: `{y}  // {tail.lstrip('#(<>=*!- ')}`"
        if name not in self.by_name:
            hint = self.missing.get(name, "")
            if re.match(r"\w+\s+equ\b|\w+\s*=[^=]", s, re.I):
                return "a listing has no names for numbers: write the number where it is used"
            if name in self.instead:
                y = reads(self.instead[name] + rest)
                return f"no instruction `{name}` on x86-64: write `{y or self.instead[name]}`" + ("" if y else " and its operands")
            if not hint and name[-1:] in "bwlq" and name[:-1] in self.by_name:
                return join(f"`{name}` is AT&T's name: write `{name[:-1]}`; the operands give the size", self._near([name[:-1] + rest], c, 1))
            if not hint and re.fullmatch(r"\w+:?", s) is None and re.match(r"\w+\s+(db|dw|dd|dq|equ)\b", s, re.I):
                return join(f"`{s.split()[0]}` needs a colon to be a label", self.missing.get(s.split()[1].lower(), ""))
            near = mclist._difflib().get_close_matches(name, [*self.by_name, *self.missing], 3, 0.5)
            return join(f"no instruction `{s.split()[0]}` in the table", hint or (f"Nearest: {', '.join(f'`{x}`' for x in near)}" if near
                        else "If the instruction is right, write its bytes as `.byte 0x…`"))
        if ex is not None:                                  # an operand that is no operand at all
            k = next((k for k, t in enumerate(texts) if self._bad(t) is not None), None)
            fixed = k is not None and ex.fix and f"{name} " + ", ".join(ex.fix if j == k else t for j, t in enumerate(texts))
            if k is None and len(texts) == 1 and " " in texts[0] and "[" not in texts[0]:
                return join("put a comma between operands", self._near([f"{name} " + ", ".join(texts[0].split())], c, 1))
            return join(str(ex), self._near([fixed], c, 1))
        want = sorted({len(e.args) for _, e in fails})
        mems = [k for k, o in enumerate(ops) if isinstance(o, Mem)]
        imms = [k for k, o in enumerate(ops) if isinstance(o, Imm)]
        if len(ops) not in want:
            if len(ops) == 3 and want == [2] and name in ("add", "sub", "and", "or", "xor"):
                two = [reads(f"mov {texts[0]}, {texts[1]}"), reads(f"{name} {texts[0]}, {texts[2]}")]
                lea = name == "add" and reads(f"lea {texts[0]}, [{texts[1]}+{texts[2]}]")
                return join(f"`{name}` has two operands, and the first is also where the result goes (`{name} rax, rbx`: rax = rax {name} rbx)",
                            all(two) and f"Use two lines: `{two[0]}`, then `{two[1]}`", lea and f"Or one: `{lea}`")
            if len(ops) == 2 and want == [1]:
                what = "it divides rdx:rax by its operand; the quotient goes to rax and the remainder to rdx" if "div" in name else \
                    "it multiplies rax by its operand; the product goes to rdx:rax" if name == "mul" else ""
                return join(f"`{name}` has one operand" + (": " + what if what else ""), self._near([f"{name} {texts[-1 if what else 0]}"], c, 1))
            if len(ops) == 1 and " " in texts[0] and "[" not in texts[0]:
                return join("put a comma between operands", self._near([f"{name} " + ", ".join(texts[0].split())], c, 1))
            n = " or ".join(map(str, want))
            return join(f"`{name}` has {n} operand{'s' if want != [1] else ''}, not {len(ops)}", (y := self._example(name, c, texts)) and f"Nearest: `{y}`")
        if len(mems) > 1:
            return join("only one operand of an instruction can be memory: load the other into a register first",
                        self._near([f"mov rax, {texts[mems[1]]}"], c, 1) and f"Use two lines: `{reads(f'mov rax, {texts[mems[1]]}')}`, then `{name} {texts[mems[0]]}, rax`")
        if imms and imms[0] == 0 and len(ops) == 2 and (y := reads(f"{name} {texts[1]}, {texts[0]}")):
            return f"the number goes last: `{y}`"
        ex, e = max(fails, key=lambda t: (t[0].rank, not t[0].soft))
        hard = [x for x, _ in fails if x.rank == ex.rank and not x.soft]
        ex = hard[0] if hard else ex
        k, lines = ex.rank, []
        swap = lambda j, t: f"{name} " + ", ".join(t if i == j else x for i, x in enumerate(texts))    # noqa: E731
        if ex.kind == "mixed":
            regs = [j for j, o in enumerate(ops) if isinstance(o, Reg)]
            for size in dict.fromkeys(ops[j].size for j in regs):
                lines.append(f"{name} " + ", ".join(NAMES[size][o.num] if isinstance(o, Reg) else t for o, t in zip(ops, texts)))
            if name in ("mov", "movzx") and len(regs) == 2 and (ops[0].size, ops[1].size) == (64, 32):
                y = reads(f"mov {NAMES[32][ops[0].num]}, {texts[1]}")
                return join(str(ex), f"Writing a 32-bit register clears the upper half of the 64-bit one, so this is `{y}`")
            return join(str(ex) + f" ({NAMES[32][0]} is the low half of {NAMES[64][0]})", self._near(lines, c, 2))
        if ex.kind == "nosize":
            mem = texts[k]
            return join(str(ex), self._near([swap(k, f"{w} ptr {mem}") for w in ("qword", "dword", "byte", "word")], c, 3))
        if ex.kind in ("size", "reg", "rm", "imm", "rel") and all(x.soft for x, _ in fails):
            sizes = sorted({s for _, e in fails for s in e.sizes})
            o = ops[k] if 0 <= k < len(ops) else None
            if isinstance(o, Reg) and o.size not in sizes:
                msg = f"`{texts[k]}` is {o.size} bits: `{name}` takes {' or '.join(map(str, sizes))}-bit operands here"
                return join(msg, self._near([swap(k, NAMES[z][o.num]) for z in reversed(sizes)], c, 1))
            msg = str(ex) if ex.kind != "size" and str(ex) else "these operands don't go together"
            return join(msg, (y := self._example(name, c, texts)) and f"Nearest: `{y}`")
        if ex.kind == "name" and isinstance(ops[0], Reg) and ops[k].name in c.by_name:
            lines.append(f"lea {NAMES[64][ops[0].num]}, [rip+{texts[k]}]")
        if ex.fix:
            lines.append(swap(k, ex.fix))
        if ex.kind == "wide" and isinstance(ops[0], Reg):
            spare = next(r for r in ("r11", "r10", "rax") if r != NAMES[64][ops[0].num])
            return join(str(ex), f"Use two lines: `{reads(f'mov {spare}, {texts[k]}')}`, then `{name} {texts[0]}, {spare}`")
        msg = str(ex) or "these operands don't go together"
        return join(msg, self._near(lines, c, 1) or (not str(ex) and (y := self._example(name, c, texts)) and f"Nearest: `{y}`") or "")

    def _bad(self, t):
        try:
            self.operand(t)
        except Bad as ex:
            return ex
        return None

    def _att(self, s, drop=None) -> str:
        """An AT&T line as an Intel one, roughly: for the advice only. drop: 1 takes a size letter off the name, 0 keeps it."""
        m = re.match(r"\s*(\w+)\s*(.*)", s)
        name, rest = m[1].lower(), m[2]
        ops, cur, depth = [], "", 0
        for ch in rest:
            depth += (ch == "(") - (ch == ")")
            if ch == "," and not depth:
                ops.append(cur)
                cur = ""
            else:
                cur += ch
        ops = [o.strip() for o in ops + [cur] if o.strip()]
        size = {"b": "byte", "w": "word", "l": "dword", "q": "qword"}.get(name[-1]) if drop != 0 and name not in self.by_name else None
        if size and (drop == 1 or name[:-1] in self.by_name):
            name = name[:-1]
        out = []
        for o in reversed(ops):
            o = o.replace("%", "")
            if o.startswith("$"):
                out.append(o[1:])
            elif m := re.fullmatch(r"(-?\w*)\((\w*)(?:,(\w+)(?:,(\w+))?)?\)", o.replace(" ", "")):
                inner = "+".join(x for x in (m[2], m[3] and m[3] + (f"*{m[4]}" if m[4] else "")) if x) + (("+" if m[1][:1] != "-" else "") + m[1] if m[1] else "")
                regs = any(x.replace("%", "").strip() in REGS for x in ops)
                out.append(("" if regs or not size else size + " ptr ") + f"[{inner}]")
            else:
                out.append(o)
        return f"{name} {', '.join(out)}".strip()

    # -------------------------------------------------------------------------------------------- a listing

    def data(self, line: str):
        """A directive line -> (bytes, kind), or Bad. None when the line is no directive."""
        m = re.match(r"\.([A-Za-z_]\w*)\s*(.*)", line, re.S)
        if not m or re.fullmatch(r"\.\s*[-+]?\s*\w*", line.strip()) and not m[2]:
            return None
        d, a = m[1].lower(), m[2].strip()
        if d in ("ascii", "asciz", "string"):
            t = re.fullmatch(r'"(.*)"', a, re.S)
            if not t:
                raise Bad(f'`.{d}` takes one string in double quotes: `.ascii "Hello\\n"`')
            raw = re.sub(r"&(lt|gt|amp);", lambda x: {"lt": "<", "gt": ">", "amp": "&"}[x[1]], t[1])
            if odd := re.search(r"&#?\w+;", raw):
                raise Bad(f"`{odd[0]}` in a string: only `&lt;`, `&gt;` and `&amp;` stand for a character here; write `&amp;` for a plain `&`")
            out, i = bytearray(), 0
            while i < len(raw):
                ch = raw[i]
                if ch == "\\":
                    esc = raw[i + 1:i + 2]
                    if esc not in UNTEXT:
                        raise Bad(f"`\\{esc}` in a string: only \\n \\r \\t \\\\ and \\\" are read. End the string there and put the byte on a line of its own, like `.byte 0`")
                    out.append(UNTEXT[esc])
                    i += 2
                    continue
                if ch == '"':
                    raise Bad('a `"` inside the string is written `\\"`')
                if not 32 <= ord(ch) < 127:
                    raise Bad(f"`{ch}` is not printable ASCII: put its bytes on a line of their own: `.byte " + ", ".join(f"0x{b:02x}" for b in ch.encode()) + "`")
                out.append(ord(ch))
                i += 1
            if not out:
                raise Bad("an empty string is no bytes: delete this line")
            if d != "ascii":
                raise Bad(f'`.{d}` adds a zero byte that the line does not show: write `.ascii "{t[1]}"` and, on the next line, `.byte 0`')
            return bytes(out), "s"
        size = {"byte": 1, "short": 2, "hword": 2, "2byte": 2, "long": 4, "int": 4, "4byte": 4, "quad": 8, "8byte": 8}.get(d)
        if d == "word":
            raise Bad("`.word` is 2 bytes to an x86 assembler and 4 in the Arm listings: write `.short` for 2 or `.long` for 4")
        if d == "float" or d == "single" or d == "double":
            raise Bad(f"`.{d}` is not read in an x86-64 listing: write the bytes, as `.long 0x…`")
        if d in ("align", "p2align", "balign"):
            raise Bad(f"`.{d}` is not read: write the padding as `.byte 0` lines")
        if size is None:
            raise Bad(f"`.{d}` is not read. A listing holds only instructions, labels and data (`.byte 0x48, 0x69`, `.ascii \"Hi\"`): delete this line")
        vals = _split(a)
        if not vals or "" in vals:
            raise Bad(f"`.{d}` needs a value, like `.{d} 0`")
        out = bytearray()
        for v in vals:
            if not re.match(r"[-+#']|[0-9]", v):
                raise Bad(f"`{v}` is not a number: data is numbers, or text as `.ascii \"…\"`")
            x = number(v)
            if not -(1 << 8 * size - 1) <= x < 1 << 8 * size:
                raise Bad(f"`{v}` does not fit in {size} byte{'s' if size > 1 else ''}")
            out += (x & (1 << 8 * size) - 1).to_bytes(size, "little")
        return bytes(out), "d"

    def _first(self, s, c):
        """One body line -> (bytes, kind), or Bad."""
        mclist.plain_line(s)
        return self.data(s) or (self.read(s, c), "x")

    def assemble(self, lines, labs):
        """[(file line, text)] and {label: the index of the unit it stands before} -> (units, kinds, [(file line, error)]).
        Every jump starts short and grows until it reaches its label; a jump that grew stays long, so this ends."""
        n = len(lines)
        words, kinds, errs, uses, wide = [b""] * n, ["x"] * n, {}, [], [False] * n
        c = Ctx(by_name=dict.fromkeys(labs, 0))
        for i, (_, s) in enumerate(lines):
            c.used = False
            try:
                words[i], kinds[i] = self._first(s, c)
            except Bad as ex:
                errs[i] = str(ex)
            if c.used:
                uses.append(i)
        for _ in range(len(uses) + 2):
            offs, moved = self.offsets(words), False
            c = Ctx(by_name={k: offs[i] for k, i in labs.items()})
            c.by_offset = {a: k for k, a in reversed(c.by_name.items())}
            for i in uses:
                c.at, c.wide = offs[i], wide[i]
                try:
                    b = self.read(lines[i][1], c)
                    errs.pop(i, None)
                except Bad as ex:
                    b, errs[i] = b"", str(ex)
                if len(b) != len(words[i]):
                    moved, wide[i] = True, wide[i] or len(b) > len(words[i]) > 0
                words[i] = b
            if not moved:
                break
        return words, kinds, [(lines[i][0], m) for i, m in sorted(errs.items())]

    def program_lines(self, lst) -> list:
        ds = [(n, self._unit(w)) for w, k, n in zip(lst.words, lst.kinds, lst.lines or [0] * len(lst.words)) if k == "x"]
        return [(n, d[0].name) for n, d in ds if d and d[0].program]

    def model_note(self, lst) -> str:
        return "can be tested, not proved: there is no Lean model of x86-64 yet"

    def lint(self, lst) -> list:
        """[(file line, remark)]: what a listing that reads surely does, and its author surely didn't mean."""
        out, n = [], len(lst.words)
        for i, (w, k) in enumerate(zip(lst.words, lst.kinds)):
            d = self._unit(w) if k == "x" else None
            if d and (i + 1 == n or lst.kinds[i + 1] != "x") and d[0].name not in ("ret", "jmp", "jmp.s", "jmp.r", "syscall", "ud2"):
                out.append((lst.lines[i], "the code runs on past this line: end it with `ret`, or with a jump"))
        return out


def Isa(path):
    return X64(path)
