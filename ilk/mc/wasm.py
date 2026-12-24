#!/usr/bin/env python3
"""wasm: the WebAssembly half of the machine-code listings (<name>.ilk.wasm.htm). Stdlib only; Python 3.11+ (tomllib).

mclist.py owns the file: the fixed header, <ilk-mc>, notes and annotations, `ilk fmt`, `ilk words`, the errors' shape. For
the isa `wasm` it calls render_body and read_body here. The instruction table is ilk/mc/wasm.toml; nothing here is about
one instruction. Design: proto/notes/ilk-mc-listing-design.md, section 15.

The convention, written once:

  scope      a listing is a whole module: the bytes an engine is given. WebAssembly has no free-standing function: a
             body's meaning depends on the module's types, imports, locals and tables, and engines take modules.
  body       the module in the WebAssembly text format (WAT), as `wasm-tools print` (1.264.0) prints it, one field or one
             instruction per line, indented two spaces per level, with these differences:
               - no comments: not `(;3;)` after a definition, not `;; label = @1`, not `(;=1;)` after a number. They are
                 derived, and an index comment on every later line would change when one definition is inserted;
               - a block that a branch names is labelled `$L<n>`, numbered from 1 in each function in the order the
                 blocks open, and branches name it: `block $L1`, `br_if $L1`. A branch to the function's body has no
                 label to name, so it is the depth, as in the binary;
               - a float is the shortest decimal that reads back as the same bits (`f32.const 1.5`), else `inf`, `nan`,
                 `nan:0x…`; integers are signed decimal;
               - a `v128.const` is four numbers, `f32x4 1.6 1.6 1.6 1.0`, when the next instruction takes it as four numbers
                 (class vfp in wasm.toml), else `i32x4` and four hex words. The bytes don't say what a vector means; the
                 instruction that takes it does. Reason: `0x3fcccccd` told nobody it was 1.6 (2026-12-24);
               - in a string, bytes outside printable ASCII, and `"`, `\\`, `<`, `>`, `&`, are `\\hh`: a body line then never
                 holds HTML markup. A long string is split, one string per line: a piece ends after a byte 0a, or
                 before the byte that would take its text past 80 characters;
               - a custom section is `(@custom "NAME" (after SECTION) "…")` at the place it has in the binary: `before
                 first` when it comes first, `before code` right after a data count section (no tool has a name for
                 that place), else after the last section before it. The `name` section is one of them: names are not
                 turned into `$ids`;
               - `call_indirect (type 2)` without the type's params and results (wasm-tools prints none there).
  words      a unit is a line that owns bytes: a field (its entry in its section), a function's `(func` line (its type index
             in the function section), its `(local …)` line (the local declarations) and each instruction (its opcode and
             immediates). `ilk words` prints the module's bytes in order, one span per line, with its kind:
             h header, s section frame (id, size, count), f field, l locals, x instruction, c custom section's bytes.
  canonical  a line means the bytes `wasm-tools parse` makes from it. Locals are one `(local …)` line, in maximal runs of
             one type. Bytes that read as the same line but are not those, such as a padded LEB128 (`10 84 80 80 80 00`
             for `call 4`) or locals split into runs of one, are kept exactly: the line ends with `(@bytes "…")`, the
             unit's own bytes (after the closing paren of `(local …)`, so that WABT reads the line too). The reader
             checks that they read as the line. Tools that do not know the annotation ignore it, so for them the line
             is the canonical bytes.
  framing    the bytes no line owns (the header, section ids and sizes, vector counts, body sizes) must be canonical, and a
             module whose framing is not, such as a relocatable object with padded section sizes, is refused with the
             offset. A data count section that no `memory.init` or `data.drop` needs (wasm-tools leaves it out) is the line
             `(@datacount)` at its place.
  unread     a function body the table can't read to the end (an opcode outside wasm.toml, a broken block structure) is
             read up to that instruction, and its remaining bytes are one line `(@raw "…")`. A field outside the subset
             (a GC type, a table with an initializer, an element segment of expressions) refuses the module.
  reading    lenient: any indentation and spacing, folded instructions `(i32.add (local.get 0) (i32.const 1))`, `$names`
             for everything, inline `(export …)` and `(import …)`, a type use by its params and results, `;;` comments
             (they become notes), wasm-tools' and WABT's own output with their comments. It never guesses: `//` is
             refused (it is no WAT comment), and so is a name that two definitions share.
  exact      render(bytes) -> text -> read -> bytes is the identity for every module in the subset.
"""
from __future__ import annotations

import functools
import math
import re
import struct
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAL = {0x7F: "i32", 0x7E: "i64", 0x7D: "f32", 0x7C: "f64", 0x7B: "v128", 0x70: "funcref", 0x6F: "externref"}
VALB = {v: k for k, v in VAL.items()}
NUM = {"i32", "i64", "f32", "f64"}
SEC = {0: "custom", 1: "type", 2: "import", 3: "func", 4: "table", 5: "memory", 6: "global", 7: "export", 8: "start",
       9: "elem", 10: "code", 11: "data", 12: "datacount"}
SECB = {v: k for k, v in SEC.items()}
ORDER = [1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 10, 11]        # the binary order of the sections that are not custom
KIND = {0: "func", 1: "table", 2: "memory", 3: "global"}
KINDB = {v: k for k, v in KIND.items()}
HT = {0x70: "func", 0x6F: "extern"}
NATURAL = {"m0": 0, "m1": 1, "m2": 2, "m3": 3, "m4": 4}
PREFIXES = (0xFC, 0xFD)                  # a prefixed opcode is the prefix and an unsigned LEB128 sub-opcode below 0x100
CHUNK = 80
MAGIC = b"\0asm\1\0\0\0"


class Bad(ValueError):
    """Bytes or text outside the subset. `at`: a byte offset (decoding) or a file line (reading)."""

    def __init__(self, msg, at=None):
        super().__init__(msg)
        self.at = at


# ------------------------------------------------------------------------------------------------ the table

class Op:
    __slots__ = ("code", "name", "imm", "cls")

    def __init__(self, code, name, imm, cls):
        self.code, self.name, self.imm, self.cls = code, name, imm, cls

    def prefix(self) -> bytes:
        return bytes([self.code]) if self.code < 0x100 else bytes([self.code >> 8]) + uleb(self.code & 0xFF)


@functools.cache
def table():
    """(by code, by name, the TOML). A code is the byte, or prefix << 8 | sub-opcode (0xfc0a, 0xfd23)."""
    d = tomllib.loads((HERE / "wasm.toml").read_text(encoding="utf-8"))
    by_code, by_name = {}, {}
    for row in d["ops"].strip().splitlines():
        code, name, imm, cls = row.split()
        c = int(code, 16)
        if imm not in d["imm"] or c in by_code or name in by_name and imm != "sel":
            raise SystemExit(f"wasm.toml: bad row `{row}`")
        op = Op(c, name, imm, cls)
        by_code[c] = op
        by_name.setdefault(name, []).append(op)
    return by_code, by_name, d


# ------------------------------------------------------------------------------------------------ LEB128

def uleb(v: int) -> bytes:
    out = bytearray()
    while True:
        b, v = v & 0x7F, v >> 7
        out.append(b | (0x80 if v else 0))
        if not v:
            return bytes(out)


def sleb(v: int) -> bytes:
    out = bytearray()
    while True:
        b, v = v & 0x7F, v >> 7
        done = (v == 0 and not b & 0x40) or (v == -1 and b & 0x40)
        out.append(b | (0 if done else 0x80))
        if done:
            return bytes(out)


