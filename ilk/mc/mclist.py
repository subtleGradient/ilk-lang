#!/usr/bin/env python3
"""mclist: machine-code listings (<col>.ilk.<isa>.htm), words <-> text, exactly. Stdlib only; Python 3.11+ (tomllib).

The extension names the isa: <name>.ilk.a64.htm (below) or <name>.ilk.wasm.htm (a WebAssembly module in the text format; its
convention is ilk/mc/wasm.py's docstring, and it shares the header, elements, errors and commands here).

Design: proto/notes/ilk-mc-listing-design.md. The encoding table is ilk/mc/a64.toml (one table, two interpreters: this
file and the viewer ilk-mc.js; no per-instruction code here). To write a listing, read AUTHORING.md
beside this file, start from this and run `ilk fmt FILE`:

  <ilk-mc>
  // adds one
  add x0, x0, #1
  ret

The convention, written once:

  file       <col>.ilk.a64.htm beside the cell (impl/<tier>/). Six fixed header lines, then one <ilk-mc> body, then
             `</ilk-mc>` and one newline: UTF-8, LF, no blank lines, no indentation, no trailing spaces.
  body line  one per word, in this canonical order around a word: notes, its label, its annotations, the word:
               L<n>:                         a label, numbered in address order; only branch/adr targets get one
               add x0, x1, #7                an instruction in standard Arm assembly (spellings: the table's `asm`)
               .float <decimal>  .word 0x…   a data word ($d): .float when the shortest decimal reads back as the same
                                             float32 (normal floats, no exponent), else .word and 8 hex digits
               .inst 0x<8 hex>               a code word the table has no spelling for
               <ilk-note>T</ilk-note>  <ilk-inv name="N">T</ilk-inv>  <ilk-region name="N" access="r|w|rw">T</ilk-region>
                                             one element per line; T escapes only < > & as &lt; &gt; &amp;
  canonical  every word has exactly one spelling: what GNU `objdump -d` prints, except that
               - a target in the cell is a label, and any other is `.+8` or `.-8`, counted from the instruction itself;
               - numbers are decimal and have no comment after them. A logical mask and a `mov` of a shifted half are hex;
               - an fmov number is short: `#1.0`;
               - where Arm ignores bits that are set (`dup` from a register, a mask in `and`), several words would read alike:
                 only the one an assembler makes is spelled, and the others are `.inst`;
               - a load or store whose result Arm leaves unpredictable (`ldr x0, [x0], #8`, `ldp x1, x1, [x0]`) is `.inst`;
               - data is .float or .word by the rule above (objdump shows .word).
             Arm's preferred aliases are kept (`mov`, `cmp`, `lsl`, `mul`, `csetm`): each reads back as the one word that
             prints that way, so `mov x0, x1` is ORR, `mov x0, sp` is ADD and `mov x0, #5` is MOVZ, as in an assembler.
  reading    `parse` (so `ilk fmt`) is lenient: any spacing and letter case, `#` or not, hex or decimal, `//` comments (they become
             notes), any label names in any order, any alias that names the same word, and a missing header. It never guesses:
             a line is one word or an error. What two assemblers read differently is an error (`;`, `b #8`, `#010`).
             `read_listing` (so check, build, prove, words) takes the canonical text only: a diff shows only real changes.
  <ilk-gen>  the experimental generator wrapper (proto/notes/ilk-mc-hello.md): a line `<ilk-gen use="N" attr="v"...>` and
             a line `</ilk-gen>` around generated body lines. The wrapped lines are the words. `ilk fmt` keeps the wrapper and
             does not run generators (the experiment's tooling does); `ilk list --accept` drops it.
  exact      render(words) -> text -> read -> words is the identity for every 32-bit word and both kinds.

API: render_listing / read_listing (text), parse (lenient, every error), write_cell / read_file / words_of (files), carry
(annotations onto new words), ListingError (str() is `file:line: message`, one line per error). Command line:

  python3 ilk/mc/mclist.py fmt [--check] PATH...    `ilk fmt`: rewrite each listing (or every listing under a folder) in the
                                                    canonical form, or report every error and change nothing
  python3 ilk/mc/mclist.py words FILE [--kinds]     the file's words, one hex per line (`ilk words` is this)
  python3 ilk/mc/mclist.py check FILE...            read each file strictly; exit 1 with file:line on a problem
"""
from __future__ import annotations

import functools
import os
import re
import struct
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                  # the repository: the viewer script is ROOT/ilk/mc/ilk-mc.js

COND = "eq ne cs cc mi pl vs vc hi ls ge lt gt le al nv".split()
ARR = {(0, 0): "8b", (1, 0): "16b", (0, 1): "4h", (1, 1): "8h", (0, 2): "2s", (1, 2): "4s", (0, 3): "1d", (1, 3): "2d"}
FARR = {(0, 0): "2s", (1, 0): "4s", (1, 1): "2d"}   # (Q, sz); (0, 1) is reserved
SHAPEK = {"ARR", "FARR", "Q", "QL"}
TARGETK = {"B26": 26, "B19": 19, "B14": 14, "ADR": 21}
KIND_BITS = {"ARR": "qz", "FARR": "qs", "Q": "q", "QL": "q", "VE": "MmHL", "ADR": "il", "B26": "i", "B19": "i", "B14": "i"}
CDN_TAG = "mc-v1"                       # placeholder pin; the viewer task fixes the real tag (changing it rewrites one line)
CDN = f"https://cdn.jsdelivr.net/gh/subtleGradient/ilk-lang@{CDN_TAG}/ilk/mc/ilk-mc.js"
STYLE = ("ilk-mc{display:block;white-space:pre;font-family:monospace}"
         "ilk-note,ilk-inv,ilk-region{color:#666}ilk-inv:before{content:'inv ' attr(name) ': '}"
         "ilk-region:before{content:'region ' attr(name) ' ' attr(access) ': '}")
TIER_ISA = {"aarch64": "a64"}           # a CPU tier's ISA, for the listing's file name and table. Other tiers have none yet.
LABEL = re.compile(r"([A-Za-z_.$][\w.$]*)\s*:\s*")
ELEMENT = re.compile(r'<(ilk-note|ilk-inv|ilk-region)((?:\s+[a-z]+="[A-Za-z0-9_.-]*")*)\s*>(.*)</\1>')
ATTRS = {"ilk-note": (), "ilk-inv": ("name",), "ilk-region": ("name", "access")}
GEN = re.compile(r'<ilk-gen use="[a-z0-9_]+"(?: [a-z]+="[^"<>&]*")*>')
OPEN = re.compile(r'<ilk-mc((?:\s+[a-z]+="[^"]*")*)\s*>')
HEADER = re.compile(r"<!doctype |<meta |<title>|<style>|<script ", re.I)     # what may stand above <ilk-mc>: `fmt` writes it
MAX_SHOWN = 40


def _wasmgate():
    import wasmgate                             # it imports this file
    return wasmgate


def _difflib():
    """Imported when an error or a rewrite needs it: reading a good listing is the fast path."""
    import difflib
    return difflib


class ListingError(Exception):
    """A listing the subset refuses. str() is `file:line: message`, one line for each error (`errors`: (line, message))."""

    def __init__(self, path, errors):
        more = [f"{path}: ... and {len(errors) - MAX_SHOWN} more errors"] if len(errors) > MAX_SHOWN else []
        super().__init__("\n".join([f"{path}:{n}: {m}" for n, m in errors[:MAX_SHOWN]] + more))
        self.path, self.errors, (self.line, self.msg) = str(path), errors, errors[0]


class Bad(ValueError):
    """An operand that does not read. `fix`: the nearest text that would, when there is one; "" when no
    other operand would do, so that no line is suggested. `sort`: the text is another
    sort of operand altogether (a number for a register), so another spelling of the instruction may be the one meant."""

    def __init__(self, msg, fix=None, sort=False):
        super().__init__(msg)
        self.fix, self.sort = fix, sort


# ------------------------------------------------------------------------------------------------ operands

def _sext(v: int, n: int) -> int:
    return v - (1 << n) if v >> (n - 1) else v


def number(s: str) -> int:
    """A decimal or 0x number. A leading zero is refused: some assemblers read it as octal."""
    if not re.fullmatch(r"[-+]?(0[xX][0-9a-fA-F]+|[0-9]+)", s):
        raise Bad(f"`{s}` is not a number", sort=True)
    if re.match(r"[-+]?0[0-9]", s):
        raise Bad(f"`{s}` starts with 0, which some assemblers read as octal", str(int(s)))
    return int(s, 16 if "x" in s.lower() else 10)


def ranged(s, lo, hi, step=1, also=""):
    x = number(s)
    if not lo <= x <= hi or (x - lo) % step:
        fix = min(hi, max(lo, x))
        raise Bad(f"`{s}` is not in {lo}..{hi}" + (f" in steps of {step}" if step > 1 else "") + also, str(fix - (fix - lo) % step))
    return x


REG31 = {"X": "xzr", "XS": "sp", "W": "wzr", "WS": "wsp"}
REGNAMES = {"lr": "x30", "fp": "x29", "ip0": "x16", "ip1": "x17"}


def reg(kind: str, r: int) -> str:
    return REG31[kind] if r == 31 and kind in REG31 else f"{kind[0].lower()}{r}"


def read_reg(kind: str, s: str) -> int:
    c, t = kind[0].lower(), REGNAMES.get(s.lower(), s.lower())
    if t == REG31.get(kind):
        return 31
    m = re.fullmatch(r"([a-z])([0-9]|[1-9][0-9])", t)
    top, a = 31 if c in "vds" else 30, "an" if c == "x" else "a"
    if m and m[1] == c and int(m[2]) <= top:
        return int(m[2])
    if t in ("sp", "wsp", "xzr", "wzr"):
        what = ("sp" if t in ("sp", "wsp") else "the zero register") + " can't be used here"
        raise Bad(f"`{s}`: " + (what if t[0] == c or t == "sp" else f"this operand is {a} {c} register"), REG31.get(kind), sort=True)
    if m and int(m[2]) <= top:
        raise Bad(f"`{s}`: this operand is {a} {c} register", f"{c}{m[2]}", sort=m[1] in "xwvdsqbh")
    if m and m[1] == c and c in "xw":
        raise Bad(f"there is no `{s}`: {c} registers are {c}0..{c}30 and {REG31[kind]}. Pick a free one, like {c}9", f"{c}9")
    raise Bad(f"`{s}` is not a register: this operand is {c}0..{c}{top}" + (f" or {REG31[kind]}" if kind in REG31 else ""), sort=True)


def width(e, v) -> int:
    """The bits of the entry's registers: its field F (0 = w), else the kind of its first register."""
    return (64 if v["F"] else 32) if "F" in e.pos else 64 if e.kinds[e.fields[0][0]][0] == "X" else 32


def _reg(kind):
    """A register operand. Kinds R and RS take their width from the field F; the first register read decides it."""
    if kind[0] != "R":
        return lambda e, v, l, c: reg(kind, v[l]), lambda e, v, l, s, c: {l: read_reg(kind, s)}

    def read(e, v, l, s, c):
        if "F" in v:
            return {l: read_reg(("X" if v["F"] else "W") + kind[1:], s)}
        w = s[:1].lower() == "w"
        return {"F": 0 if w else (1 << len(e.pos["F"])) - 1, l: read_reg(("W" if w else "X") + kind[1:], s)}
    return lambda e, v, l, c: reg(("X" if v["F"] else "W") + kind[1:], v[l]), read


def mask64(N, r, k):
    """The 64-bit logical immediate N:immr:imms (Arm's DecodeBitMasks), or None when reserved or when immr has bits that
    Arm ignores (several words would share the number)."""
    x = N << 6 | (~k & 63)
    es = 1 << (x.bit_length() - 1) if x else 0
    if es < 2 or k & (es - 1) == es - 1 or r >= es:
        return None
    e = (1 << (k & (es - 1)) + 1) - 1
    e = (e >> r | e << (es - r)) & ((1 << es) - 1)
    return sum(e << j for j in range(0, 64, es))


def mask_fields(v):
    """The one N:immr:imms whose mask64 is v, or None."""
    for es in (2, 4, 8, 16, 32, 64):
        e = v & ((1 << es) - 1)
        if sum(e << j for j in range(0, 64, es)) == v:
            ones = bin(e).count("1")
            if not 0 < ones < es:
                return None
            k = (~(2 * es - 1) & 63 | ones - 1) if es < 64 else ones - 1
            return next(((es >> 6, r, k) for r in range(es) if mask64(es >> 6, r, k) == v), None)
    return None


def fp8(i):
    x = (16 + (i & 15)) / 16 * 2.0 ** (((i >> 6 & 1 ^ 1) << 2 | i >> 4 & 3) - 3)
    return repr(-x if i >> 7 else x)


EXT = "uxtb uxth uxtw uxtx sxtb sxth sxtw sxtx".split()
SHIFT = "lsl lsr asr ror".split()
SIZES = "bhsd"


def _arr(q, sz):
    return f"{(8 << q) >> sz}{SIZES[sz]}"


def _read_arr(s, ok=lambda q, sz: True):
    at = {_arr(q, sz): (q, sz) for q in (0, 1) for sz in range(4) if ok(q, sz)}
    if s.lower() not in at:
        raise Bad(f"`.{s}` is not one of {', '.join('.' + a for a in at)}", "4s" if "4s" in at else next(iter(at)))
    return at[s.lower()]


def _pick(names, s, what, values=None):
    s = s.lower()
    if s not in names:
        raise Bad(f"`{s}` is not {what}: {' '.join(n for n in names if n)}")
    return names.index(s) if values is None else values[names.index(s)]


class Ctx:
    """Where a word stands: its offset, the labels by name, and the names by offset."""

    def __init__(self, at=0, by_name=None, by_offset=None):
        self.at, self.by_name, self.by_offset = at, by_name or {}, by_offset or {}


# A filter is (what a text may look like, words -> text, text -> fields, an example). The first gets (entry, fields, letter,
# ctx) and returns None when it has no text for these fields; the second gets the text after `letter` and returns the fields it fixes,
# seeing those that the operands to its left fixed. A field named with several letters is scratch: it joins two operands.
WORD, SIGNED, DOTTED = r"[^\s,.\[\]!]+", r"[^\s,\[\]!]+", r"[^\s,\[\]!]+"


def _dec(e, v, l, c):
    return str(v[l])


def _read_dec(e, v, l, s, c):
    return {l: ranged(s, 0, (1 << len(e.pos[l])) - 1)}


def _read_amount(e, v, l, s, c):
    x = number(s)
    if not 0 <= x <= 4:
        raise Bad(f"`{s}`: the number after an extension is a shift, 0..4, not something to add", "")
    return {l: x}


def _read_imm12(e, v, l, s, c):
    x = number(s)
    if x > 4095 and x % 4096 == 0 and x >> 12 < 4096:
        return {"i": x >> 12, "h": 1}
    if x < 0:
        other = {"add": "sub", "sub": "add", "cmp": "cmn"}.get(e.name.split(".")[0])
        raise Bad(f"`{s}` is below 0" + (f". Use `{other}` with {-x}" if other else ""), "")
    return {"i": ranged(s, 0, 4095, also=", or a multiple of 4096 up to 16773120"), "h": 0}


def _wide(e, v, l, c):
    x = v["i"] << 16 * v["h"]
    return hex(x) if v["h"] else str(x)