class R:
    """A reader over b[pos:end]. Every read checks what the specification requires of the bytes (5.2.2)."""

    def __init__(self, b: bytes, pos: int = 0, end: "int | None" = None):
        self.b, self.p, self.end = b, pos, len(b) if end is None else end

    def byte(self) -> int:
        if self.p >= self.end:
            raise Bad("unexpected end", self.p)
        self.p += 1
        return self.b[self.p - 1]

    def take(self, n: int) -> bytes:
        if self.p + n > self.end:
            raise Bad("unexpected end", self.p)
        self.p += n
        return self.b[self.p - n:self.p]

    def u(self, bits: int = 32) -> int:
        at, r, s = self.p, 0, 0
        for i in range(-(-bits // 7)):
            x = self.byte()
            r |= (x & 0x7F) << s
            s += 7
            if not x & 0x80:
                if r >> bits:
                    raise Bad(f"an unsigned LEB128 over {bits} bits", at)
                return r
        raise Bad(f"an unsigned LEB128 longer than {-(-bits // 7)} bytes", at)

    def s(self, bits: int) -> int:
        at, r, s = self.p, 0, 0
        for i in range(-(-bits // 7)):
            x = self.byte()
            r |= (x & 0x7F) << s
            s += 7
            if not x & 0x80:
                if x & 0x40:
                    r -= 1 << s
                if not -(1 << (bits - 1)) <= r < 1 << (bits - 1):
                    raise Bad(f"a signed LEB128 over {bits} bits", at)
                return r
        raise Bad(f"a signed LEB128 longer than {-(-bits // 7)} bytes", at)

    def name(self) -> bytes:
        at = self.p
        b = self.take(self.u())
        try:
            b.decode("utf-8")
        except UnicodeDecodeError:
            raise Bad("a name that is not UTF-8 (malformed, 5.2.4)", at) from None
        return b


# ------------------------------------------------------------------------------------------------ instructions

class Ins:
    """One instruction: its Op, its immediates (a tuple, by the Op's IMM) and, when they are not canonical, its bytes."""
    __slots__ = ("op", "imm", "raw", "line")

    def __init__(self, op, imm=(), raw=None, line=0):
        self.op, self.imm, self.raw, self.line = op, imm, raw, line

    def key(self):
        return self.op.code, self.imm


def read_imm(r: R, op: Op):
    k = op.imm
    if k == "-":
        return ()
    if k == "bt":
        x = r.b[r.p] if r.p < r.end else None
        if x == 0x40:
            r.p += 1
            return ("",)
        if x in VAL:
            r.p += 1
            return (VAL[x],)
        t = r.s(33)
        if t < 0:
            raise Bad("a block type that is neither empty, a value type nor a type index", r.p)
        return (t,)
    if k in ("l", "f", "loc", "glo", "tab", "d", "e"):
        return (r.u(),)
    if k == "lt":
        n = r.u()
        return (tuple(r.u() for _ in range(n)), r.u())
    if k == "ci":
        return (r.u(), r.u())
    if k == "sel":
        n = r.u()
        ts = []
        for _ in range(n):
            x = r.byte()
            if x not in VAL:
                raise Bad(f"value type 0x{x:02x} is not in the subset", r.p - 1)
            ts.append(VAL[x])
        return (tuple(ts),)
    if k in NATURAL:
        a = r.u()
        if a >= 64:
            raise Bad("a memory argument with a memory index (multi-memory) is not in the subset", r.p)
        return (a, r.u())
    if k == "mem":
        m = r.u()
        if m:
            raise Bad("a memory index other than 0 is not in the subset", r.p)
        return ()
    if k == "i32":
        return (r.s(32),)
    if k == "i64":
        return (r.s(64),)
    if k == "f32":
        return (struct.unpack("<I", r.take(4))[0],)
    if k == "f64":
        return (struct.unpack("<Q", r.take(8))[0],)
    if k == "v16":
        return (bytes(r.take(16)),)
    if k == "ln":
        return (r.byte(),)
    if k == "ht":
        x = r.byte()
        if x not in HT:
            raise Bad(f"heap type 0x{x:02x} is not in the subset", r.p - 1)
        return (x,)
    if k == "dm":
        d = r.u()
        if r.u():
            raise Bad("a memory index other than 0 is not in the subset", r.p)
        return (d,)
    if k == "mm":
        if r.u() or r.u():
            raise Bad("a memory index other than 0 is not in the subset", r.p)
        return ()
    if k in ("et", "tt"):
        return (r.u(), r.u())
    raise AssertionError(k)


def enc_imm(op: Op, imm) -> bytes:
    k = op.imm
    if k == "-":
        return b""
    if k == "bt":
        t = imm[0]
        return b"\x40" if t == "" else bytes([VALB[t]]) if isinstance(t, str) else sleb(t)
    if k in ("l", "f", "loc", "glo", "tab", "d", "e"):
        return uleb(imm[0])
    if k == "lt":
        return uleb(len(imm[0])) + b"".join(map(uleb, imm[0])) + uleb(imm[1])
    if k in ("ci", "et", "tt"):
        return uleb(imm[0]) + uleb(imm[1])
    if k == "sel":
        return uleb(len(imm[0])) + bytes(VALB[t] for t in imm[0])
    if k in NATURAL:
        return uleb(imm[0]) + uleb(imm[1])
    if k == "mem":
        return b"\0"
    if k == "i32":
        return sleb(imm[0])
    if k == "i64":
        return sleb(imm[0])
    if k == "f32":
        return struct.pack("<I", imm[0])
    if k == "f64":
        return struct.pack("<Q", imm[0])
    if k == "v16":
        return imm[0]
    if k == "ln":
        return bytes([imm[0]])
    if k == "ht":
        return bytes([imm[0]])
    if k == "dm":
        return uleb(imm[0]) + b"\0"
    if k == "mm":
        return b"\0\0"
    raise AssertionError(k)


def enc(ins: Ins) -> bytes:
    """The canonical bytes of an instruction."""
    return ins.op.prefix() + enc_imm(ins.op, ins.imm)


def read_ins(r: R) -> Ins:
    by_code = table()[0]
    at = r.p
    c = r.byte()
    if c in PREFIXES:
        sub = r.u()
        c = c << 8 | sub if sub < 0x100 else -1
    op = by_code.get(c)
    if op is None:
        raise Bad(f"opcode {r.b[at:r.p].hex(' ')} is not in the table (ilk/mc/wasm.toml)", at)
    ins = Ins(op, read_imm(r, op))
    got = r.b[at:r.p]
    if got != enc(ins):
        ins.raw = bytes(got)
    return ins


# ------------------------------------------------------------------------------------------------ the module

class Func:
    __slots__ = ("type", "type_raw", "locals", "locals_raw", "body", "rest", "line", "lline")

    def __init__(self, type_, locals_=(), body=None):
        self.type, self.type_raw, self.locals, self.locals_raw = type_, None, list(locals_), None
        self.body, self.rest, self.line, self.lline = body or [], None, 0, 0


class Field:
    """A field that is one entry of its section. kind: type import table memory global export start elem data custom
    datacount. `v`: its value (by kind, see decode). `raw`: its bytes when they are not the canonical ones."""
    __slots__ = ("kind", "v", "raw", "line")

    def __init__(self, kind, v, raw=None, line=0):
        self.kind, self.v, self.raw, self.line = kind, v, raw, line


class Module:
    """fields: every field in binary order, the functions (Func, at the code section's place) included."""

    def __init__(self):
        self.fields = []

    def of(self, kind):
        return [f for f in self.fields if not isinstance(f, Func) and f.kind == kind]

    def funcs(self):
        return [f for f in self.fields if isinstance(f, Func)]


def _limits(r: R):
    flag = r.byte()
    if flag not in (0, 1):
        raise Bad(f"limits flag {flag} (shared or 64-bit memory) is not in the subset", r.p - 1)
    lo = r.u()
    return (lo, r.u() if flag else None)


def _enc_limits(lim) -> bytes:
    lo, hi = lim
    return b"\0" + uleb(lo) if hi is None else b"\1" + uleb(lo) + uleb(hi)


def _valtype(r: R) -> str:
    x = r.byte()
    if x not in VAL:
        raise Bad(f"value type 0x{x:02x} is not in the subset", r.p - 1)
    return VAL[x]


def _reftype(r: R) -> str:
    x = r.byte()
    if x not in (0x70, 0x6F):
        raise Bad(f"reference type 0x{x:02x} is not in the subset", r.p - 1)
    return VAL[x]


def _expr(r: R) -> list:
    """A constant expression: instructions up to its `end`, which is not kept."""
    out = []
    while True:
        if r.p < r.end and r.b[r.p] == 0x0B:
            r.p += 1
            return out
        ins = read_ins(r)
        if ins.op.imm in ("bt", "l", "lt") or ins.op.name in ("else", "end", "return"):
            raise Bad(f"`{ins.op.name}` in a constant expression", r.p)
        out.append(ins)


def _enc_expr(ins) -> bytes:
    return b"".join(i.raw or enc(i) for i in ins) + b"\x0b"


def _field(kind, r: R):
    """Read one entry of a section; returns its value."""
    if kind == "type":
        if r.byte() != 0x60:
            raise Bad("a type other than a function type (GC) is not in the subset", r.p - 1)
        ps = tuple(_valtype(r) for _ in range(r.u()))
        return (ps, tuple(_valtype(r) for _ in range(r.u())))
    if kind == "import":
        mod, nm = r.name(), r.name()
        k = r.byte()
        if k == 0:
            d = r.u()
        elif k == 1:
            d = (_reftype(r), _limits(r))
        elif k == 2:
            d = _limits(r)
        elif k == 3:
            d = (_valtype(r), _mut(r))
        else:
            raise Bad(f"import kind {k} is not in the subset", r.p - 1)
        return (mod, nm, k, d)
    if kind == "table":
        if r.b[r.p:r.p + 1] == b"\x40":
            raise Bad("a table with an initializer is not in the subset", r.p)
        return (_reftype(r), _limits(r))
    if kind == "memory":
        return _limits(r)
    if kind == "global":
        t, m = _valtype(r), _mut(r)
        return (t, m, _expr(r))
    if kind == "export":
        nm = r.name()
        k = r.byte()
        if k not in KIND:
            raise Bad(f"export kind {k} is not in the subset", r.p - 1)
        return (nm, k, r.u())
    if kind == "start":
        return r.u()
    if kind == "elem":
        flag = r.u()
        if flag == 0:
            return (0, 0, _expr(r), tuple(r.u() for _ in range(r.u())))
        if flag in (1, 3):
            if r.byte() != 0:
                raise Bad("an element kind other than func", r.p - 1)
            return (flag, 0, None, tuple(r.u() for _ in range(r.u())))
        if flag == 2:
            t, e = r.u(), _expr(r)
            if r.byte() != 0:
                raise Bad("an element kind other than func", r.p - 1)
            return (2, t, e, tuple(r.u() for _ in range(r.u())))
        raise Bad(f"element segment form {flag} (expressions) is not in the subset", r.p)
    if kind == "data":
        flag = r.u()
        if flag == 0:
            return (0, 0, _expr(r), r.take(r.u()))
        if flag == 1:
            return (1, 0, None, r.take(r.u()))
        if flag == 2:
            m = r.u()
            if m:
                raise Bad("a memory index other than 0 is not in the subset", r.p)
            return (0, 0, _expr(r), r.take(r.u()))      # memory 0 written out: the same segment as form 0, not canonical
        raise Bad(f"data segment form {flag}", r.p)
    raise AssertionError(kind)


def _mut(r: R) -> int:
    m = r.byte()
    if m not in (0, 1):
        raise Bad(f"mutability {m}", r.p - 1)
    return m


def enc_field(f: Field) -> bytes:
    k, v = f.kind, f.v
    if k == "type":
        return b"\x60" + uleb(len(v[0])) + bytes(VALB[t] for t in v[0]) + uleb(len(v[1])) + bytes(VALB[t] for t in v[1])
    if k == "import":
        mod, nm, kd, d = v
        head = uleb(len(mod)) + mod + uleb(len(nm)) + nm + bytes([kd])
        return head + (uleb(d) if kd == 0 else bytes([VALB[d[0]]]) + _enc_limits(d[1]) if kd == 1 else
                       _enc_limits(d) if kd == 2 else bytes([VALB[d[0]], d[1]]))
    if k == "table":
        return bytes([VALB[v[0]]]) + _enc_limits(v[1])
    if k == "memory":
        return _enc_limits(v)
    if k == "global":
        return bytes([VALB[v[0]], v[1]]) + _enc_expr(v[2])
    if k == "export":
        return uleb(len(v[0])) + v[0] + bytes([v[1]]) + uleb(v[2])
    if k == "start":
        return uleb(v)
    if k == "elem":
        flag, t, e, fs = v
        vec = uleb(len(fs)) + b"".join(map(uleb, fs))
        return (uleb(0) + _enc_expr(e) + vec if flag == 0 else uleb(flag) + b"\0" + vec if flag in (1, 3) else
                uleb(2) + uleb(t) + _enc_expr(e) + b"\0" + vec)
    if k == "data":
        flag, m, e, data = v
        tail = uleb(len(data)) + data
        return (uleb(0) + _enc_expr(e) + tail if flag == 0 else uleb(1) + tail if flag == 1 else
                uleb(2) + uleb(m) + _enc_expr(e) + tail)
    raise AssertionError(k)


def _locals(r: R):
    """(types, raw or None): the local declarations, and their bytes when they are not maximal runs (5.5.13)."""
    at = r.p
    ts = []
    for _ in range(r.u()):
        n = r.u()
        if len(ts) + n > 50000:
            raise Bad("more than 50000 locals", at)
        ts += [_valtype(r)] * n
    got = bytes(r.b[at:r.p])
    return ts, (got if got != enc_locals(ts) else None)


def enc_locals(ts) -> bytes:
    runs = []
    for t in ts:
        if runs and runs[-1][1] == t:
            runs[-1][0] += 1
        else:
            runs.append([1, t])
    return uleb(len(runs)) + b"".join(uleb(n) + bytes([VALB[t]]) for n, t in runs)


def _body(r: R) -> tuple:
    """(instructions, rest): the body's instructions without the final `end`, and the bytes from the first one the
    table can't read (or that breaks the block structure) to the end, or None."""
    out, stack = [], []           # the open blocks' names
    while r.p < r.end:
        at = r.p
        try:
            ins = read_ins(r)
        except Bad:
            return out, bytes(r.b[at:r.end])
        n = ins.op.name
        if n in ("block", "loop", "if"):
            stack.append(n)
        elif n == "else":
            if not stack or stack[-1] != "if":
                return out, bytes(r.b[at:r.end])
            stack[-1] = "else"
        elif n == "end":
            if not stack:
                if r.p != r.end:
                    return out, bytes(r.b[at:r.end])
                return out, None
            stack.pop()
        out.append(ins)
    return out, b""          # no final end: the body is unread from its end, so `(@raw "")`


def decode(b: bytes) -> Module:
    """The module's fields, or Bad with the byte offset. Its framing has to be canonical (encode(decode(b)) == b)."""
    if b[:8] != MAGIC:
        raise Bad("not a WebAssembly 1.0 module (the first 8 bytes are not 00 61 73 6d 01 00 00 00)", 0)
    r, m = R(b, 8), Module()
    last, seen, types_of = 0, set(), []
    while r.p < len(b):
        sid = r.byte()
        size = r.u()
        sr = R(b, r.p, r.p + size)
        if sr.end > len(b):
            raise Bad(f"section {sid} runs past the end of the module", r.p)
        if sid == 0:
            nm = sr.name()
            m.fields.append(Field("custom", (nm, bytes(b[sr.p:sr.end]), last)))
        elif sid not in SEC:
            raise Bad(f"section id {sid} is not in the subset", r.p - 1)
        else:
            if sid in seen or ORDER.index(sid) < (ORDER.index(last) if last else -1):
                raise Bad(f"section {SEC[sid]} is out of order or repeated", r.p - 1)
            seen.add(sid)
            last = sid
            if sid == 12:
                m.fields.append(Field("datacount", sr.u()))
            elif sid == 8:
                m.fields.append(Field("start", sr.u()))
            elif sid == 3:
                types_of = []
                for _ in range(sr.u()):
                    at = sr.p
                    t = sr.u()
                    types_of.append((t, bytes(b[at:sr.p]) if b[at:sr.p] != uleb(t) else None))
            elif sid == 10:
                n = sr.u()
                if n != len(types_of):
                    raise Bad(f"{n} function bodies for {len(types_of)} functions", sr.p)
                for t, traw in types_of:
                    size_ = sr.u()
                    fr = R(b, sr.p, sr.p + size_)
                    f = Func(t)
                    f.type_raw = traw
                    f.locals, f.locals_raw = _locals(fr)
                    f.body, f.rest = _body(fr)
                    m.fields.append(f)
                    sr.p += size_
                types_of = None
            else:
                kind = SEC[sid]
                for _ in range(sr.u()):
                    at = sr.p
                    f = Field(kind, _field(kind, sr))
                    got = bytes(b[at:sr.p])
                    if got != enc_field(f):
                        f.raw = got
                    m.fields.append(f)
            if sr.p != sr.end:
                raise Bad(f"section {SEC[sid]} has {sr.end - sr.p} bytes after its last entry", sr.p)
        r.p = sr.end
    if types_of:
        raise Bad("a function section without a code section", len(b))
    again = encode(m)
    if again != b:
        k = next((i for i, (x, y) in enumerate(zip(again, b)) if x != y), min(len(again), len(b)))
        raise Bad("the framing is not the canonical encoding (a padded section size, count or body size, or an empty "
                  "section): a listing holds only modules whose framing is canonical, which every linked module the tools "
                  "make is", k)
    return m


def needs_datacount(m: Module) -> bool:
    return any(i.op.name in ("memory.init", "data.drop") for f in m.funcs() for i in f.body)


def encode(m: Module, spans: "list | None" = None) -> bytes:
    """The module's bytes. spans, when given, collects (offset, length, kind, unit) in byte order: the units are
    m.fields, the Funcs' ("func", f), ("locals", f) and their Ins."""
    out = bytearray(MAGIC)
    note = (lambda a, n, k, u: spans.append((a, n, k, u))) if spans is not None else (lambda *a: None)
    note(0, 8, "h", None)
    funcs = m.funcs()
    secs: dict = {}
    for f in m.fields:
        k = "code" if isinstance(f, Func) else f.kind
        if k != "custom":
            secs.setdefault(k, []).append(f)
    if funcs:
        secs["func"] = funcs
    customs = {}
    for f in m.of("custom"):
        customs.setdefault(f.v[2], []).append(f)

    def section(sid, parts, count=True):
        """parts: [(bytes, kind, unit)]."""
        body = (uleb(len(parts)) if count else b"") + b"".join(p for p, _, _ in parts)
        head = bytes([sid]) + uleb(len(body))
        a = len(out)
        note(a, len(head) + (len(body) - sum(len(p) for p, _, _ in parts)), "s", None)
        a += len(head) + (len(uleb(len(parts))) if count else 0)
        for p, k, u in parts:
            note(a, len(p), k, u)
            a += len(p)
        out.extend(head + body)

    def emit_customs(after):
        for f in customs.get(after, ()):
            nm, data, _ = f.v
            a = len(out)
            body = uleb(len(nm)) + nm + data
            head = b"\0" + uleb(len(body))
            note(a, len(head) + len(uleb(len(nm))) + len(nm), "s", None)
            note(a + len(head) + len(uleb(len(nm))) + len(nm), len(data), "c", f)
            out.extend(head + body)

    emit_customs(0)
    for sid in ORDER:
        name = SEC[sid]
        if name in secs:
            fs = secs[name]
            if sid == 12:
                section(12, [(uleb(fs[0].v), "f", fs[0])], count=False)
            elif sid == 8:
                section(8, [(fs[0].raw or uleb(fs[0].v), "f", fs[0])], count=False)
            elif sid == 3:
                section(3, [(f.type_raw or uleb(f.type), "f", ("func", f)) for f in fs])
            elif sid == 10:
                a = len(out)
                parts, inner = [], []
                for f in fs:
                    loc = f.locals_raw or enc_locals(f.locals)
                    ins = [(i.raw or enc(i), "x", i) for i in f.body]
                    tail = f.rest if f.rest is not None else b"\x0b"
                    body = loc + b"".join(p for p, _, _ in ins) + tail
                    parts.append(uleb(len(body)) + body)
                    inner.append((len(uleb(len(body))), loc, f, ins, tail))
                body = uleb(len(fs)) + b"".join(parts)
                head = b"\x0a" + uleb(len(body))
                note(a, len(head) + len(uleb(len(fs))), "s", None)
                p = a + len(head) + len(uleb(len(fs)))
                for szn, loc, f, ins, tail in inner:
                    note(p, szn, "s", None)
                    p += szn
                    note(p, len(loc), "l", ("locals", f))
                    p += len(loc)
                    for x, k, u in ins:
                        note(p, len(x), k, u)
                        p += len(x)
                    note(p, len(tail), "x" if f.rest is None else "r", ("end", f))
                    p += len(tail)
                out.extend(head + body)
            else:
                section(sid, [(f.raw or enc_field(f), "f", f) for f in fs])
        emit_customs(sid)
    return bytes(out)


# ------------------------------------------------------------------------------------------------ bytes -> text

def wstr(b: bytes) -> str:
    return '"' + "".join(chr(x) if 0x20 <= x < 0x7F and chr(x) not in '"\\<>&' else f"\\{x:02x}" for x in b) + '"'


def chunks(b: bytes) -> list:
    """A string's pieces, one per line: a piece ends after a byte 0a, or before the byte that would take its text past
    CHUNK characters (quotes included)."""
    out, cur, w = [], bytearray(), 2
    for x in b:
        n = 1 if 0x20 <= x < 0x7F and chr(x) not in '"\\<>&' else 3
        if w + n > CHUNK and cur:
            out.append(bytes(cur))
            cur, w = bytearray(), 2
        cur.append(x)
        w += n
        if x == 0x0A:
            out.append(bytes(cur))
            cur, w = bytearray(), 2
    if cur or not out:
        out.append(bytes(cur))
    return out


def fnum(bits: int, w: int) -> str:
    """A float's text: the shortest decimal that reads back as the same bits, `inf`, `nan`, `nan:0x…`."""
    if w == 32:
        sign, exp, frac, fb, eb = bits >> 31, (bits >> 23) & 0xFF, bits & 0x7FFFFF, 23, 0xFF
    else:
        sign, exp, frac, fb, eb = bits >> 63, (bits >> 52) & 0x7FF, bits & ((1 << 52) - 1), 52, 0x7FF
    s = "-" if sign else ""
    if exp == eb:
        if frac == 0:
            return s + "inf"
        return s + ("nan" if frac == 1 << (fb - 1) else f"nan:0x{frac:x}")
    x = struct.unpack("<f", struct.pack("<I", bits))[0] if w == 32 else struct.unpack("<d", struct.pack("<Q", bits))[0]
    if w == 64:
        t = repr(x)
    else:
        for p in range(1, 10):
            t = f"{x:.{p}g}"
            try:
                if f32_bits(float(t), t) == bits:
                    break
            except Bad:
                continue
    if "e" in t:
        m, e = t.split("e")
        t = f"{m}e{int(e):+d}"
    elif "." not in t and "inf" not in t:
        t += ".0"
    return t


def _ft(ts) -> str:
    ps, rs = ts
    return (f" (param {' '.join(ps)})" if ps else "") + (f" (result {' '.join(rs)})" if rs else "")


def _types(m: Module) -> list:
    return [f.v for f in m.of("type")]


def _func_types(m: Module) -> list:
    """The type index of each function index: imports first."""
    return [f.v[3] for f in m.of("import") if f.v[2] == 0] + [f.type for f in m.funcs()]


def _bt(imm, types) -> str:
    t = imm[0]
    if t == "":
        return ""
    if isinstance(t, str):
        return f" (result {t})"
    return f" (type {t})" + (_ft(types[t]) if t < len(types) else "")


def _memarg(op, imm) -> str:
    a, o = imm
    return (f" offset={o}" if o else "") + (f" align={1 << a}" if a != NATURAL[op.imm] else "")


def ins_text(ins: Ins, types, lab=lambda d: str(d), taker=None) -> str:
    """An instruction's canonical text. lab(depth) names a branch target; taker is the instruction after this one."""
    op, imm, k = ins.op, ins.imm, ins.op.imm
    n = op.name
    if k == "-" or k in ("mem", "mm"):
        return n
    if k == "bt":
        return n + _bt(imm, types)
    if k == "l":
        return f"{n} {lab(imm[0])}"
    if k == "lt":
        return n + "".join(f" {lab(d)}" for d in imm[0]) + f" {lab(imm[1])}"
    if k in ("f", "loc", "glo", "tab", "d", "e", "dm"):
        return f"{n} {imm[0]}"
    if k == "ci":
        return n + (f" {imm[1]}" if imm[1] else "") + f" (type {imm[0]})"       # wasm-tools prints no params here
    if k == "sel":
        return n + (f" (result {' '.join(imm[0])})" if imm[0] else " (result)")
    if k in NATURAL:
        return n + _memarg(op, imm)
    if k in ("i32", "i64"):
        return f"{n} {imm[0]}"
    if k == "f32":
        return f"{n} {fnum(imm[0], 32)}"
    if k == "f64":
        return f"{n} {fnum(imm[0], 64)}"
    if k == "v16":
        ws = struct.unpack("<4I", imm[0])
        if taker is not None and taker.op.cls == "vfp":
            return n + " f32x4" + "".join(" " + fnum(w, 32) for w in ws)
        return n + " i32x4" + "".join(f" 0x{w:08x}" for w in ws)
    if k == "ln":
        return f"{n} {imm[0]}"
    if k == "ht":
        return f"{n} {HT[imm[0]]}"
    if k == "et":
        return f"{n} {imm[1]} {imm[0]}" if imm[1] else f"{n} {imm[0]}"
    if k == "tt":
        return f"{n} {imm[0]} {imm[1]}" if imm != (0, 0) else n
    raise AssertionError(k)


def hexstr(b: bytes) -> str:
    return '"' + "".join(f"\\{x:02x}" for x in b) + '"'


def _raw_text(b) -> str:
    return f' (@bytes {hexstr(b)})' if b is not None else ""


def _expr_text(ins, types) -> str:
    return " ".join(ins_text(i, types) + _raw_text(i.raw) for i in ins)


def _offset(e, types) -> str:
    return f"({_expr_text(e, types)})" if len(e) == 1 and e[0].raw is None else f"(offset {_expr_text(e, types)})"


def render_lines(m: Module, plain=False):
    """[(indent, text, unit)]: unit is the Field, ("func", f), ("locals", f) or an Ins the line owns, else None.
    plain: what wasm-tools print would show, for wasmcheck.py to compare: branch depths, not labels; strings unsplit;
    no `(@bytes …)` and no `(@datacount)` (the bytes they keep are the module's, not the text's)."""
    types, out = _types(m), [(0, "(module", None)]
    _raw = (lambda b: "") if plain else _raw_text

    def long(head, data, unit, raw):
        cs = [data] if plain else chunks(data)
        if len(cs) == 1:
            out.append((1, f"{head} {wstr(cs[0])}{_raw(raw)})", unit))
        else:
            out.append((1, head + _raw(raw), unit))
            out.extend((2, wstr(c) + (")" if i == len(cs) - 1 else ""), None) for i, c in enumerate(cs))

    for f in m.fields:
        if isinstance(f, Func):
            ft = _ft(types[f.type]) if f.type < len(types) else ""
            head = f"(func (type {f.type}){ft}{_raw(f.type_raw)}"
            if not (f.locals or f.locals_raw is not None or f.body or f.rest is not None):
                out.append((1, head + ")", ("func", f)))         # an empty function is one line, as wasm-tools prints it
                continue
            out.append((1, head, ("func", f)))
            if f.locals or f.locals_raw is not None:
                out.append((2, f"(local{''.join(' ' + t for t in f.locals)}){_raw(f.locals_raw)}", ("locals", f)))
            out += _body_lines(f, types, plain)
            out.append((1, ")", None))
            continue
        k, v, raw = f.kind, f.v, f.raw
        if k == "custom":
            nm, data, after = v
            place = "before first" if not after else "before code" if after == 12 else "after " + SEC[after]
            long(f"(@custom {wstr(nm)} ({place})", data, f, None)       # no tool names `after datacount`: `before code` is that place
        elif k == "datacount":
            if not needs_datacount(m) and not plain:
                out.append((1, "(@datacount)", f))
        elif k == "type":
            out.append((1, f"(type (func{_ft(v)}){_raw(raw)})", f))
        elif k == "import":
            mod, nm, kd, d = v
            desc = (f"(func (type {d}){_ft(types[d]) if d < len(types) else ''})" if kd == 0 else
                    f"(table {_lim(d[1])} {d[0]})" if kd == 1 else f"(memory {_lim(d)})" if kd == 2 else
                    f"(global {'(mut ' + d[0] + ')' if d[1] else d[0]})")
            out.append((1, f"(import {wstr(mod)} {wstr(nm)} {desc}{_raw(raw)})", f))
        elif k == "table":
            out.append((1, f"(table {_lim(v[1])} {v[0]}{_raw(raw)})", f))
        elif k == "memory":
            out.append((1, f"(memory {_lim(v)}{_raw(raw)})", f))
        elif k == "global":
            t = f"(mut {v[0]})" if v[1] else v[0]
            out.append((1, f"(global {t} {_expr_text(v[2], types)}{_raw(raw)})", f))
        elif k == "export":
            out.append((1, f"(export {wstr(v[0])} ({KIND[v[1]]} {v[2]}){_raw(raw)})", f))
        elif k == "start":
            out.append((1, f"(start {v}{_raw(raw)})", f))
        elif k == "elem":
            flag, t, e, fs = v
            pre = {0: _offset(e or [], types) + " ", 1: "", 3: "declare ", 2: f"(table {t}) " + _offset(e or [], types) + " "}[flag]
            out.append((1, f"(elem {pre}func{''.join(f' {x}' for x in fs)}{_raw(raw)})", f))
        elif k == "data":
            flag, mem, e, data = v
            pre = {0: " " + _offset(e or [], types), 1: ""}[flag]
            long(f"(data{pre}", data, f, raw)
    out.append((0, ")", None))
    return out


def _lim(lim) -> str:
    return f"{lim[0]}" if lim[1] is None else f"{lim[0]} {lim[1]}"


def _body_lines(f: Func, types, plain=False):
    """A function's instruction lines; blocks a branch names get $L<n> (plain: none, the depths stay numbers)."""
    _raw = (lambda b: "") if plain else _raw_text
    stack, targets = [], set()          # stack: index of each open block's opening instruction
    for i, ins in enumerate(f.body):
        n, k = ins.op.name, ins.op.imm
        if k in ("l", "lt"):
            ds = [ins.imm[0]] if k == "l" else list(ins.imm[0]) + [ins.imm[1]]
            for d in ds:
                if d < len(stack):
                    targets.add(stack[-1 - d])
        if n in ("block", "loop", "if"):
            stack.append(i)
        elif n == "end" and stack:
            stack.pop()
    names = {} if plain else {b: f"$L{j + 1}" for j, b in enumerate(sorted(targets))}
    out, stack = [], []
    for i, ins in enumerate(f.body):
        n = ins.op.name
        lab = lambda d, s=list(stack): names.get(s[-1 - d], str(d)) if d < len(s) else str(d)
        if n == "end" and stack:
            stack.pop()
            out.append((2 + len(stack), "end" + _raw(ins.raw), ins))
            continue
        if n == "else" and stack:
            out.append((1 + len(stack), "else" + _raw(ins.raw), ins))
            continue
        t = ins_text(ins, types, lab, None if plain or i + 1 == len(f.body) else f.body[i + 1])
        if n in ("block", "loop", "if") and i in names:
            t = n + " " + names[i] + t[len(n):]
        out.append((2 + len(stack), t + _raw(ins.raw), ins))
        if n in ("block", "loop", "if"):
            stack.append(i)
    if f.rest is not None:
        out.append((2 + len(stack), f"(@raw {hexstr(f.rest)})", ("end", f)))
    return out


def units(m: Module):
    """The units in text order: what notes and annotations bind to (index len(units) is the module's end)."""
    return [u for _, _, u in render_lines(m) if u is not None]


def render_body(module: bytes, items=None, item_line=None) -> list:
    """The body lines of a module: items {unit index: [(tag, attrs, text)]} go before their unit, at its indentation."""
    m = decode(module)
    items = items or {}
    out, k = [], 0
    for ind, text, u in render_lines(m):
        if u is not None:
            out += ["  " * ind + item_line(it) for it in items.get(k, ())]
            k += 1
        if text == ")" and ind == 0:
            out += [item_line(it) for it in items.get(k, ())]
        out.append("  " * ind + text)
    return out


# ------------------------------------------------------------------------------------------------ text -> bytes

TOKEN = re.compile(r'''\s+|;;[^\n]*|\(;|\(@[A-Za-z0-9_.!#$%&'*+\-/:<=>?@\\^`|~]+|[()]|"(?:[^"\\\n]|\\.)*"|//[^\n]*|[^\s()";]+''')


def _tokens(lines):
    """lines: [(file line, text)] -> [(file line, token)]; comments come out as ("note", text) tokens, `(;…;)` dropped."""
    out, errs = [], []
    depth_comment = 0
    for n, text in lines:
        p = 0
        while p < len(text):
            if depth_comment:
                j, k = text.find(";)", p), text.find("(;", p)
                if k != -1 and (j == -1 or k < j):
                    depth_comment, p = depth_comment + 1, k + 2
                    continue
                if j == -1:
                    break
                depth_comment, p = depth_comment - 1, j + 2
                continue
            m = TOKEN.match(text, p)
            if not m:
                errs.append((n, f"`{text[p:p + 12]}` does not read as WebAssembly text"))
                break
            t, p = m[0], m.end()
            if t.isspace():
                continue
            if t == "(;":
                depth_comment = 1
                continue
            if t.startswith(";;"):
                c = t[2:].strip()
                if c and not re.fullmatch(r"label = @\d+", c):
                    out.append((n, ("note", c)))
                continue
            if t.startswith("//"):
                errs.append((n, "a comment in WebAssembly text starts with `;;`; `//` is no comment to any WAT tool"))
                continue
            out.append((n, t))
    if depth_comment:
        errs.append((lines[-1][0] if lines else 1, "a `(;` comment is not closed with `;)`"))
    return out, errs


class Node:
    """An s-expression: head (the first keyword, `@name` for an annotation), items, the line of its `(`."""
    __slots__ = ("head", "items", "line")

    def __init__(self, head, items, line):
        self.head, self.items, self.line = head, items, line

    def __repr__(self):
        return f"({self.head} …)"


def _tree(toks):
    """[(line, token)] -> [Node | (line, atom) | ("note", line, text)] at the top level."""
    root, stack = [], []
    cur = root
    for n, t in toks:
        if isinstance(t, tuple):
            cur.append(("note", n, t[1]))
        elif t == "(" or t.startswith("(@"):
            node = Node(t[1:] if t != "(" else None, [], n)
            cur.append(node)
            stack.append(cur)
            cur = node.items
        elif t == ")":
            if not stack:
                raise Bad("a `)` that closes nothing", n)
            cur = stack.pop()
        else:
            if cur is not root and stack and isinstance(stack[-1][-1], Node) and stack[-1][-1].head is None and not cur:
                stack[-1][-1].head = t           # the first keyword of a list is its head
                continue
            cur.append((n, t))
    if stack:
        nd = stack[-1][-1] if isinstance(stack[-1][-1], Node) else None
        raise Bad(f"`({nd.head if nd and nd.head else ''}` on this line is not closed: a `)` is missing", nd.line if nd else 1)
    return root


def _is_note(x) -> bool:
    return isinstance(x, tuple) and x[0] == "note"


def _atoms(items):
    return [t for t in items if isinstance(t, tuple) and t[0] != "note"]


def unstring(tok: str, line) -> bytes:
    """A WAT string token -> its bytes."""
    s, out, i = tok[1:-1], bytearray(), 0
    while i < len(s):
        c = s[i]
        if c != "\\":
            out += c.encode("utf-8")
            i += 1
            continue
        e = s[i + 1:i + 2]
        if re.fullmatch(r"[0-9a-fA-F]", e) and re.fullmatch(r"[0-9a-fA-F]", s[i + 2:i + 3]):
            out.append(int(s[i + 1:i + 3], 16))
            i += 3
        elif e in "tnr\"'\\":
            out += {"t": b"\t", "n": b"\n", "r": b"\r", '"': b'"', "'": b"'", "\\": b"\\"}[e]
            i += 2
        elif e == "u":
            m = re.match(r"u\{([0-9a-fA-F]+)\}", s[i + 1:])
            if not m:
                raise Bad(f"`\\u` needs braces, as in `\\u{{41}}`", line)
            out += chr(int(m[1], 16)).encode("utf-8")
            i += 1 + m.end()
        else:
            raise Bad(f"`\\{e}` is not a string escape; write a byte as `\\hh`", line)
    return bytes(out)


def _int(tok, line, bits=32, signed=False) -> int:
    t = tok.replace("_", "")
    if not re.fullmatch(r"[-+]?(0x[0-9a-fA-F]+|[0-9]+)", t):
        raise Bad(f"`{tok}` is not a number", line)
    v = int(t, 0) if "x" in t else int(t)
    lo = -(1 << (bits - 1)) if signed or t.startswith("-") else 0
    if not lo <= v < 1 << bits:
        raise Bad(f"`{tok}` does not fit in {bits} bits", line)
    if signed and v >= 1 << (bits - 1):
        v -= 1 << bits
    return v


def _float(tok, line, w) -> int:
    t = tok.replace("_", "")
    sign = 1 if t.startswith("-") else 0
    body = t.lstrip("+-")
    nb, fb, eb = (32, 23, 0xFF) if w == 32 else (64, 52, 0x7FF)
    if body == "inf":
        return sign << (nb - 1) | eb << fb
    if body == "nan":
        return sign << (nb - 1) | eb << fb | 1 << (fb - 1)
    if m := re.fullmatch(r"nan:0x([0-9a-fA-F]+)", body):
        p = int(m[1], 16)
        if not 0 < p < 1 << fb:
            raise Bad(f"`{tok}`: a NaN payload is 1 to 2^{fb}-1", line)
        return sign << (nb - 1) | eb << fb | p
    try:
        if body.lower().startswith("0x"):
            x = float.fromhex(t)
        elif re.fullmatch(r"[-+]?[0-9]+(\.[0-9]*)?([eE][-+]?[0-9]+)?", t):
            x = float(t)
        else:
            raise ValueError
    except (ValueError, OverflowError):
        raise Bad(f"`{tok}` is not a float", line) from None
    if w == 64:
        if math.isinf(x):
            raise Bad(f"`{tok}` is too big for an f64", line)
        return struct.unpack("<Q", struct.pack("<d", x))[0]
    try:
        return f32_bits(x, t)
    except Bad as ex:
        raise Bad(str(ex), line) from None


def f32_bits(x: float, text: str) -> int:
    """The f32 nearest the number `text` (x: its nearest f64), ties to even, as the text format rounds. Going through
    the f64 can round twice; that matters only when x is exactly halfway on the f32 grid or in the f32 subnormals,
    and then the exact value decides."""
    q = struct.unpack("<Q", struct.pack("<d", x))[0]
    if abs(x) >= 2.0 ** -126 and q & (1 << 29) - 1 != 1 << 28 or x == 0 or not math.isfinite(x):
        try:
            b = struct.unpack("<I", struct.pack("<f", x))[0]
        except OverflowError:
            b = 0x7F800000
    else:
        from fractions import Fraction
        t = text.replace("_", "")
        fr = Fraction(x) if "x" in t.lower() else Fraction(t)
        sign, a = (1 << 31 if fr < 0 else 0), abs(fr)
        e = a.numerator.bit_length() - a.denominator.bit_length()
        if a >= Fraction(2) ** (e + 1):
            e += 1
        elif a < Fraction(2) ** e:
            e -= 1
        if e < -126:
            m = _round_even(a * 2 ** 149)
            b = sign | m if m < 1 << 23 else sign | 1 << 23   # the smallest normal when it rounds up to it
        else:
            m = _round_even(a * Fraction(2) ** (23 - e))
            if m == 1 << 24:
                e, m = e + 1, 1 << 23
            b = sign | 0x7F800000 if e > 127 else sign | (e + 127) << 23 | (m - (1 << 23))
    if b & 0x7F800000 == 0x7F800000 and math.isfinite(x):
        raise Bad(f"`{text}` is too big for an f32")
    return b


def _round_even(fr) -> int:
    n, r = divmod(fr.numerator, fr.denominator)
    return n + (1 if 2 * r > fr.denominator or 2 * r == fr.denominator and n & 1 else 0)


class Names:
    """$ids of one index space."""

    def __init__(self, what):
        self.what, self.ids = what, {}

    def define(self, name, idx, line):
        if name is None:
            return
        if name in self.ids:
            raise Bad(f"{self.what} `{name}` is defined twice", line)
        self.ids[name] = idx

    def get(self, tok, line) -> int:
        if tok.startswith("$"):
            if tok not in self.ids:
                raise Bad(f"no {self.what} is named `{tok}`", line)
            return self.ids[tok]
        return _int(tok, line)


class Reader:
    """Reads the module's text. Units come out in text order with their file line, so notes can bind to them."""

    def __init__(self, nodes):
        self.nodes = nodes
        self.m = Module()
        self.errs = []
        self.notes = []                 # (line, text) from `;;` comments
        self.sp = {k: Names(k) for k in ("type", "func", "table", "memory", "global", "elem", "data")}
        self.types = []                 # the module's types, explicit then implicit (appended in order of use)
        self.implicit = []

    # --- helpers
    def err(self, ex: Bad, line):
        self.errs.append((ex.at if isinstance(ex.at, int) and ex.at else line, str(ex)))

    def ann_bytes(self, node: Node) -> bytes:
        ss = [t for t in node.items if isinstance(t, tuple) and t[0] != "note"]
        if not ss or any(not t[1].startswith('"') for t in ss):
            raise Bad(f"`(@{node.head} …)` takes strings only", node.line)
        return b"".join(unstring(t[1], t[0]) for t in ss)

    def typeuse(self, items, line, allow_names=True):
        """items: the field's items after its id. Takes `(type N)`, `(param …)`, `(result …)` from the front.
        Returns (type index or None when only inline, (params, results), param names, the rest)."""
        idx, ps, rs, pn, i = None, [], [], [], 0
        while i < len(items) and isinstance(items[i], Node) and items[i].head in ("type", "param", "result"):
            nd = items[i]
            at = _atoms(nd.items)
            if nd.head == "type":
                if len(at) != 1 or nd.items and isinstance(nd.items[0], Node):
                    raise Bad("`(type N)` names one type", nd.line)
                idx = self.sp["type"].get(at[0][1], nd.line)
            elif nd.head == "param":
                if rs:
                    raise Bad("params come before results", nd.line)
                if at and at[0][1].startswith("$"):
                    if len(at) != 2:
                        raise Bad("a named param has one type: `(param $x i32)`", nd.line)
                    pn.append((at[0][1], len(ps), nd.line))
                    at = at[1:]
                ps += [self.valtype(t, nd.line) for _, t in at]
            else:
                rs += [self.valtype(t, nd.line) for _, t in at]
            i += 1
        return idx, (tuple(ps), tuple(rs)), pn, items[i:]

    def valtype(self, t, line):
        if t not in VALB:
            raise Bad(f"`{t}` is not a value type (i32 i64 f32 f64 funcref externref)", line)
        return t

    def type_index(self, idx, ft, line, explicit):
        """The index for a type use: the named one (checked against inline params/results when given), or the first
        type equal to the inline one, appended at the end when there is none (the text format's rule)."""
        if idx is not None:
            if explicit and idx < len(self.types) and self.types[idx] != ft:
                raise Bad(f"type {idx} is {_ft(self.types[idx]).strip() or '(func)'}, not {_ft(ft).strip() or '(func)'}", line)
            return idx
        if ft in self.types:
            return self.types.index(ft)
        self.types.append(ft)
        self.implicit.append(ft)
        return len(self.types) - 1

    # --- the module
    def read(self):
        nodes = self.nodes
        top = [x for x in nodes if not _is_note(x)]
        if len(top) == 1 and isinstance(top[0], Node) and top[0].head == "module":
            _, fields = self.id_of(top[0].items)
        else:
            fields = nodes
        self.collect_notes(nodes)
        for x in fields:
            if isinstance(x, tuple) and not _is_note(x):
                self.errs.append((x[0], f"`{x[1]}` outside a field: a module holds fields in parentheses, `(func …)`, `(memory 1)`, ..."))
        fields = [x for x in fields if isinstance(x, Node)]
        # pass 1: the index spaces (imports first, as in the binary) and the explicit types
        spaces = {"func": [], "table": [], "memory": [], "global": []}
        self.index_of = {}
        for nd in fields:
            try:
                if nd.head == "type":
                    nm, rest = self.id_of(nd.items)
                    rest = [x for x in rest if not _is_note(x)]
                    if len(rest) != 1 or not isinstance(rest[0], Node) or rest[0].head != "func":
                        raise Bad("a type is `(type (func (param …) (result …)))`", nd.line)
                    _, ft, _, more = self.typeuse([x for x in rest[0].items if not _is_note(x)], nd.line)
                    if more:
                        raise Bad("a function type holds only params and results", nd.line)
                    self.sp["type"].define(nm, len(self.types), nd.line)
                    self.types.append(ft)
                elif nd.head == "import":
                    desc = [x for x in nd.items if isinstance(x, Node) and x.head != "@bytes"]
                    if len(_atoms(nd.items)) != 2 or len(desc) != 1 or desc[0].head not in KINDB:
                        raise Bad('an import is `(import "module" "name" (func (type N)))`, or table, memory or global', nd.line)
                    spaces[desc[0].head].append((0, nd, self.id_of(desc[0].items)[0]))
                elif nd.head in spaces:
                    nm, rest = self.id_of(nd.items)
                    imp = any(isinstance(x, Node) and x.head == "import" for x in rest)
                    spaces[nd.head].append((0 if imp else 1, nd, nm))
            except Bad as ex:
                self.err(ex, nd.line)
        for kind, lst in spaces.items():
            for i, (_, nd, nm) in enumerate(sorted(lst, key=lambda x: x[0])):     # stable: imports, then definitions
                self.index_of[id(nd)] = i
                try:
                    self.sp[kind].define(nm, i, nd.line)
                except Bad as ex:
                    self.err(ex, nd.line)
        for kind in ("data", "elem"):
            for i, nd in enumerate(x for x in fields if x.head == kind):
                try:
                    self.sp[kind].define(self.id_of(nd.items)[0], i, nd.line)
                except Bad as ex:
                    self.err(ex, nd.line)
        if self.errs:
            return None
        # pass 2: the fields in text order (implicit types are appended in that order), sorted into sections after
        out = {k: [] for k in ("type", "import", "table", "memory", "global", "export", "start", "elem", "datacount", "data")}
        funcs, customs = [], []
        for nd in fields:
            try:
                self.field(nd, out, funcs, customs)
            except Bad as ex:
                self.err(ex, nd.line)
        if self.errs:
            return None
        out["type"] += [Field("type", ft) for ft in self.types[len(out["type"]):]]
        if len(out["start"]) > 1:
            raise Bad("a module has at most one start function", out["start"][1].line)
        if len(out["datacount"]) > 1:
            raise Bad("`(@datacount)` stands once", out["datacount"][1].line)
        for d in out["datacount"]:
            d.v = len(out["data"])
        if not out["datacount"] and any(i.op.name in ("memory.init", "data.drop") for f in funcs for i in f.body):
            out["datacount"].append(Field("datacount", len(out["data"])))
        seq = {1: out["type"], 2: out["import"], 4: out["table"], 5: out["memory"], 6: out["global"], 7: out["export"],
               8: out["start"], 9: out["elem"], 12: out["datacount"], 10: funcs, 11: out["data"]}
        by_place = {}
        for c in customs:
            by_place.setdefault(c.v[2], []).append(c)
        m = self.m
        m.fields += by_place.get(0, [])
        for sid in ORDER:
            m.fields += seq.get(sid, [])
            m.fields += by_place.get(sid, [])
        return m

    def collect_notes(self, nodes):
        for x in nodes:
            if _is_note(x):
                self.notes.append((x[1], x[2]))
            elif isinstance(x, Node):
                self.collect_notes(x.items)

    def id_of(self, items):
        items = [x for x in items if not _is_note(x)]
        if items and isinstance(items[0], tuple) and items[0][1].startswith("$"):
            return items[0][1], items[1:]
        return None, items

    def field(self, nd: Node, out, funcs, customs):
        h, line = nd.head, nd.line
        items = [x for x in nd.items if not _is_note(x)]
        raw = None
        if h != "func":
            rs = [x for x in items if isinstance(x, Node) and x.head == "@bytes"]
            if len(rs) > 1:
                raise Bad("one `(@bytes …)` per field", line)
            if rs:
                raw, items = self.ann_bytes(rs[0]), [x for x in items if x is not rs[0]]
        if h == "type":
            f = Field("type", self.types[len(out["type"])], raw, line)
            out["type"].append(f)
            return self.check_raw(f)
        if h == "import":
            at = _atoms(items)
            d = next(x for x in items if isinstance(x, Node))
            mod, nm = (self.string(t, l) for l, t in at)
            f = Field("import", (mod, nm, *self.import_desc(d.head, self.id_of(d.items)[1], d.line)), raw, line)
            out["import"].append(f)
            return self.check_raw(f)
        if h in ("func", "table", "memory", "global"):
            nm, rest = self.id_of(items)
            me = self.index_of[id(nd)]
            while rest and isinstance(rest[0], Node) and rest[0].head == "export":
                e = rest.pop(0)
                at = _atoms(e.items)
                if len(at) != 1:
                    raise Bad('an inline export is `(export "name")`', e.line)
                out["export"].append(Field("export", (self.string(at[0][1], e.line), KINDB[h], me), line=e.line))
            if rest and isinstance(rest[0], Node) and rest[0].head == "import":
                imp = rest.pop(0)
                at = _atoms(imp.items)
                if len(at) != 2:
                    raise Bad('an inline import is `(import "module" "name")`', imp.line)
                mod, nm2 = (self.string(t, l) for l, t in at)
                out["import"].append(Field("import", (mod, nm2, *self.import_desc(h, rest, line)), raw, line))
                return
            if h == "func":
                idx, ft, pn, body = self.typeuse(rest, line)
                f = Func(self.type_index(idx, ft, line, idx is not None and bool(ft[0] or ft[1])))
                f.line = line
                if body and isinstance(body[0], Node) and body[0].head == "@bytes":
                    traw = self.ann_bytes(body.pop(0))
                    r = R(traw)
                    try:
                        ok = r.u() == f.type and r.p == len(traw)
                    except Bad:
                        ok = False
                    if not ok:
                        raise Bad(f"its `(@bytes …)` are not type index {f.type}", line)
                    f.type_raw = traw if traw != uleb(f.type) else None
                if idx is not None and not (ft[0] or ft[1]) and idx >= len(self.types):
                    raise Bad(f"there is no type {idx}", line)
                self.body(f, body, pn)
                funcs.append(f)
                return
            if h == "table":
                if rest and isinstance(rest[-1], Node) and rest[-1].head == "elem":
                    raise Bad("an inline `(elem …)` in a table is not read; write `(table N N funcref)` and an `(elem …)` field", line)
                f = Field("table", self.tabletype(rest, line), raw, line)
            elif h == "memory":
                if rest and isinstance(rest[-1], Node) and rest[-1].head == "data":
                    raise Bad("an inline `(data …)` in a memory is not read; write `(memory N)` and a `(data …)` field", line)
                f = Field("memory", self.limits(_atoms(rest), line), raw, line)
            else:
                gt = self.globaltype(rest[:1], line)
                f = Field("global", (gt[0], gt[1], self.const_expr(rest[1:], line)), raw, line)
            out[h].append(f)
            return self.check_raw(f)
        if h == "export":
            at = _atoms(items)
            d = [x for x in items if isinstance(x, Node)]
            if len(at) != 1 or len(d) != 1 or d[0].head not in KINDB or len(_atoms(d[0].items)) != 1:
                raise Bad('an export is `(export "name" (func N))`, or table, memory or global', line)
            k = d[0].head
            f = Field("export", (self.string(at[0][1], line), KINDB[k], self.sp[k].get(_atoms(d[0].items)[0][1], line)), raw, line)
            out["export"].append(f)
            return self.check_raw(f)
        if h == "start":
            at = _atoms(items)
            if len(at) != 1 or len(items) != 1:
                raise Bad("`(start N)` names one function", line)
            f = Field("start", self.sp["func"].get(at[0][1], line), raw, line)
            out["start"].append(f)
            return self.check_raw(f)
        if h == "elem":
            _, rest = self.id_of(items)
            flag, t, e = 1, 0, None
            if rest and isinstance(rest[0], tuple) and rest[0][1] == "declare":
                flag, rest = 3, rest[1:]
            elif rest and isinstance(rest[0], Node) and rest[0].head == "table":
                at = _atoms(rest[0].items)
                if len(at) != 1:
                    raise Bad("`(table N)` names one table", line)
                flag, t, rest = 2, self.sp["table"].get(at[0][1], line), rest[1:]
                if not rest or not isinstance(rest[0], Node):
                    raise Bad("`(table N)` in an element segment needs an offset after it", line)
            if flag != 3 and rest and isinstance(rest[0], Node):
                e, rest = self.offset(rest[0]), rest[1:]
                flag = 0 if flag == 1 else flag
            at = _atoms(rest)
            if len(at) != len(rest):
                raise Bad("an element segment of expressions is not in the subset; list function indices after `func`", line)
            if at and at[0][1] == "func":
                at = at[1:]
            elif flag != 0:
                raise Bad("write the functions after `func`: `(elem func 1 2)`", line)
            f = Field("elem", (flag, t, e, tuple(self.sp["func"].get(x, l) for l, x in at)), raw, line)
            out["elem"].append(f)
            return self.check_raw(f)
        if h == "data":
            _, rest = self.id_of(items)
            flag, mem, e = 1, 0, None
            if rest and isinstance(rest[0], Node) and rest[0].head == "memory":
                at = _atoms(rest[0].items)
                if len(at) != 1:
                    raise Bad("`(memory N)` names one memory", line)
                flag, mem, rest = 2, self.sp["memory"].get(at[0][1], line), rest[1:]
                if not rest or not isinstance(rest[0], Node):
                    raise Bad("`(memory N)` in a data segment needs an offset after it", line)
                if mem:
                    raise Bad("a memory other than 0 is not in the subset", line)
                flag = 1                                # memory 0 is the default: form 0, as wasm-tools writes it
            if rest and isinstance(rest[0], Node):
                e, rest = self.offset(rest[0]), rest[1:]
                flag = 0 if flag == 1 else flag
            if any(isinstance(x, Node) for x in rest):
                raise Bad("a data segment holds strings after its offset", line)
            data = b"".join(self.string(t, l) for l, t in _atoms(rest))
            f = Field("data", (flag, mem, e, data), raw, line)
            out["data"].append(f)
            return self.check_raw(f)
        if h == "@custom":
            at = _atoms(items)
            pl = [x for x in items if isinstance(x, Node)]
            if not at or len(pl) > 1:
                raise Bad('a custom section is `(@custom "name" (after code) "bytes")`', line)
            after = 11
            if pl:
                pa = _atoms(pl[0].items)
                key = f"{pl[0].head} {pa[0][1]}" if len(pa) == 1 else "?"
                names = {"before first": 0, "after last": 11, **{f"after {SEC[s]}": s for s in ORDER},
                         **{f"before {SEC[s]}": ([0] + ORDER)[ORDER.index(s)] for s in ORDER}}
                if key not in names:
                    raise Bad(f"`({pl[0].head} …)` is not a place; write `(after code)`, `(before first)`, ...", pl[0].line)
                after = names[key]
            customs.append(Field("custom", (self.string(at[0][1], line), b"".join(self.string(t, l) for l, t in at[1:]), after), line=line))
            return
        if h == "@datacount":
            if items:
                raise Bad("`(@datacount)` takes nothing", line)
            out["datacount"].append(Field("datacount", 0, line=line))
            return
        if h and h.startswith("@"):
            raise Bad(f"`({h} …)` is not read here: a module takes `(@custom …)` and `(@datacount)`, and a line may end with `(@bytes …)`", line)
        raise Bad(f"`({h} …)` is not a module field: type import func table memory global export start elem data", line)

    def import_desc(self, kind, rest, line):
        """(kind byte, description) of an imported func, table, memory or global, from the items after its id."""
        if kind == "func":
            idx, ft, _, more = self.typeuse(rest, line)
            if more:
                raise Bad("an imported function has only a type use", line)
            return 0, self.type_index(idx, ft, line, idx is not None and bool(ft[0] or ft[1]))
        if kind == "table":
            return 1, self.tabletype(rest, line)
        if kind == "memory":
            return 2, self.limits(_atoms(rest), line)
        return 3, self.globaltype(rest, line)

    def check_raw(self, f: Field):
        """A field's (@bytes …) must read as the field."""
        if f.raw is None:
            return
        r = R(f.raw)
        try:
            v = _field(f.kind, r) if f.kind != "start" else r.u()
        except Bad as ex:
            raise Bad(f"its `(@bytes …)` don't read: {ex}", f.line) from None
        if r.p != len(f.raw) or not _same(v, f.v):
            raise Bad("its `(@bytes …)` are another field; drop them for the canonical bytes", f.line)
        if f.raw == enc_field(f) if f.kind != "start" else f.raw == uleb(f.v):
            f.raw = None

    def string(self, tok, line) -> bytes:
        if tok.startswith("'"):
            raise Bad(f"a string takes double quotes: `\"{tok.strip(chr(39))}\"`", line)
        if not tok.startswith('"'):
            raise Bad(f"`{tok}` is not a string", line)
        return unstring(tok, line)

    def limits(self, at, line):
        if not 1 <= len(at) <= 2:
            raise Bad("limits are a minimum and maybe a maximum: `(memory 1)`, `(memory 1 2)`", line)
        v = [_int(t, l) for l, t in at]
        return (v[0], v[1] if len(v) == 2 else None)

    def tabletype(self, rest, line):
        at = _atoms(rest)
        if not at or at[-1][1] not in ("funcref", "externref"):
            raise Bad("a table is `(table MIN MAX? funcref)`", line)
        return (at[-1][1], self.limits(at[:-1], line))

    def globaltype(self, rest, line):
        if rest and isinstance(rest[0], Node) and rest[0].head == "mut":
            return (self.valtype(_atoms(rest[0].items)[0][1], line), 1)
        at = _atoms(rest[:1])
        if not at:
            raise Bad("a global is `(global i32 i32.const 0)` or `(global (mut i32) …)`", line)
        return (self.valtype(at[0][1], line), 0)

    def offset(self, nd: Node):
        if nd.head == "offset":
            return self.const_expr(nd.items, nd.line)
        return self.const_expr([nd], nd.line)

    def const_expr(self, items, line):
        f = Func(None)
        out = self.instrs(items, [], f, ctx=None)
        if any(i.op.imm in ("bt", "l", "lt") for i in out):
            raise Bad("a constant expression has no blocks or branches", line)
        return out

    # --- function bodies
    def body(self, f: Func, items, pn):
        ft = self.types[f.type] if f.type < len(self.types) else ((), ())
        loc = Names("local")
        for nm, i, l in pn:
            loc.define(nm, i, l)
        lraw, rest = None, [x for x in items if not _is_note(x)]
        while rest and isinstance(rest[0], Node) and rest[0].head in ("local", "@bytes") and (rest[0].head == "local" or f.lline):
            ln = rest.pop(0)
            if ln.head == "@bytes":                     # after the last `(local …)`: the declarations' bytes
                if lraw is not None:
                    raise Bad("one `(@bytes …)` holds all of a function's local declarations", ln.line)
                lraw = self.ann_bytes(ln)
                continue
            at = _atoms(ln.items)
            if at and at[0][1].startswith("$"):
                if len(at) != 2:
                    raise Bad("a named local has one type: `(local $x i32)`", ln.line)
                loc.define(at[0][1], len(ft[0]) + len(f.locals), ln.line)
                at = at[1:]
            f.locals += [self.valtype(t, ln.line) for _, t in at]
            f.lline = f.lline or ln.line
            bs = [x for x in ln.items if isinstance(x, Node) and x.head == "@bytes"]
            if bs:
                if lraw is not None:
                    raise Bad("one `(@bytes …)` holds all of a function's local declarations", ln.line)
                lraw = self.ann_bytes(bs[0])
        if lraw is not None:
            r = R(lraw)
            try:
                got, _ = _locals(r)
            except Bad as ex:
                raise Bad(f"the locals' `(@bytes …)` don't read: {ex}", f.lline) from None
            if r.p != len(lraw) or got != f.locals:
                raise Bad("the locals' `(@bytes …)` declare other locals", f.lline)
            f.locals_raw = None if lraw == enc_locals(f.locals) else lraw
        f.rest = None
        labels = []
        f.body = self.instrs(rest, labels, f, ctx=(loc, ft))
        if labels and f.rest is None:
            raise Bad(f"{len(labels)} block(s) not closed with `end`", f.line)

    def imm_from(self, op: Op, toks, line, labels, ctx):
        """The immediates of `op` from its operand atoms and nodes (consumed from the front of toks). Returns imm."""
        k = op.imm

        def atom():
            if toks and isinstance(toks[0], tuple) and toks[0][0] != "note":
                return toks.pop(0)[1]
            raise Bad(f"`{op.name}` needs an operand", line)

        def idx(space):
            t = atom()
            if space == "local":
                if ctx is None:
                    raise Bad("no locals here", line)
                return ctx[0].get(t, line)
            return self.sp[space].get(t, line)

        def label(t):
            if t.startswith("$"):
                for d, nm in enumerate(reversed(labels)):
                    if nm == t:
                        return d
                raise Bad(f"no open block is labelled `{t}`", line)
            return _int(t, line)

        def is_atom():
            return toks and isinstance(toks[0], tuple) and toks[0][0] != "note" and not toks[0][1][:1].isalpha() or \
                toks and isinstance(toks[0], tuple) and toks[0][0] != "note" and toks[0][1][:1] == "$"

        if k == "-":
            return ()
        if k == "bt":
            idx_, ft, pn, rest = self.typeuse([t for t in toks if isinstance(t, Node)][:0] + self._take_nodes(toks), line)
            if pn:
                raise Bad("a block's params have no names", line)
            if idx_ is None and not ft[0] and len(ft[1]) <= 1:
                return (ft[1][0] if ft[1] else "",)
            return (self.type_index(idx_, ft, line, bool(ft[0] or ft[1])),)
        if k == "l":
            return (label(atom()),)
        if k == "lt":
            ds = []
            while is_atom():
                ds.append(label(atom()))
            if not ds:
                raise Bad("`br_table` needs at least its default label", line)
            return (tuple(ds[:-1]), ds[-1])
        if k == "f":
            return (idx("func"),)
        if k == "loc":
            return (idx("local"),)
        if k == "glo":
            return (idx("global"),)
        if k in ("tab", "e", "d"):
            sp = {"tab": "table", "e": "elem", "d": "data"}[k]
            if k == "tab" and not is_atom():
                return (0,)
            return (idx(sp),)
        if k == "ci":
            t = idx("table") if is_atom() else 0
            idx_, ft, pn, _ = self.typeuse(self._take_nodes(toks), line)
            return (self.type_index(idx_, ft, line, bool(ft[0] or ft[1]) and idx_ is not None), t)
        if k == "sel":
            ts = []
            for n in self._take_nodes(toks):
                if n.head != "result":
                    raise Bad("`select` takes `(result t)`", line)
                ts += [self.valtype(t, line) for _, t in _atoms(n.items)]
            return (tuple(ts),)
        if k in NATURAL:
            o, a = 0, 1 << NATURAL[k]
            while toks and isinstance(toks[0], tuple) and toks[0][0] != "note" and re.match(r"(offset|align)=", toks[0][1]):
                key, _, v = toks.pop(0)[1].partition("=")
                if key == "offset":
                    o = _int(v, line)
                else:
                    a = _int(v, line)
                    if a & (a - 1) or not a:
                        raise Bad(f"`align={v}`: an alignment is a power of 2", line)
            return (a.bit_length() - 1, o)
        if k == "mem":
            if is_atom() and toks[0][1] in ("0", "$0"):
                toks.pop(0)
            return ()
        if k == "mm":
            while is_atom() and toks[0][1] == "0":
                toks.pop(0)
            return ()
        if k == "i32":
            return (_int(atom(), line, 32, signed=True),)
        if k == "i64":
            return (_int(atom(), line, 64, signed=True),)
        if k == "f32":
            return (_float(atom(), line, 32),)
        if k == "f64":
            return (_float(atom(), line, 64),)
        if k == "v16":
            shape = atom()
            if shape in ("f32x4", "f64x2"):
                n_, w = (4, 32) if shape == "f32x4" else (2, 64)
                return (b"".join(_float(atom(), line, w).to_bytes(w // 8, "little") for _ in range(n_)),)
            lanes = {"i8x16": (16, 8), "i16x8": (8, 16), "i32x4": (4, 32), "i64x2": (2, 64)}.get(shape)
            if lanes is None:
                raise Bad(f"`v128.const {shape}`: write the lanes as i8x16, i16x8, i32x4 or i64x2 integers, or f32x4 or f64x2 "
                          "numbers", line)
            n_, w = lanes
            vals = []
            for _ in range(n_):
                t = atom()
                v = _int(t, line, w, signed=t.startswith("-"))
                vals.append(v & ((1 << w) - 1))
            return (b"".join(v.to_bytes(w // 8, "little") for v in vals),)
        if k == "ln":
            v = _int(atom(), line)
            if v > 255:
                raise Bad(f"`{op.name} {v}`: a lane index is one byte", line)
            return (v,)
        if k == "ht":
            t = atom()
            if t not in ("func", "extern"):
                raise Bad("`ref.null` takes `func` or `extern`", line)
            return ({"func": 0x70, "extern": 0x6F}[t],)
        if k == "dm":
            d = idx("data")
            return (d,)
        if k == "et":
            a = atom()
            if is_atom():
                return (self.sp["elem"].get(atom(), line), self.sp["table"].get(a, line))
            return (self.sp["elem"].get(a, line), 0)
        if k == "tt":
            if not is_atom():
                return (0, 0)
            return (idx("table"), idx("table"))
        raise AssertionError(k)

    @staticmethod
    def _take_nodes(toks):
        out = []
        while toks and isinstance(toks[0], Node) and toks[0].head in ("type", "param", "result"):
            out.append(toks.pop(0))
        return out

    def op_named(self, name, line) -> Op:
        ops = table()[1].get(name)
        if not ops:
            new = table()[2].get("renamed", {}).get(name)
            m = re.fullmatch(r"([if](?:32|64))\.(\w+?)(_[su])?/([if](?:32|64))", name)
            if new is None and m:
                new = f"{m[1]}.{m[2]}_{m[4]}{m[3] or ''}"
            if new in table()[1]:
                raise Bad(f"`{name}` is the name from before 2019; write `{new}`", line)
            if name in ("offset", "align"):
                raise Bad(f"write `{name}=N` with no spaces, right after the load or store: `i32.load offset=8`", line)
            near = __import__("difflib").get_close_matches(name, list(table()[1]), 1)
            raise Bad(f"`{name}` is not an instruction in the table" + (f"; did you mean `{near[0]}`?" if near else ""), line)
        return ops[0]

    def instrs(self, items, labels, f: Func, ctx):
        """Read a sequence of instructions (flat or folded) into Ins; blocks push labels. Returns [Ins]."""
        out = []
        toks = list(items)
        while toks:
            t = toks.pop(0)
            if isinstance(t, tuple) and t[0] == "note":
                continue
            if isinstance(t, Node):
                if t.head == "@bytes":
                    if not out:
                        raise Bad("`(@bytes …)` follows the instruction whose bytes it holds", t.line)
                    self.set_raw(out[-1], self.ann_bytes(t), t.line)
                    continue
                if t.head == "@raw":
                    f.rest = self.ann_bytes(t)
                    if any(not (isinstance(x, tuple) and x[0] == "note") for x in toks):
                        raise Bad("`(@raw …)` holds the rest of the function's bytes, so it comes last", t.line)
                    return out
                out += self.folded(t, labels, f, ctx)
                continue
            line, name = t
            op = self.op_named(name, line)
            if name in ("block", "loop", "if"):
                lab = None
                if toks and isinstance(toks[0], tuple) and toks[0][0] != "note" and toks[0][1].startswith("$"):
                    lab = toks.pop(0)[1]
                ins = Ins(op, self.imm_from(op, toks, line, labels, ctx), line=line)
                out.append(ins)
                labels.append(lab)
                continue
            if name in ("end", "else"):
                if not labels:
                    raise Bad(f"`{name}` with no open block", line)
                if toks and isinstance(toks[0], tuple) and toks[0][0] != "note" and toks[0][1].startswith("$"):
                    l2 = toks.pop(0)[1]
                    if l2 != labels[-1]:
                        raise Bad(f"`{name} {l2}` closes the block labelled `{labels[-1] or '(none)'}`", line)
                if name == "end":
                    labels.pop()
                out.append(Ins(op, (), line=line))
                continue
            if op.name == "select" and toks and isinstance(toks[0], Node) and toks[0].head == "result":
                op = next(o for o in table()[1]["select"] if o.imm == "sel")
            out.append(Ins(op, self.imm_from(op, toks, line, labels, ctx), line=line))
        return out

    def set_raw(self, ins: Ins, raw: bytes, line):
        r = R(raw)
        try:
            got = read_ins(r)
        except Bad as ex:
            raise Bad(f"its `(@bytes …)` don't read: {ex}", line) from None
        if r.p != len(raw) or got.key() != ins.key():
            raise Bad("its `(@bytes …)` are another instruction; drop them for the canonical bytes", line)
        ins.raw = raw if raw != enc(ins) else None

    def folded(self, nd: Node, labels, f, ctx):
        """A folded instruction `(op imm… folded…)`, `(block …)`, `(if … (then …) (else …))`."""
        name, line = nd.head, nd.line
        if name is None:
            raise Bad("an empty `( )`", line)
        op = self.op_named(name, line)
        toks = [x for x in nd.items if not (isinstance(x, tuple) and x[0] == "note")]
        if name in ("block", "loop"):
            lab = toks.pop(0)[1] if toks and isinstance(toks[0], tuple) and toks[0][1].startswith("$") else None
            head = Ins(op, self.imm_from(op, toks, line, labels, ctx), line=line)
            labels.append(lab)
            inner = self.instrs(toks, labels, f, ctx)
            labels.pop()
            return [head] + inner + [Ins(self.op_named("end", line), (), line=line)]
        if name == "if":
            lab = toks.pop(0)[1] if toks and isinstance(toks[0], tuple) and toks[0][1].startswith("$") else None
            imm = self.imm_from(op, toks, line, labels, ctx)
            cond, then, els = [], None, None
            for x in toks:
                if isinstance(x, Node) and x.head == "then":
                    then = x
                elif isinstance(x, Node) and x.head == "else":
                    els = x
                elif then is None:
                    cond.append(x)
                else:
                    raise Bad("after `(then …)` only `(else …)` may follow", line)
            if then is None:
                raise Bad("a folded `if` needs `(then …)`", line)
            out = self.instrs(cond, labels, f, ctx) + [Ins(op, imm, line=line)]
            labels.append(lab)
            out += self.instrs(then.items, labels, f, ctx)
            if els is not None:
                out.append(Ins(self.op_named("else", els.line), (), line=els.line))
                out += self.instrs(els.items, labels, f, ctx)
            labels.pop()
            return out + [Ins(self.op_named("end", line), (), line=line)]
        if op.name == "select" and any(isinstance(x, Node) and x.head == "result" for x in toks):
            op = next(o for o in table()[1]["select"] if o.imm == "sel")
        imm = self.imm_from(op, toks, line, labels, ctx)
        raw = None
        if toks and isinstance(toks[0], Node) and toks[0].head == "@bytes":
            raw = toks.pop(0)
        if any(isinstance(x, tuple) for x in toks):
            raise Bad(f"`{toks[0][1]}`: too many operands for `{name}`", line)
        ins = Ins(op, imm, line=line)
        out = self.instrs(toks, labels, f, ctx) + [ins]
        if raw is not None:
            self.set_raw(ins, self.ann_bytes(raw), line)
        return out


def _same(a, b) -> bool:
    if isinstance(a, Ins) and isinstance(b, Ins):
        return a.key() == b.key()
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    return a == b


def read_body(lines):
    """lines: [(file line, text)], the body between <ilk-mc> and </ilk-mc>, element lines left out.
    Returns (module bytes or None, [(unit index, file line)] of every unit in text order, [(line, error)], [(line, note)])."""
    toks, errs = _tokens(lines)
    if errs:
        return None, [], errs, []
    try:
        nodes = _tree(toks)
    except Bad as ex:
        return None, [], [(ex.at or 1, str(ex))], []
    rd = Reader(nodes)
    m = None
    try:
        m = rd.read()
    except Bad as ex:
        rd.errs.append((ex.at if isinstance(ex.at, int) else 1, str(ex)))
    if rd.errs or m is None:
        return None, [], sorted(set(rd.errs)), rd.notes
    b = encode(m)
    try:
        m2 = decode(b)
    except Bad as ex:
        return None, [], [(lines[0][0] if lines else 1, f"the module does not encode: {ex}")], rd.notes
    us = units(m2)
    # the file line of each unit, in text order: m's units in the same order
    src = [_unit_line(u) for u in units(m)]
    return b, src, [], rd.notes


def _unit_line(u) -> int:
    if isinstance(u, tuple):
        tag, f = u
        return f.line if tag == "func" else f.lline or f.line if tag == "locals" else f.line
    return u.line


KINDS = {"h": "header", "s": "section frame", "f": "field", "l": "locals", "x": "instruction", "r": "unread", "c": "custom"}


def cmd_words(module: bytes, args) -> int:
    """`ilk words LISTING.ilk.wasm.htm [--kinds] [-o OUT.wasm]`: the module's bytes, one span per line in byte order
    (with --kinds, its kind letter after it: KINDS), or with -o the module written to OUT."""
    if "-o" in args:
        out = args[args.index("-o") + 1]
        Path(out).write_bytes(module)
        print(f"{out}: {len(module)} bytes")
        return 0
    spans = []
    encode(decode(module), spans)
    for a, n, k, _ in spans:
        if n:
            h = module[a:a + n].hex()
            print(f"{h} {k}" if "--kinds" in args else h)
    return 0