def _read_wide(e, v, l, s, c, invert=False):
    n = width(e, v)
    x = number(s)
    if not -(1 << (n - 1)) <= x < 1 << n:
        raise Bad(f"`{s}` does not fit in {n} bits")
    x &= (1 << n) - 1
    if invert:
        x ^= (1 << n) - 1
    for h in range(n // 16):
        if x >> 16 * h << 16 * h == x and x >> 16 * h < 65536:
            return {"i": x >> 16 * h, "h": h}
    if invert:
        x ^= (1 << n) - 1
    pieces = [(16 * h, x >> 16 * h & 65535) for h in range(n // 16) if x >> 16 * h & 65535]
    d = reg("X" if n == 64 else "W", v["d"])
    raise Bad(f"`{s}` needs more than one 16-bit piece. Write " + ", then ".join(
        f"`mov{'k' if j else ''} {d}, #{hex(y << sh if not j else y)}{f', lsl #{sh}' if j else ''}`" for j, (sh, y) in enumerate(pieces)), "")


def _notwide(e, v, l, c):
    n = width(e, v)
    x = v["i"] << 16 * v["h"] ^ (1 << n) - 1
    return hex(x) if v["h"] else str(_sext(x, n))


def _mask(e, v, l, c):
    x = mask64(v.get("N", 0), v["r"], v["k"])
    return None if x is None else hex(x & (1 << width(e, v)) - 1)


def _read_mask(e, v, l, s, c):
    x, n = number(s), width(e, v)
    f = None
    if -(1 << n - 1) <= x < 1 << n:
        x &= (1 << n) - 1
        f = mask_fields(x if n == 64 else x << 32 | x)
    if f is None:
        raise Bad(f"`{s}` is not a number this instruction can hold: one run of 1 bits, possibly repeated or wrapped around, "
                  f"not 0 and not all ones. Put it in a register first: `mov {'x' if n == 64 else 'w'}2, #...`", "")
    return dict(zip("Nrk", f)) if "N" in e.pos else dict(zip("rk", f[1:]))


def _one_piece(x, n):
    """Can one movz or movn make x? Then that is what `mov` means."""
    return any(y >> 16 * h << 16 * h == y and y >> 16 * h < 65536 for y in (x, x ^ (1 << n) - 1) for h in range(n // 16))


def _maskmov(e, v, l, c):
    s = _mask(e, v, l, c)
    return None if s is None or v["d"] != 31 and _one_piece(int(s, 16), width(e, v)) else s       # movz can't write sp


def _read_maskmov(e, v, l, s, c):
    try:
        f, n = _read_mask(e, v, l, s, c), width(e, v)
    except Bad as ex:
        raise Bad(str(ex), sort=True) from None     # the message about a plain `mov` says more
    if v["d"] != 31 and _one_piece(number(s) & (1 << n) - 1, n):
        raise Bad(f"`{s}` is a plain `mov`", sort=True)
    return f


def _scale(e, v):
    return (4 << bool(v["F"])) if "F" in e.pos else {"ldrb": 1, "strb": 1}[e.name[:4]]


def _read_scaled(e, v, l, s, c):
    return _scaled(_scale(e, v), e.kinds[l] == "S")(e, v, l, s, c)


def _read_unscaled(e, v, l, s, c):
    """`ldr x0, [x1, #-8]`: the offsets only the unscaled form holds."""
    x, k = number(s), _scale(e, v)
    if x >= 0 and x % k == 0:
        raise Bad(f"`{s}` is not in 0..{4095 * k} in steps of {k}", str(min(x, 4095 * k)))
    return {"i": ranged(s, -256, 255) & 511}


def _read_bitreg(e, v, l, s, c):
    if s[:1].lower() == "w":
        return {l: read_reg("W", s), "low": 1}
    return {l: read_reg("X", s)}


def _read_log2(e, v, l, s, c):
    k = 3 if v["F"] else 2
    if number(s) != k:
        raise Bad(f"`{s}`: the shift must match the size loaded or stored: {k}, or leave it out", str(k))
    return {}


def _imm5(i):
    """dup/ins imm5 -> (size, index), or None when reserved."""
    sz = (i & -i).bit_length() - 1
    return (sz, i >> sz + 1) if i & 15 else None


def _read_idx(e, v, l, s, c):
    sz = v["size"]
    return {"i": (ranged(s, 0, (16 >> sz) - 1) * 2 + 1) << sz}


def _el_shape(e, v, l, c):
    f = _imm5(v["i"])
    return _arr(v["q"], f[0]) if f and (f[0] < 3 or v["q"]) else None


def _read_el_shape(e, v, l, s, c):
    q, sz = _read_arr(s, lambda q, sz: sz < 3 or q)
    return {"q": q, "size": sz}


def _dup_shape(e, v, l, c):
    return _el_shape(e, v, l, c) if _imm5(v["i"]) and _imm5(v["i"])[1] == 0 else None


def _read_dup_shape(e, v, l, s, c):
    q, sz = _read_arr(s, lambda q, sz: sz < 3 or q)
    return {"q": q, "i": 1 << sz}


def _el_reg(e, v):
    return "X" if v["i"] & 15 == 8 else "W"


def _shl_size(i):
    return (i >> 3).bit_length() - 1 if i >> 3 else None


def _shl_shape(e, v, l, c):
    sz = _shl_size(v["i"])
    return _arr(v["q"], sz) if sz is not None and (sz < 3 or v["q"]) else None


def _lane(e, v, l, c):
    return f"v{v['M'] << 4 | v['m']}." + (f"d[{v['H']}]" if v["s"] else f"s[{v['H'] << 1 | v['L']}]")


def _read_lane(e, v, l, s, c):
    want = "sd"[v["s"]]
    m = re.fullmatch(r"(\w+)\.([a-zA-Z]+)\[(\w+)\]", s)
    if not m or m[2].lower() != want:
        raise Bad(f"`{s}` is not one element of a vector, like `v2.{want}[1]`", f"v2.{want}[1]")
    r, i = read_reg("V", m[1]), ranged(m[3], 0, 1 if v["s"] else 3)
    return {"M": r >> 4, "m": r & 15, "H": i if v["s"] else i >> 1, "L": 0 if v["s"] else i & 1}


COUNT = {7: 1, 10: 2, 6: 3, 2: 4}       # ld1/st1 opcode -> how many registers


def _list(e, v, l, c):
    n, t = COUNT[v["o"]] if "o" in v else 1, ARR[v["q"], v["z"]]
    return f"{{v{v['t']}.{t}" + (f"-v{(v['t'] + n - 1) % 32}.{t}" if n > 1 else "") + "}"


def _read_list(e, v, l, s, c):
    regs = [x.strip() for x in re.split(r",|-", s[1:-1])]
    got = []
    for x in regs:
        r, _, t = x.partition(".")
        if not t:
            raise Bad(f"`{x}` needs its shape, like `v0.4s`", s.replace(x, x + ".4s"))
        got.append((read_reg("V", r), _read_arr(t)))
    if len({t for _, t in got}) > 1:
        raise Bad(f"the registers of `{s}` have different shapes")
    first, t = got[0][0], _arr(*got[0][1])
    if "-" in s and len(got) != 2:
        raise Bad(f"`{s}`: write a range as `{{v0.16b-v3.16b}}`")
    n = (got[1][0] - first) % 32 + 1 if "-" in s else len(got)
    if "-" not in s and [r for r, _ in got] != [(first + j) % 32 for j in range(n)]:
        raise Bad(f"the registers of `{s}` must follow each other", f"{{v{first}.{t}-v{(first + n - 1) % 32}.{t}}}")
    if "-" in s and n == 1:
        raise Bad(f"`{s}` is one register: write `{{v{first}.{t}}}`", f"{{v{first}.{t}}}")
    if n > (4 if "o" in e.pos else 1):
        raise Bad(f"`{s}` names {n} registers; {'at most 4' if 'o' in e.pos else 'exactly 1'} here")
    return {"t": first, "q": got[0][1][0], "z": got[0][1][1], **({"o": {b: a for a, b in COUNT.items()}[n]} if "o" in e.pos else {})}


def _post(e, v, l, c):
    return str(COUNT[v["o"]] * 8 << v["q"] if "o" in v else 1 << v["z"])


def _read_post(e, v, l, s, c):
    if number(s) != int(_post(e, v, l, c)):
        raise Bad(f"`{s}`: the step must be the bytes moved, {_post(e, v, l, c)}", _post(e, v, l, c))
    return {}


def _offset(e, v, l):
    return _sext(v["i"] << 2 | v["l"], 21) if e.kinds[l] == "ADR" else _sext(v["i"], TARGETK[e.kinds[l]]) * 4


def _to(e, v, l, c):
    off = _offset(e, v, l)
    return c.by_offset.get(c.at + off, f".{off:+d}")


def _read_to(e, v, l, s, c):
    n = TARGETK[e.kinds[l]]
    if s in c.by_name:
        off = c.by_name[s] - c.at
    elif re.fullmatch(r"\.([-+][0-9]+)?", s):
        off = number(s[1:] or "0")
    elif re.fullmatch(r"[0-9]+[bf]", s):
        raise Bad(f"`{s}`: numbered labels are not read; name the label, like `loop:` and `b loop`")
    elif re.fullmatch(r"[-+]?[0-9]\w*", s):
        raise Bad(f"`{s}`: assemblers disagree on a bare number here (an address or a distance); use a label, or `.+8` for 8 bytes on", ".+8")
    else:
        near = [x for x in c.by_name if x.lower() == s.lower()] or _difflib().get_close_matches(s, c.by_name, 1, 0.8) or [""]
        raise Bad(f"no line `{s}:` in this listing: add it where the jump should land" + (f" (labels now: {', '.join(list(c.by_name)[:8])})" if c.by_name else ""), near[0])
    step, top = (1, 1 << 20) if n == 21 else (4, 1 << n + 1)
    if off % step or not -top <= off < top:
        raise Bad(f"`{s}` is {off} bytes away: " + ("not a whole number of instructions" if off % step else "too far"))
    return {"i": (off >> 2) & (1 << (n if step == 4 else 19)) - 1, **({"l": off & 3} if n == 21 else {})}


def _scaled(k, signed=False):
    def read(e, v, l, s, c):
        n = len(e.pos[l])
        lo, hi = (-(1 << n - 1), (1 << n - 1) - 1) if signed else (0, (1 << n) - 1)
        return {l: ranged(s, lo * k, hi * k, k) // k & (1 << n) - 1}
    return read


def _read_fp8(e, v, l, s, c):
    if not re.fullmatch(r"[-+]?[0-9]+(\.[0-9]*)?([eE][-+]?[0-9]+)?", s):
        raise Bad(f"`{s}` is not a decimal number", "1.0")
    i = next((i for i in range(256) if float(fp8(i)) == float(s)), None)
    if i is None:
        near = min(range(256), key=lambda i: abs(float(fp8(i)) - float(s)))
        raise Bad(f"`{s}` is not one of fmov's 256 numbers (n/16 times a power of two, 0.125 to 31 either side of zero)", fp8(near))
    return {"i": i}


def _read_width(e, v, l, s, c):
    return {"k": v["r"] + ranged(s, 1, max(1, width(e, v) - v["r"])) - 1}


_INV = [COND[i ^ 1] for i in range(14)]
FILTERS = {
    "dec": (SIGNED, _dec, _read_dec, "1"),
    "amount": (SIGNED, _dec, _read_amount, "1"),
    "imm12": (SIGNED, lambda e, v, l, c: str(v["i"]) if v["h"] == 0 else None, _read_imm12, "1"),
    "wide": (SIGNED, _wide, _read_wide, "1"),
    "notwide": (SIGNED, _notwide, lambda *a: _read_wide(*a, invert=True), "-1"),
    "mask": (SIGNED, _mask, _read_mask, "0xff"),
    "maskmov": (SIGNED, _maskmov, _read_maskmov, "0x1ff00ff"),
    "left": (SIGNED, lambda e, v, l, c: str(width(e, v) - 1 - v["k"]),
             lambda e, v, l, s, c: {"k": width(e, v) - 1 - ranged(s, 1, width(e, v) - 1)}, "2"),
    "lsb": (SIGNED, lambda e, v, l, c: str(width(e, v) - v["r"]), lambda e, v, l, s, c: {"r": width(e, v) - ranged(s, 1, width(e, v) - 1)}, "4"),
    "plus1": (SIGNED, lambda e, v, l, c: str(v["k"] + 1), lambda e, v, l, s, c: {"k": ranged(s, 1, v["r"]) - 1}, "1"),
    "width": (SIGNED, lambda e, v, l, c: str(v["k"] - v["r"] + 1) if v["k"] >= v["r"] else None, _read_width, "1"),
    "x8": (SIGNED, None, None, "8"),                        # signed or not by the field's kind: filled in by Hole
    "x16": (SIGNED, lambda e, v, l, c: str(16 * v[l]), _scaled(16), "16"),
    "x2": (SIGNED, lambda e, v, l, c: str(2 * v[l]), _scaled(2), "2"),
    "x4": (SIGNED, lambda e, v, l, c: str(4 * v[l]), _scaled(4), "4"),
    "scaled": (SIGNED, lambda e, v, l, c: str(_scale(e, v) * (_sext(v[l], len(e.pos[l])) if e.kinds[l] == "S" else v[l])), _read_scaled, "16"),
    "unscaled": (SIGNED, lambda e, v, l, c: None if _sext(v["i"], 9) % _scale(e, v) == 0 and v["i"] < 256 else str(_sext(v["i"], 9)), _read_unscaled, "-8"),
    "log2": (SIGNED, lambda e, v, l, c: "3" if v["F"] else "2", _read_log2, "2"),
    "bitreg": (WORD, lambda e, v, l, c: reg("X" if v["b"] > 31 else "W", v[l]), _read_bitreg, "w0"),
    "bit": (SIGNED, _dec, lambda e, v, l, s, c: {l: ranged(s, 0, 31 if v.get("low") else 63)}, "0"),
    "fp8": (DOTTED, lambda e, v, l, c: fp8(v["i"]), _read_fp8, "1.0"),
    "shift": (WORD, lambda e, v, l, c: SHIFT[v[l]], lambda e, v, l, s, c: {l: _pick(SHIFT, s, "a shift")}, "lsl"),
    "extx": (WORD, lambda e, v, l, c: EXT[v[l]] if v[l] & 3 == 3 else None,
             lambda e, v, l, s, c: {l: _pick(["uxtx", "sxtx"], s, "an extension of an x register", (3, 7))}, "uxtx"),
    "extw": (WORD, lambda e, v, l, c: EXT[v[l]] if v[l] & 3 != 3 else None,
             lambda e, v, l, s, c: {l: _pick([x for x in EXT if x[-1] != "x"], s, "an extension of a w register", (0, 1, 2, 4, 5, 6))}, "uxtw"),
    "inv": (WORD, lambda e, v, l, c: COND[v[l] ^ 1], lambda e, v, l, s, c: {l: _pick(_INV, {"hs": "cs", "lo": "cc"}.get(s.lower(), s), "a condition")}, "lt"),
    "w": (WORD, lambda e, v, l, c: reg("W", v[l]), lambda e, v, l, s, c: {l: read_reg("W", s)}, "w2"),
    "wx": (WORD, lambda e, v, l, c: reg(_el_reg(e, v), v[l]), lambda e, v, l, s, c: {l: read_reg(_el_reg(e, v), s)}, "w1"),
    "b": (WORD, lambda e, v, l, c: ("8b", "16b")[v["q"]], lambda e, v, l, s, c: {"q": _read_arr(s, lambda q, z: z == 0)[0]}, "16b"),
    "s": (WORD, lambda e, v, l, c: ("2s", "4s")[v["q"]], lambda e, v, l, s, c: {"q": _read_arr(s, lambda q, z: z == 2)[0]}, "4s"),
    "shT": (WORD, _shl_shape, _read_el_shape, "4s"),
    "shl": (SIGNED, lambda e, v, l, c: str(v["i"] - (8 << _shl_size(v["i"]))),
            lambda e, v, l, s, c: {"i": (8 << v["size"]) + ranged(s, 0, (8 << v["size"]) - 1)}, "1"),
    "dupT": (WORD, _dup_shape, _read_dup_shape, "4s"),
    "elT": (WORD, _el_shape, _read_el_shape, "4s"),
    "el": (WORD, lambda e, v, l, c: SIZES[_imm5(v["i"])[0]] if _imm5(v["i"]) else None,
           lambda e, v, l, s, c: {"size": _pick(list(SIZES), s, "an element size")}, "s"),
    "idx": (WORD, lambda e, v, l, c: str(_imm5(v["i"])[1]), _read_idx, "0"),
    "lane": (r"[^\s,\[\]]+\[[^\s,\[\]]*\]", _lane, _read_lane, "v2.s[1]"),
    "list": (r"\{[^{}]*\}", _list, _read_list, "{v0.16b}"),
    "post": (SIGNED, _post, _read_post, "16"),
    "to": (DOTTED, _to, _read_to, ".+8"),
    "C": (WORD, lambda e, v, l, c: COND[v[l]], lambda e, v, l, s, c: {l: _pick(COND, {"hs": "cs", "lo": "cc"}.get(s.lower(), s), "a condition")}, "lt"),
    "ARR": (WORD, lambda e, v, l, c: ARR[v["q"], v["z"]], lambda e, v, l, s, c: dict(zip("qz", _read_arr(s))), "4s"),
    "FARR": (WORD, lambda e, v, l, c: FARR.get((v["q"], v["s"])),
             lambda e, v, l, s, c: (lambda a: {"q": a[0], "s": a[1] - 2})(_read_arr(s, lambda q, z: z == 2 or z == 3 and q)), "4s"),
}


def _filter(e, l, name):
    """The filter of `{l}` or `{l:name}` in entry e's templates."""
    kind = e.kinds.get(l, "")
    if name == "x8":
        signed = kind == "S"
        return (SIGNED, lambda e, v, l, c: str(8 * (_sext(v[l], len(e.pos[l])) if signed else v[l])), _scaled(8, signed), "16" if signed else "8")
    if name:
        return FILTERS[name]
    if kind in FILTERS:
        return FILTERS[kind]
    if kind == "S":
        return (SIGNED, lambda e, v, l, c: str(_sext(v[l], len(e.pos[l]))), _scaled(1, True), "8")
    if kind[:1] in "XWVDR" or kind == "SR":
        return (WORD, *_reg(kind), None)
    return FILTERS["dec"]


# ------------------------------------------------------------------------------------------------ the table

def _squeeze(s: str) -> str:
    """A line or a template without the spacing and `#` that carry nothing."""
    s = re.sub(r"\s+", " ", re.sub(r"(?<=[\s,A-Za-z])#\s*(?=[-+]?[0-9\0])", " ", s)).strip()     # \0: a template's hole
    return re.sub(r" ?([,\]}!]) ?|([\[{]) ", r"\1\2", s)


def _shape(s: str) -> tuple:
    """What a line and a template must share before a regex is worth compiling: the commas outside braces, and a final `!`."""
    return re.sub(r"\{[^{}]*\}", "", s).count(","), s.endswith("!")


class Conds:
    """`l=N l!=@m l<@m+N ...`: all must hold."""

    def __init__(self, text):
        self.all = []
        for t in text.split():
            m = re.fullmatch(r"(\w)(=|!=|<|>)(?:(\d+)|@(\w)(?:\+(\d+))?)", t)
            if not m:
                raise ValueError(f"bad condition {t}")
            self.all.append((m[1], m[2], m[4], int(m[3] or m[5] or 0)))

    def holds(self, v):
        for l, op, ref, n in self.all:
            a, b = v[l], (v[ref] if ref else 0) + n
            if not (a == b if op == "=" else a != b if op == "!=" else a < b if op == "<" else a > b):
                return False
        return True


class Form:
    """One spelling of an entry: conditions and a template."""
    HOLE = re.compile(r"\{(\w)(?::(\w+))?\}")

    def __init__(self, e, text):
        conds, _, self.template = text.partition("=> ")
        self.e, self.conds = e, Conds(conds)
        self.op = re.match(r"\w+", self.template)[0]
        parts = self.HOLE.split(self.template)              # literal, letter, filter, literal, ...
        self.lits, self.holes = parts[0::3], [(l, _filter(e, l, f)) for l, f in zip(parts[1::3], parts[2::3])]
        self._rx = None
        self.shape = _shape(self.template)

    @property
    def rx(self):
        if self._rx is None:
            marks = [re.sub(r"(?<=[ ,])(\d+)(?!\d|\\\.)", lambda m: f"(?:{m[1]}|0x{int(m[1]):x})", re.escape(x))      # `lsl #12` has a number in it
                     for x in _squeeze("\0".join(self.lits)).split("\0")]
            out = marks[0]
            for (_, f), lit in zip(self.holes, marks[1:]):
                out += f"({f[0]})" + lit
            self._rx = re.compile(out, re.I)
        return self._rx

    def render(self, v, c):
        out = [self.lits[0]]
        for (l, f), lit in zip(self.holes, self.lits[1:]):
            s = f[1](self.e, v, l, c)
            if s is None:
                return None
            out += [s, lit]
        return "".join(out)

    def fields(self, texts, c):
        """The fields that operand texts give, or Bad with `.hole`, the index of the operand at fault."""
        v = {}
        for k, ((l, f), s) in enumerate(zip(self.holes, texts)):
            try:
                for a, x in f[2](self.e, v, l, s, c).items():
                    if v.setdefault(a, x) != x:
                        same = [x for (_, g), x in zip(self.holes[:k], texts) if g is f]
                        raise Bad(f"`{s}` does not match the operand before it", same[-1] if same else None)
            except Bad as ex:
                ex.hole = k
                raise
        return v

    def close(self, v):
        """The word of these fields once the conditions have supplied the rest, or None when one does not hold."""
        v = {a: x for a, x in v.items() if len(a) == 1}
        for l, op, ref, n in self.conds.all:
            if op == "=" and (not ref or ref in v):
                v.setdefault(l, (v[ref] if ref else 0) + n)
        if set(v) != set(self.e.pos):
            raise ValueError(f"{self.e.name}: `{self.template}` leaves {sorted(set(self.e.pos) ^ set(v))} open")
        if not self.conds.holds(v):
            return None
        return self.e.pack(v)

    def example(self, texts, c):
        """This form as a line that reads, with the author's own operands wherever they fit. None when it can't be made."""
        out, j, n = [], 0, 0
        for l, f in self.holes:
            kind = self.e.kinds.get(l, "")
            default = next(iter(c.by_name), f[3]) if f is FILTERS["to"] else f[3] or reg("X" + kind[1:] if kind[0] == "R" else kind, n)
            if f is FILTERS["list"]:            # `ld1 v0.4s, ...` without its braces
                texts = re.sub(r"(?<!\S)(v\d+) (\d+[bhsd])(?!\S)", r"{\1.\2}", " ".join(texts)).split(" ")
            n += f[3] is None
            best = None
            for jj in range(j, len(texts)):
                fix = texts[jj]
                for _ in range(2):
                    try:
                        self.fields(out + [fix], c)
                        best = (jj + 1, fix)
                        break
                    except Bad as ex:
                        if ex.fix == "":
                            return None
                        if ex.fix is None or ex.fix == fix or jj > j:
                            break
                        fix = ex.fix
                if best:
                    break
            if best is None:
                try:
                    self.fields(out + [default], c)
                except Bad as ex:
                    if ex.fix is None:
                        return None
                    default = ex.fix
                best = (j, default)
            j = best[0]
            out.append(best[1])
        try:
            w = self.close(self.fields(out, c))
        except Bad:
            return None
        return None if w is None else "".join(a + b for a, b in zip(self.lits, out + [""]))


class Enc:
    """One table entry, compiled. `pats` has one (mask, value) per combination of its `where` values."""

    def __init__(self, o: dict, kinds: dict):
        self.name, self.cls = o["name"], o.get("class", "")
        self.arm = o.get("arm", "").split()
        self.lean = o.get("lean", "")
        self.program = o.get("use") == "program"
        bits = o["pat"].replace(" ", "")
        if len(bits) != 32:
            raise ValueError(f"{self.name}: pattern is {len(bits)} bits")
        self.mask = sum(1 << (31 - k) for k, c in enumerate(bits) if c in "01")
        self.val = sum(1 << (31 - k) for k, c in enumerate(bits) if c == "1")
        self.pos: dict = {}
        for k, c in enumerate(bits):
            if c not in "01":
                self.pos.setdefault(c, []).append(31 - k)          # MSB first
        self.fields = []
        used: set = set()
        for tok in o["f"].split():
            letter, kind = tok.split(":")
            if kind not in kinds:
                raise ValueError(f"{self.name}: unknown kind {kind}")
            got = set(KIND_BITS.get(kind, letter))
            if used & got or not got <= set(self.pos):
                raise ValueError(f"{self.name}: field {tok} reads a bit twice or a letter the pattern lacks")
            used |= got
            self.fields.append((letter, kind))
        if used != set(self.pos):
            raise ValueError(f"{self.name}: pattern letters {sorted(set(self.pos) - used)} are read by no field")
        self.kinds = dict(self.fields)
        self.where = []
        for tok in o.get("where", "").split():
            letter, vs = tok.split("=")
            self.where.append((letter, [int(v) for v in vs.split(",")]))
            if letter not in self.pos or any(v >> len(self.pos[letter]) for v in self.where[-1][1]):
                raise ValueError(f"{self.name}: bad where {tok}")
        subs = [(self.mask, self.val)]
        for letter, values in self.where:
            nxt = []
            for m, v in subs:
                for x in values:
                    bits_ = self.pos[letter]
                    mm, vv = m, v
                    for j, b in enumerate(bits_):
                        mm |= 1 << b
                        vv |= ((x >> (len(bits_) - 1 - j)) & 1) << b
                    nxt.append((mm, vv))
            subs = nxt
        self.pats = subs
        self._undef, self.asm = o.get("undef", ()), o.get("asm", ())

    @functools.cached_property                  # a listing uses a few dozen entries; the others stay text
    def undef(self):
        return [Conds(x) for x in self._undef]

    @functools.cached_property
    def forms(self):
        return [Form(self, x) for x in self.asm]

    def unpack(self, w: int) -> dict:
        """{pattern letter: value}."""
        out = {}
        for letter, bits in self.pos.items():
            v = 0
            for b in bits:
                v = v << 1 | w >> b & 1
            out[letter] = v
        return out

    def pack(self, v: dict) -> int:
        w = self.val
        for letter, bits in self.pos.items():
            for j, b in enumerate(reversed(bits)):
                w |= (v[letter] >> j & 1) << b
        return w

    def undefined(self, v) -> bool:
        return any(u.holds(v) for u in self.undef)

    def spell(self, v, c) -> "str | None":
        """The canonical line of these fields, or None when Arm has no spelling for them."""
        if self.undefined(v):
            return None
        for f in self.forms:
            if f.conds.holds(v) and (s := f.render(v, c)) is not None:
                return s
        return None


class Isa:
    """A table compiled for use: decode, spell, read, and the load-time checks (entries are disjoint; every non-fixed
    bit is in exactly one field)."""

    def __init__(self, path: Path):
        d = tomllib.loads(Path(path).read_text(encoding="utf-8"))
        self.path, self.missing, self.instead = Path(path), d.get("missing", {}), d.get("instead", {})
        self.instead |= {"b" + x: "b." + x for x in COND + ["hs", "lo"]}
        self.encs = [Enc(o, d["kind"]) for o in d["op"]]
        names = [e.name for e in self.encs]
        if len(set(names)) != len(names):
            raise ValueError(f"{path}: duplicate entry names")
        self.pats = sorted(((m, v, e) for e in self.encs for m, v in e.pats), key=lambda t: -bin(t[0]).count("1"))
        for i, (m1, v1, e1) in enumerate(self.pats):
            for m2, v2, e2 in self.pats[i + 1:]:
                if e1 is not e2 and v1 & m2 & m1 == v2 & m1 & m2:
                    raise ValueError(f"{path}: {e1.name} and {e2.name} match the same word")
        self.by_mask: dict = {}                 # mask -> {value: entry}: one lookup per distinct mask
        for m, v, e in self.pats:
            self.by_mask.setdefault(m, {})[v] = e
        self._ops_of: dict = {}                 # a spelling's first name -> [(entry, index of the form)]
        for e in self.encs:
            for k, text in enumerate(e.asm):
                self._ops_of.setdefault(re.match(r"\w+", text.partition("=> ")[2])[0], []).append((e, k))

    @functools.cached_property
    def by_op(self) -> dict:
        """Every spelling's first name -> its forms. For explaining errors; `_forms` is enough to read a line."""
        return {op: self._forms(op) for op in self._ops_of}

    def _forms(self, op) -> list:
        return [e.forms[k] for e, k in self._ops_of.get(op, ())]

    def decode(self, w: int):
        """(entry, {pattern letter: value}) or None for a word outside the table."""
        for m, at in self.by_mask.items():
            if e := at.get(w & m):
                return e, e.unpack(w)
        return None

    def spell(self, w: int, c: Ctx) -> str:
        """A code word's one line."""
        d = self.decode(w)
        return d and d[0].spell(d[1], c) or f".inst 0x{w:08x}"

    def _tries(self, line: str, c: Ctx):
        """Every spelling of the table against one line: ({word: form}, the forms that fit, [(Bad, form, operand texts)])."""
        s = _squeeze(line)
        words, fit, errs, shape = {}, [], [], _shape(s)
        for f in self._forms(re.match(r"\w*", s)[0].lower()):
            m = f.rx.fullmatch(s) if f.shape == shape else None
            if not m:
                continue
            fit.append(f)
            try:
                w = f.close(f.fields(m.groups(), c))
            except Bad as ex:
                errs.append((ex, f, m.groups()))
                continue
            if w is not None:
                words[w] = f
        return words, fit, errs

    def read(self, line: str, c: Ctx) -> int:
        """One instruction line -> its word, or Bad. Every spelling in the table is tried; two that disagree are an error."""
        words, fit, errs = self._tries(line, c)
        if len(words) == 1:
            (w, f), = words.items()
            if not any(w & m == v for m, v in f.e.pats) or f.e.undefined(f.e.unpack(w)):
                v = f.e.unpack(w)
                if "p" in v and "t" in v and v["n"] in (v["t"], v.get("a")) and v["n"] != 31:     # a stepping load or store
                    r, does = v["n"], "loads over" if f.op.startswith("ld") else "stores"
                    raise Bad(f"this line steps the address in x{r} and also {does} the same register (w{r} is the low half of x{r}): use another register for the data")
                raise Bad("Arm leaves the result of this combination of operands undefined")
            return w
        if words:
            raise Bad("this line has more than one meaning: " + ", ".join(f"0x{w:08x} (`{self.spell(w, c)}`)" for w in words))
        raise Bad(self._explain(line, fit, errs, c))

    def _explain(self, line, fit, errs, c) -> str:
        """Why a line does not read, and the nearest lines that do."""
        s = _squeeze(line)
        op = re.match(r"\w*", s)[0].lower()
        if slip := self._slip(line, op, c):
            return slip
        forms = self.by_op.get(op, [])
        hint = self.missing.get(op, "")
        if not forms:
            near = _difflib().get_close_matches(s.split(" ")[0].lower(), self._ops(), 3, 0.5)
            return f"no instruction `{line.split()[0]}` in the table. " + (
                hint if hint else f"Nearest: {', '.join(f'`{x}`' for x in near)}" if near
                else "If the instruction is right, write its word as `.inst 0x…`")
        texts = [t for t in re.split(r"[ ,\[\]!]+(?![^{]*\})", re.sub(r"(?<=\w)\.(?=[a-zA-Z0-9]+\b)(?![^{]*\})", " ", s[len(op):])) if t] \
            if not errs else None
        if not errs:
            msg, tried = ("these operands don't go together" if fit else f"`{op}` is not written like this"), [(g, texts) for g in forms]
            if "," not in s and len(texts) > 1:
                msg = "put a comma between operands"
                hint = ""
        else:
            rank = lambda t: (t[0].hole, not t[0].sort)      # noqa: E731
            ex = max(errs, key=rank)
            msg, tried = str(ex[0]), [(g, list(got)) for x, g, got in errs if rank((x,)) == rank(ex) and ex[0].fix != ""]
            hint = hint if ex[0].sort else ""
        lines = []
        for g, got in tried:                    # as the tool would write it, so that the advice is canonical too
            x = g.example(got, c)
            if x and (y := self._canon(x, c)) and y not in lines:
                lines.append(y)
        if not errs:
            lines.sort(key=lambda x: -_difflib().SequenceMatcher(None, _squeeze(x), s).ratio())
        near = " or ".join(f"`{x}`" for x in lines[:1 if errs or hint else 3])
        return ". ".join(x.removesuffix(".") for x in (msg, hint, near and "Nearest: " + near) if x)

    def _slip(self, line, op, c) -> str:
        """The slips that a spelling's own error would explain badly: what is wrong, and the line that was meant. Or ""."""
        line = line.strip()
        reads = lambda x: self._canon(x, c)         # noqa: E731
        if (m := re.match(r"[\w.]+(,)", line)) and (y := reads(line[:m.start(1)] + " " + line[m.end():])):
            return f"no comma after the instruction's name: `{y}`"
        if line.endswith(",") and (y := reads(line.rstrip(" ,"))):
            return f"no comma at the end: `{y}`"
        if (m := re.match(r"b\s+\.(\w+\s.*)", line)) and (y := reads("b." + m[1])):
            return f"no space in the instruction's name: `{y}`"
        # words after a line that reads
        for k in reversed([m.start() for m in re.finditer(r"\s+", line)]):
            rest = line[k:].strip()
            if re.match(r"[#(<>=*!-]*\s*[A-Za-z]", rest) and not re.match(r"#?-?\d|(?:[xwvdsqbh]\d+|sp|[xw]zr|ls[lr]|asr|ror|[us]xt[bhwx])\b", rest, re.I) and (y := reads(line[:k])):
                return f"`{rest}` is not part of the instruction. A comment starts with `//`: `{y}  // {rest.lstrip('#(<>=*!- ')}`"
        # another name for it
        first = re.match(r"\s*(\w*)", line[len(op):])[1].lower()
        if op in self.instead and (op not in self.by_op or re.fullmatch(r"[xw](\d+|zr)|w?sp", first)):
            new = self.instead[op]
            y = reads(new + line[len(op):])
            what = f"`{op}` is for vector registers here" if op in self.by_op else f"no instruction `{op}`"
            return f"{what}: write `{y or new}`" + ("" if y else " and its operands")
        # one operand too many
        head, comma, last = line.rpartition(",")
        last = last.strip()
        other = {"add": "sub", "sub": "add"}.get(op)
        if other and (m := re.fullmatch(r"#?\s*-(\w+)", last)) and (y := reads(f"{other}{head[len(op):]}, #{m[1]}")):
            return f"`{last}` is below 0: write `{y}`"
        if comma and "[" not in line and re.fullmatch(r"#?-?(0[xX])?[0-9a-fA-F]+|[xw]\d+", last) and (y := reads(head)):
            d = re.match(r"\w+\s+(\w+)", line)
            two = reads(f"{op} {d[1]}, {d[1]}, {last}") if d and op in ("add", "sub", "mul", "and", "orr", "eor") else None
            return f"one operand too many: `{last}`. " + (f"Use two lines: `{y}`, then `{two}`" if two else f"Without it: `{y}`")
        # x and w registers mixed, or the other width
        if re.search(r"\[\s*\w+\s*,\s*w\d+\s*\]", line) and (y := reads(re.sub(r"\]", ", uxtw]", line, count=1))):
            return f"a w register as an index needs `uxtw`: `{y}`"
        regs = list(re.finditer(r"\b([xw])(\d+|zr)\b", line, re.I))
        if regs and not self._tries(line, c)[0]:
            def turn(want):                         # want: the letter for register k
                out = line
                for k, m in reversed(list(enumerate(regs))):
                    out = out[:m.start(1)] + want(k, m[1].lower()) + out[m.end(1):]
                return out
            d = regs[0][1].lower()                  # the destination's width first: that is what the author asked for
            for want in (lambda k, r: d, lambda k, r: r if k else "xw"[r == "x"], lambda k, r: "w" if k else "x", lambda k, r: "x" if k else "w",
                         lambda k, r: "w", lambda k, r: "x"):
                if y := reads(turn(want)):
                    return f"x and w registers are the wrong way round or mixed here (w0 is the low half of x0): `{y}`"
        return ""

    def _canon(self, x, c):
        words = self._tries(x, c)[0]
        s = self.spell(*words, c) if len(words) == 1 else ".inst"
        return None if s.startswith(".inst") else s

    def _ops(self):
        return sorted({re.match(r"[\w.]+", re.sub(r"\{c\}", x, f.template))[0]
                       for fs in self.by_op.values() for f in fs for x in (COND if "{c}" in f.template.split(" ")[0] else [""])} | set(self.missing))


_ISAS: dict = {}


def isa(name: str = "a64") -> Isa:
    if name not in _ISAS:
        p = HERE / f"{name}.toml"
        if not p.is_file():
            raise KeyError(f"no encoding table for isa {name} (ilk/mc/{name}.toml)")
        _ISAS[name] = Isa(p)
    return _ISAS[name]


# ------------------------------------------------------------------------------------------------ words -> text

def f32(w: int):
    """The shortest decimal that reads back as this float32, for normal floats without an exponent; else None."""
    if ((w >> 23) & 255) in (0, 255):
        return None
    x = struct.unpack("<f", struct.pack("<I", w))[0]
    for p in range(1, 10):
        s = f"{x:.{p}g}"
        if struct.unpack("<f", struct.pack("<f", float(s)))[0] == x:
            return None if "e" in s or "n" in s or "i" in s else s
    return None


def _labels(table: Isa, words, kinds) -> dict:
    """{offset: L<n>} of the word boundaries in the cell (its end included) that a branch or adr names."""
    tg = set()
    for i, (w, k) in enumerate(zip(words, kinds)):
        if k == "x" and (d := table.decode(w)) and (l := next((l for l, kd in d[0].fields if kd in TARGETK), None)):
            t = 4 * i + _offset(d[0], d[1], l)
            if 0 <= t <= 4 * len(words) and t % 4 == 0:
                tg.add(t)
    return {t: f"L{j + 1}" for j, t in enumerate(sorted(tg))}


def item_line(it) -> str:
    tag, attrs, text = it
    return f"<{tag}{''.join(f' {k}={chr(34)}{v}{chr(34)}' for k, v in attrs)}>{text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')}</{tag}>"


def render_body(words, kinds, items=None, isa_name: str = "a64", gens=()) -> list:
    """The body lines. items: {word index: [(tag, ((attr, value), ...), text)]}; index len(words) is the cell's end.
    gens: generator wrappers, (first word, end word, opening line)."""
    table = isa(isa_name)
    items = items or {}
    lab = _labels(table, words, kinds)
    c = Ctx(by_offset=lab)
    out = []
    for i in range(len(words) + 1):
        out += ["</ilk-gen>" for a, b, _ in gens if b == i and a < b]
        mine = items.get(i, ())
        out += [item_line(it) for it in mine if it[0] == "ilk-note"]
        if 4 * i in lab:
            out.append(lab[4 * i] + ":")
        out += [item_line(it) for it in mine if it[0] != "ilk-note"]
        for a, b, line in gens:
            if a == i:
                out += [line] + (["</ilk-gen>"] if a == b else [])
        if i == len(words):
            break
        w = words[i]
        if kinds[i] == "d":
            s = f32(w)
            out.append(f".float {s}" if s else f".word 0x{w:08x}")
        else:
            c.at = 4 * i
            out.append(table.spell(w, c))
    return out


def viewer_root(path) -> Path:
    """The repository whose viewer a listing's prologue names: the nearest folder above the listing holding
    ilk/mc/ilk-mc.js, else the repository this file is in. Not this file's location alone: ilk may run from a packaged
    copy (the nix store) while the listings sit in a checkout."""
    d = Path(os.path.abspath(path)).parent
    for p in (d, *d.parents):
        if (p / "ilk/mc/ilk-mc.js").is_file():
            return p
    return ROOT


def prologue(path, cell: str, isa_name: str = "a64") -> list:
    up = os.path.relpath(viewer_root(path) / "ilk/mc/ilk-mc.js", os.path.dirname(os.path.abspath(path))).replace(os.sep, "/")
    return ["<!doctype html>", '<meta charset="utf-8">', f"<title>{cell}</title>", f"<style>{STYLE}</style>",
            f'<script defer src="{up}" onerror="document.head.append(Object.assign(document.createElement(\'script\'),'
            f'{{src:\'{CDN}\'}}))"></script>',
            f'<ilk-mc isa="{isa_name}" cell="{cell}">']


def render_listing(path, cell: str, words, kinds, items=None, isa_name: str = "a64", gens=()) -> str:
    """The whole file text. `path` fixes the one variable prologue line (the viewer script's relative path)."""
    if isa_name == "wasm":
        import wasm
        body = wasm.render_body(bytes(words), items, item_line)
    else:
        body = render_body(words, list(kinds), items, isa_name, gens)
    return "\n".join(prologue(path, cell, isa_name) + body + ["</ilk-mc>"]) + "\n"


# ------------------------------------------------------------------------------------------------ text -> words

class Listing:
    """A read listing. `lines`: the file line (1-based) of each word, when read from text (a listing-only cell's
    source lines, a64cell.py); None when built in memory. `gens`: its generator wrappers, as render_body takes them."""

    def __init__(self, cell, isa_name, words, kinds, items, lines=None, gens=()):
        self.cell, self.isa, self.words, self.kinds, self.items = cell, isa_name, words, kinds, items
        self.lines, self.gens = lines, list(gens)


def path_cell(path) -> "str | None":
    """The cell a file holds, when its path says so: impl/<tier>/<col>.ilk.<isa>.htm is ilk_<col>__<tier>."""
    p = Path(os.path.abspath(path))
    m = re.fullmatch(r"(\w+)\.ilk\.([a-z0-9]+)\.htm", p.name)
    return f"ilk_{m[1]}__{p.parent.name}" if m and p.parent.parent.name == "impl" and TIER_ISA.get(p.parent.name) == m[2] else None


def program_lines(lst) -> list:
    """[(file line, mnemonic)] of the words only a whole program may hold (the table's `use`). A cell may not."""
    ds = [(n, isa(lst.isa).decode(w)) for w, k, n in zip(lst.words, lst.kinds, lst.lines or [0] * len(lst.words)) if k == "x"]
    return [(n, d[0].name) for n, d in ds if d and d[0].program]


MODEL = HERE.parent / "lean" / "test" / "encodings.txt"     # the Lean decoder's table: an Arm id, a mask and a value per row


def outside_model(lst) -> list:
    """The mnemonics of the cell's instructions that the Lean model does not decode, in order. Such a cell can be tested but not
    proved: the table is for writing, and it grows without the model."""
    if not MODEL.is_file():
        return []
    rows = [(int(m, 16), int(v, 16)) for _, m, v in (l.split() for l in MODEL.read_text().splitlines() if l.strip())]
    c = Ctx()
    out = [isa(lst.isa).spell(w, c).split(" ")[0] for w, k in zip(lst.words, lst.kinds) if k == "x" and not any(w & m == v for m, v in rows)]
    return list(dict.fromkeys(out))


def model_note(lst) -> str:
    gone = outside_model(lst)
    return f"can be tested, not proved: the Lean model lacks {', '.join(gone[:6])}{f' and {len(gone) - 6} more' if len(gone) > 6 else ''}" if gone else ""


def _data(line: str) -> "tuple | None":
    """A directive line -> (word, kind), or Bad. None when the line is no directive."""
    m = re.match(r"\.([A-Za-z_]\w*)\s*(.*)", line)
    if not m:
        return None
    d, a = m[1].lower(), m[2].strip()
    if d in ("ascii", "asciz", "string"):
        t = re.fullmatch(r'"(.*)"', a)
        if t:
            b = re.sub(r"\\(n|t|0|\\|\")", lambda x: {"n": "\n", "t": "\t", "0": "\0"}.get(x[1], x[1]), t[1]).encode() + (b"" if d == "ascii" else b"\0")
            ws = struct.unpack(f"<{-(-len(b) // 4)}I", b + bytes(-len(b) % 4))
            raise Bad(f"`.{d}` is more than one word. Write its {len(b)} bytes as: " + " / ".join(f"`.word 0x{w:08x}`" for w in ws[:16])
                      + (" / ..." if len(ws) > 16 else ""))
        raise Bad(f"`.{d}` is not read; write the bytes as `.word` lines, low byte first")
    if d not in ("word", "long", "int", "float", "single", "inst"):
        raise Bad(f"`.{d}` is not read: only `.word 0x…`, `.float 1.5` and `.inst 0x…` are")
    a = a.replace("#", "")
    if "," in a:
        raise Bad("one word per line: " + " / ".join(f"`.{d} {x.strip()}`" for x in a.split(",")[:8]))
    if d in ("float", "single"):
        if not re.fullmatch(r"[-+]?[0-9]+(\.[0-9]*)?([eE][-+]?[0-9]+)?", a):
            raise Bad(f"`{a}` is not a decimal number; write infinities and NaNs as `.word 0x7f800000`")
        x = float(a)
        if struct.unpack("<Q", struct.pack("<d", x))[0] & (1 << 29) - 1 == 1 << 28:
            raise Bad(f"`{a}` is halfway between two 32-bit floats; write the one you mean as `.word 0x…`")
        try:
            return struct.unpack("<I", struct.pack("<f", x))[0], "d"
        except OverflowError:
            raise Bad(f"`{a}` is too big for a 32-bit float") from None
    if not a:
        raise Bad(f"`.{d}` needs a value, like `.{d} 0x00000001`")
    x = number(a)
    if not (0 if d == "inst" else -(1 << 31)) <= x < 1 << 32:
        raise Bad(f"`{a}` does not fit in 32 bits")
    return x & 0xFFFFFFFF, "x" if d == "inst" else "d"


def _element(s: str):
    """An element line -> (tag, attrs, text), or Bad."""
    m = ELEMENT.fullmatch(s)
    if not m:
        near = re.match(r"<(ilk-note|ilk-inv|ilk-region)\b", s)
        want = {"ilk-inv": '`<ilk-inv name="N">TERM</ilk-inv>`', "ilk-region": '`<ilk-region name="N" access="rw">LO .. HI</ilk-region>`'}
        raise Bad("not an allowed element line; write " + (want.get(near[1]) if near and near[1] in want else "`<ilk-note>TEXT</ilk-note>`") + " on one line")
    tag, attrs, text = m[1], dict(re.findall(r'([a-z]+)="([^"]*)"', m[2])), m[3]
    if set(attrs) != set(ATTRS[tag]):
        raise Bad(f"{tag} takes exactly the attributes {', '.join(ATTRS[tag]) or 'none'}")
    if tag == "ilk-region" and attrs["access"] not in ("r", "w", "rw"):
        raise Bad("region access is r, w or rw")
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        raise Bad("control character in element text")
    odd = re.search(r"&(?!(?:lt|gt|amp);)#?\w+;|<(?=[A-Za-z/!])", text)
    if odd:                                     # a browser would not show this as text
        raise Bad(f"`{text[odd.start():odd.start() + 8]}` in an element's text is markup; write `&lt;` for `<` and `&amp;` for `&`. "
                  "This is not an allowed element line")
    return tag, tuple((k, attrs[k]) for k in ATTRS[tag]), re.sub(r"&(lt|gt|amp);", lambda x: {"lt": "<", "gt": ">", "amp": "&"}[x[1]], text)


def parse(text: str, path, isa_name: str = "a64", cell: "str | None" = None):
    """Read a listing leniently: (Listing, [(line, error)], [(line, remark)]). Every line is read, so every error is
    reported. With an error the Listing has a zero word at that line. `cell` overrides the name in the file."""
    raw = text.removeprefix("﻿").split("\n")
    errs, notes = [], []
    start = next((k for k, l in enumerate(raw) if l.lstrip().startswith("<ilk-mc")), None)
    for k, l in enumerate(raw[:start] if start is not None else ()):
        if l.strip() and not HEADER.match(l.lstrip()):
            errs.append((k + 1, "only the fixed header may stand above `<ilk-mc ...>`, and `ilk fmt` writes that; move or delete this line"))
    if start is None:
        start = -1                              # no element: the header's lines, if any, then the body
        while start + 1 < len(raw) and (HEADER.match(raw[start + 1].lstrip()) or not raw[start + 1].strip()):
            start += 1
        if cell is None:
            errs.append((1, f'the listing must start with `<ilk-mc isa="{isa_name}" cell="NAME">`'))
    else:
        m = OPEN.fullmatch(raw[start].strip())
        attrs = dict(re.findall(r'([a-z]+)="([^"]*)"', m[1])) if m else {}
        if not m or set(attrs) - {"isa", "cell"} or not re.fullmatch(r"\w+", attrs.get("cell", cell or ""), re.A):
            errs.append((start + 1, f'expected `<ilk-mc isa="{isa_name}" cell="{cell or "NAME"}">`'))
        elif attrs.get("isa", isa_name) != isa_name:
            errs.append((start + 1, f"isa {attrs['isa']}: only {isa_name} listings are read here"))
        elif cell and attrs.get("cell", cell) != cell:
            notes.append((start + 1, f"the cell is {cell}, from the file's path, not {attrs['cell']}"))
        cell = cell or attrs.get("cell")
    if isa_name == "wasm":
        return _parse_wasm(raw, start, cell, errs, notes)
    table = isa(isa_name)
    items, gens, lines, pending, ended = {}, [], [], [], False      # lines: (file line, text) of each word
    labs: dict = {}                             # name -> (offset, file line)
    open_gen = None
    for n, l in enumerate(raw[start + 1:], start + 2):
        s = l.strip()
        if not s:
            continue
        try:
            if ended:
                raise Bad("nothing may follow `</ilk-mc>`")
            if s == "</ilk-mc>":
                ended = True
                continue
            if GEN.fullmatch(s):
                if open_gen:
                    raise Bad("an <ilk-gen> block can't hold another")
                open_gen = (len(lines), s, n)
                continue
            if s == "</ilk-gen>":
                if not open_gen:
                    raise Bad("`</ilk-gen>` without its `<ilk-gen ...>`")
                gens.append((open_gen[0], len(lines), open_gen[1]))
                open_gen = None
                continue
            if s.startswith("<"):
                pending.append(_element(s))
                continue
            code, slash, comment = s.partition("//") if not re.match(r'\.\w+\s*"', s) else (s, "", "")
            # `# text` is a comment for GNU as at the start of a line, and nothing at all elsewhere, so it can only be one
            if not slash and (m := re.search(r"(?:^|(?<=[^\s,\[])\s+)#(?=\s*[A-Za-z])", s)) and not re.match(r'\.\w+\s*"', s):
                code, slash, comment = s[:m.start()], "//", s[m.end():]
            if slash:
                if comment.startswith("@"):
                    raise Bad('write an annotation as `<ilk-inv name="N">TERM</ilk-inv>`, not as a `//@` comment')
                if any(ord(c) < 32 or ord(c) == 127 for c in comment.strip()):
                    raise Bad("control character in a comment")
                if comment.strip():
                    pending.append(("ilk-note", (), comment.strip()))
            code = code.strip()
            while m := LABEL.match(code):
                if m[1] in labs:
                    raise Bad(f"label `{m[1]}` is defined twice (first on line {labs[m[1]][1]})")
                labs[m[1]] = (4 * len(lines), n)
                code = code[m.end():]
        except Bad as ex:
            errs.append((n, str(ex)))
            continue
        if code:
            if pending:
                items[len(lines)], pending = pending, []
            lines.append((n, code))
    if pending:
        items[len(lines)] = pending
    if open_gen:
        errs.append((open_gen[2], "this <ilk-gen> block has no `</ilk-gen>`"))
    words, kinds = [], []
    c = Ctx(by_name={k: a for k, (a, _) in labs.items()}, by_offset={a: k for k, (a, _) in reversed(labs.items())})
    for i, (n, s) in enumerate(lines):
        c.at, w, k = 4 * i, 0, "x"
        try:
            if ";" in s or s.startswith(("#", "@", "/*", "|")) and not s.startswith("#0"):
                again = ";" in s and any("`;`" in m for _, m in errs)
                raise Bad("`;` again: write `//` for a comment" if again else "a comment starts with `//`, and each instruction has its own line. "
                          "`;` means the one to some assemblers and the other to others" if ";" in s else "a comment starts with `//`")
            if re.match(r"[0-9]+:", s):
                raise Bad("numbered labels are not read; name the label, like `loop:`")
            w, k = _data(s) or (table.read(s, c), "x")
        except Bad as ex:
            errs.append((n, str(ex)))
        words.append(w), kinds.append(k)
    lst = Listing(cell or "cell", isa_name, words, kinds, items, [n for n, _ in lines], gens)
    if not errs:
        used = _labels(table, words, kinds)
        notes += [(n, f"nothing branches to `{k}`: label removed") for k, (a, n) in labs.items() if a not in used]
    return lst, sorted(errs), notes


def _parse_wasm(raw, start, cell, errs, notes):
    """parse() for the isa wasm, after the header: the body is a module in the text format (wasm.py). Notes and
    annotations, and `;;` comments, bind to the first unit (wasm.py: a field, a function's line, its locals or an
    instruction) that starts on their line or after it, as for Arm they bind to the next word."""
    import wasm
    body, elems, ended = [], [], False
    for n, l in enumerate(raw[start + 1:], start + 2):
        s = l.strip()
        if not s:
            continue
        if ended:
            errs.append((n, "nothing may follow `</ilk-mc>`"))
        elif s == "</ilk-mc>":
            ended = True
        elif GEN.fullmatch(s) or s == "</ilk-gen>":
            errs.append((n, "<ilk-gen> is not read in a WebAssembly listing yet"))
        elif s.startswith("<"):
            try:
                elems.append((n, _element(s)))
            except Bad as ex:
                errs.append((n, str(ex)))
        else:
            body.append((n, l))
    module, src, werrs, comments = wasm.read_body(body)
    errs += werrs
    items: dict = {}
    for n, it in sorted(elems + [(n, ("ilk-note", (), t)) for n, t in comments], key=lambda x: x[0]):
        k = min(((ln, j) for j, ln in enumerate(src) if ln >= n), default=(0, len(src)))[1]
        items.setdefault(k, []).append(it)
    lst = Listing(cell or "cell", "wasm", module or b"", [], items, src)
    return lst, sorted(set(errs)), notes


def read_listing(text: str, path, isa_name: str = "a64") -> Listing:
    """Read a canonical listing. Anything else raises ListingError with file:line. Nothing is ignored."""
    lst, errs, _ = parse(text, path, isa_name)
    if errs:
        raise ListingError(path, errs)
    want = render_listing(path, lst.cell, lst.words, lst.kinds, lst.items, isa_name, lst.gens)
    if text != want:
        a, b = text.split("\n"), want.split("\n")
        n = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        what = "the prologue is fixed" if n < 6 else "not the canonical form"
        got = f"`{a[n]}`" if n < len(a) else "the end of the file"
        raise ListingError(path, [(n + 1, f"{what}: {got} should be {f'`{b[n]}`' if n < len(b) else 'absent'}. `ilk fmt` writes the canonical form")])
    return lst


def read_file(path, isa_name: str = "a64") -> Listing:
    return read_listing(read_text(path), path, isa_name)


def read_text(path) -> str:
    try:
        return Path(path).read_bytes().decode("utf-8")      # bytes: `\r` must not be translated away
    except UnicodeDecodeError as ex:
        raise ListingError(path, [(1, f"not UTF-8: {ex}")]) from None


def words_of(path, isa_name: str = "a64") -> list:
    """Listing -> words: the reverse direction as a function."""
    return read_file(path, isa_name).words


# ------------------------------------------------------------------------------------------------ the formatter

ISAS = ("a64", "wasm")                  # the listings this file reads; the extension names the isa: <name>.ilk.<isa>.htm


def isa_of(path) -> str:
    """The isa a listing's file name says: `<name>.ilk.<isa>.htm`; a64 for any other name."""
    m = re.search(r"\.ilk\.([a-z0-9]+)\.htm$", str(path))
    return m[1] if m and m[1] in ISAS else "a64"


def size_text(lst) -> str:
    if lst.isa == "wasm":
        return f"{len(lst.words)} bytes, {len(lst.lines or ())} units"
    return f"{len(lst.words)} word{'s' if len(lst.words) != 1 else ''}"


def fmt_text(text: str, path, isa_name: str = "a64"):
    """(the canonical text, Listing, remarks) of an author's text, or ListingError with every error."""
    cell = path_cell(path)
    if isa_name == "wasm" and not cell and not re.search(r'<ilk-mc[^>]*\bcell="\w+"', text):
        cell = re.sub(r"\W", "_", Path(path).name.split(".")[0])     # a module is named for its file
    lst, errs, notes = parse(text, path, isa_name, cell)
    if cell:
        errs = sorted(errs + [(n, f"`{op}` is for whole programs; a cell calls nothing, the system included") for n, op in program_lines(lst)])
    if errs:
        raise ListingError(path, errs)
    return render_listing(path, lst.cell, lst.words, lst.kinds, lst.items, isa_name, lst.gens), lst, notes


def lint(lst) -> list:
    """[(file line, remark)]: what a listing that reads surely does, and its author surely didn't mean."""
    table, out, n = isa(lst.isa), [], len(lst.words)
    ds = [table.decode(w) if k == "x" else None for w, k in zip(lst.words, lst.kinds)]
    back = []                                           # loops: (first word, the branch back)
    for i, d in enumerate(ds):
        l = next((l for l, kd in d[0].fields if kd in TARGETK and kd != "ADR"), None) if d else None
        if l and (off := _offset(d[0], d[1], l)) <= 0:
            back.append((i + off // 4, i))
        code_ends = lst.kinds[i] == "x" and (i + 1 == n or lst.kinds[i + 1] == "d")
        if code_ends and d and d[0].name not in ("ret", "b", "svc"):
            out.append((lst.lines[i], "the code runs on past this line: end it with `ret`, or with a branch"))
    for i, d in enumerate(ds):
        if d and re.match(r"ldr[bh]?\.[irx]$", d[0].name) and not d[1].get("F") and d[1]["t"] == d[1]["n"] != 31 and any(a <= i <= b for a, b in back):
            r = d[1]["t"]
            out.append((lst.lines[i], f"w{r} is the low half of x{r}, so this load destroys the address in x{r}, and the loop uses it again. Load into another register"))
    return sorted(out)


def cmd_fmt(paths, check=False) -> int:
    """`ilk fmt [--check] PATH...`: each PATH a listing, or a folder: every listing under it. Rewrites a file in place only when
    it has no error. Exit 1 on an error, or with --check on a file that is not canonical (and then nothing is written)."""
    files = [f for p in map(Path, paths) for f in (sorted(x for i in ISAS for x in p.rglob(f"*.ilk.{i}.htm")) if p.is_dir() else [p])]
    if not files:
        print(f"fmt: no listing ({', '.join(f'*.ilk.{i}.htm' for i in ISAS)}) there", file=sys.stderr)
        return 2
    rc = 0
    for f in files:
        try:
            old = read_text(f)
            new, lst, notes = fmt_text(old, f, isa_of(f))
        except OSError as ex:
            print(f"{f}: {ex.strerror}", file=sys.stderr)
            rc = 1
            continue
        except ListingError as ex:
            print(f"{ex}\n{f}: {len(ex.errors)} error(s); the file was not changed", file=sys.stderr)
            rc = 1
            continue
        for n, m in notes:
            print(f"{f}:{n}: note: {m}")
        if path_cell(f) and (m := model_note(lst)):
            print(f"{f}: note: this cell {m}")
        n = size_text(lst)
        if new == old:
            print(f"{f}: ok, {n}")
        elif check:
            print(f"{f}: {n}, not the canonical form: run `ilk fmt {f}`")
            rc = 1
        else:
            tmp = f.with_name(f.name + ".tmp")
            tmp.write_text(new, encoding="utf-8", newline="\n")
            os.replace(tmp, f)
            print(f"{f}: ok, {n}; rewritten in the canonical form (read it again before you edit it)")
        for k, m in lint(parse(new, f)[0]) if lst.isa == "a64" else _wasmgate().loads(bytes(lst.words), new) or ():
            print(f"{f}:{k}: note: {m}")
    return rc


# ------------------------------------------------------------------------------------------------ writing a cell

def carry(old: Listing, words, kinds):
    """Move the old listing's notes and annotations onto the new words. The two word sequences are aligned (a line
    diff); an item goes with its word. If its word changed or went away it goes to the next word that survived (or the
    cell's end). Returns (items, [message])."""
    new_of: dict = {}
    sm = _difflib().SequenceMatcher(None, [(w, k) for w, k in zip(old.words, old.kinds)], list(zip(words, kinds)), autojunk=False)
    for a, b, size in sm.get_matching_blocks():
        for j in range(size):
            new_of[a + j] = b + j
    new_of[len(old.words)] = len(words)
    items, msgs = {}, []
    for i in sorted(old.items):
        j = new_of.get(i)
        if j is None:
            nxt = next(k for k in range(i + 1, len(old.words) + 1) if k in new_of)
            j = new_of[nxt]
            for it in old.items[i]:
                msgs.append(f"{it[0]}{''.join(f' {v}' for _, v in it[1][:1])} moved from word {i} (changed or removed) to word {j}")
        items.setdefault(j, []).extend(old.items[i])
    return items, msgs


def write_cell(path, cell: str, words, kinds, isa_name: str = "a64"):
    """Write the cell's listing, keeping the notes and annotations of the one already there. Returns (changed,
    [message]). A listing already on disk that the subset refuses raises ListingError: fix or delete it first."""
    p = Path(path)
    kinds = list(kinds)
    items, msgs = {}, []
    if p.is_file():
        old = read_file(p, isa_name)
        items, msgs = carry(old, words, kinds)
    text = render_listing(p, cell, words, kinds, items, isa_name)
    if p.is_file() and p.read_text(encoding="utf-8") == text:
        return False, msgs
    p.write_text(text, encoding="utf-8")
    return True, msgs


def from_module(module, path=None, quiet=False) -> int:
    """`ilk fmt --from MODULE.wasm [LISTING]`: write the listing of a module's bytes (beside it, `<stem>.ilk.wasm.htm`, by
    default). A listing already there with notes or annotations is not overwritten: they would be lost."""
    import wasm
    src = Path(module)
    out = Path(path) if path else src.with_name(src.name.removesuffix(".wasm") + ".ilk.wasm.htm")
    if isa_of(out) != "wasm":
        print(f"fmt: {out}: a WebAssembly listing is named <name>.ilk.wasm.htm", file=sys.stderr)
        return 2
    b = src.read_bytes()
    try:
        wasm.decode(b)
    except wasm.Bad as ex:
        print(f"{src}: byte {ex.at}: {ex}", file=sys.stderr)
        return 1
    if out.is_file():
        try:
            if read_file(out, "wasm").items:
                print(f"fmt: {out} has notes or annotations; move it away first", file=sys.stderr)
                return 1
        except ListingError:
            pass
    cell = re.sub(r"\W", "_", out.name.split(".")[0])
    out.write_text(render_listing(out, cell, b, [], {}, "wasm"), encoding="utf-8", newline="\n")
    if not quiet:
        print(f"{out}: written from {src} ({len(b)} bytes)")
    return 0


def main(argv) -> int:
    if len(argv) >= 4 and argv[1] == "fmt" and argv[2] == "--from":
        return from_module(argv[3], argv[4] if len(argv) > 4 else None)
    if len(argv) >= 3 and argv[1] == "fmt":
        return cmd_fmt([a for a in argv[2:] if a != "--check"], "--check" in argv)
    if len(argv) >= 3 and argv[1] == "words":
        try:
            lst = read_file(argv[2], isa_of(argv[2]))
        except ListingError as ex:
            print(ex, file=sys.stderr)
            return 1
        if lst.isa == "wasm":
            import wasm
            return wasm.cmd_words(lst.words, argv[3:])
        for w, k in zip(lst.words, lst.kinds):
            print(f"{w:08x} {k}" if "--kinds" in argv else f"{w:08x}")
        return 0
    if len(argv) >= 3 and argv[1] == "check":
        bad = 0
        for f in argv[2:]:
            try:
                lst = read_file(f, isa_of(f))
                print(f"{f}: ok, {size_text(lst)}")
            except ListingError as ex:
                print(ex, file=sys.stderr)
                bad += 1
        return 1 if bad else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
