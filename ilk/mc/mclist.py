#!/usr/bin/env python3
"""mclist: machine-code listings (<col>.ilk.<isa>.htm), words <-> text, exactly. Stdlib only; Python 3.11+ (tomllib).

Design: proto/notes/ilk-mc-listing-design.md. The encoding table is ilk/mc/a64.toml (one table, two interpreters: this
file and the viewer ilk-mc.js; no per-instruction code here). The convention, written once:

  file       <col>.ilk.a64.htm beside the cell (impl/<tier>/). Six fixed prologue lines, then one <ilk-mc> body, then
             `</ilk-mc>` and one newline: UTF-8, LF, no blank lines, no indentation, no trailing spaces.
  body line  one per word, in this canonical order around a word: notes, its label, its annotations, the word:
               L<n>:                         a label, numbered in address order; only branch/adr targets get one
               OP FIELD*                     an instruction (op and field spelling: the table; design section 4)
               .f <decimal>  .w <8 hex>      a data word ($d): .f when the shortest decimal reads back as the same
                                             float32 (normal floats, no exponent), else .w
               .i <8 hex>                    a code word that no table entry admits
               <ilk-note>T</ilk-note>  <ilk-inv name="N">T</ilk-inv>  <ilk-region name="N" access="r|w|rw">T</ilk-region>
                                             one element per line; T escapes only < > & as &lt; &gt; &amp;
  canonical  every word has exactly one spelling. The reader assembles each line, then renders the result again and
             requires the same text, so a non-canonical or off-subset line is refused with file:line (never ignored).
  <ilk-gen>  the experimental generator wrapper (proto/notes/ilk-mc-hello.md): a line `<ilk-gen use="N" attr="v"...>` and
             a line `</ilk-gen>` around generated body lines. The reader skips both lines, as the prototype parser does,
             so the wrapped lines are the words; it does not run generators and does not check the wrapper's nesting.
             The writer never emits them (a rewrite drops them: regenerate with the experiment's tooling).
  exact      render(words) -> text -> read -> words is the identity for every 32-bit word and both kinds.

API: render_listing / read_listing (text), write_cell / read_file / words_of (files), carry (annotations onto new
words), ListingError (str() is `file:line: message`). Command line:

  python3 ilk/mc/mclist.py words FILE [--kinds]     the file's words, one hex per line (`ilk words` is this)
  python3 ilk/mc/mclist.py check FILE...            read each file; exit 1 with file:line on the first problem
"""
from __future__ import annotations

import difflib
import html
import os
import re
import struct
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]                  # the repository: the viewer script is ROOT/ilk/mc/ilk-mc.js

LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEF"        # register 0-25 = a-z, 26-31 = A-F
COND = "eq ne cs cc mi pl vs vc hi ls ge lt gt le al nv".split()
ARR = {(0, 0): "8b", (1, 0): "16b", (0, 1): "4h", (1, 1): "8h", (0, 2): "2s", (1, 2): "4s", (0, 3): "1d", (1, 3): "2d"}
FARR = {(0, 0): "2s", (1, 0): "4s", (1, 1): "2d"}   # (Q, sz); (0, 1) is reserved and spells q0s1
REGK = {"X", "XS", "W", "WS", "V", "D"}
SHAPEK = {"ARR", "FARR", "Q", "QL"}
TARGETK = {"B26", "B19", "ADR"}
KIND_BITS = {"ARR": "qz", "FARR": "qs", "Q": "q", "QL": "q", "VE": "MmHL", "ADR": "il", "B26": "i", "B19": "i"}
CDN_TAG = "mc-v1"                       # placeholder pin; the viewer task fixes the real tag (changing it rewrites one line)
CDN = f"https://cdn.jsdelivr.net/gh/subtleGradient/ilk-lang@{CDN_TAG}/ilk/mc/ilk-mc.js"
STYLE = ("ilk-mc{display:block;white-space:pre;font-family:monospace}"
         "ilk-mc:before{content:'registers a-z A-F = 0-31, fields in Arm operand order, trailing zero fields dropped\\A';color:#888}"
         "ilk-note,ilk-inv,ilk-region{color:#666}ilk-inv:before{content:'inv ' attr(name) ': '}"
         "ilk-region:before{content:'region ' attr(name) ' ' attr(access) ': '}")
TIER_ISA = {"aarch64": "a64"}           # a CPU tier's ISA, for the listing's file name and table. Other tiers have none yet.
LABEL = re.compile(r"L[1-9][0-9]*:")
ELEMENT = re.compile(r'<(ilk-note|ilk-inv|ilk-region)((?: [a-z]+="[A-Za-z0-9_.-]*")*)>([^<>&]*(?:&(?:lt|gt|amp);[^<>&]*)*)</\1>')
ATTRS = {"ilk-note": (), "ilk-inv": ("name",), "ilk-region": ("name", "access")}
GEN = re.compile(r'<ilk-gen use="[a-z0-9_]+"(?: [a-z]+="[^"<>&]*")*>|</ilk-gen>')   # a generator's wrapper lines (below)


class ListingError(Exception):
    """A listing the subset refuses. str() is `file:line: message`."""

    def __init__(self, path, line, msg):
        super().__init__(f"{path}:{line}: {msg}")
        self.path, self.line, self.msg = str(path), line, msg


# ------------------------------------------------------------------------------------------------ the table

class Enc:
    """One table entry, compiled. `pats` has one (mask, value) per combination of its `where` values."""

    def __init__(self, o: dict, kinds: dict):
        self.name, self.op, self.cls = o["name"], o["op"], o.get("class", "")
        self.arm = o.get("arm", "").split()
        self.lean = o.get("lean", "")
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
        self.shape = next(((l, k) for l, k in self.fields if k in SHAPEK), None)
        self.args = [(l, k) for l, k in self.fields if k not in SHAPEK]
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


class Isa:
    """A table compiled for use: decode, spelling lookup, and the load-time checks of design section 4 (entries are
    disjoint, every non-fixed bit is read by exactly one field, spellings are unique)."""

    def __init__(self, path: Path):
        d = tomllib.loads(Path(path).read_text(encoding="utf-8"))
        self.path = Path(path)
        self.encs = [Enc(o, d["kind"]) for o in d["op"]]
        names = [e.name for e in self.encs]
        if len(set(names)) != len(names):
            raise ValueError(f"{path}: duplicate entry names")
        self.pats = sorted(((m, v, e) for e in self.encs for m, v in e.pats), key=lambda t: -bin(t[0]).count("1"))
        for i, (m1, v1, e1) in enumerate(self.pats):
            for m2, v2, e2 in self.pats[i + 1:]:
                if e1 is not e2 and v1 & m2 & m1 == v2 & m1 & m2:
                    raise ValueError(f"{path}: {e1.name} and {e2.name} match the same word")
        self.spell: dict = {}                   # spelling of the op, with its shape -> (entry, {shape letter: value})
        for e in self.encs:
            for text, vals in self._shapes(e):
                if text in self.spell:
                    raise ValueError(f"{path}: {text} spells {self.spell[text][0].name} and {e.name}")
                self.spell[text] = (e, vals)

    @staticmethod
    def _shapes(e: Enc):
        if e.shape is None:
            yield e.op, {}
            return
        kind = e.shape[1]
        if kind == "ARR":
            for q in (0, 1):
                for z in range(4):
                    yield f"{e.op}.{ARR.get((q, z), f'q{q}z{z}')}", {"q": q, "z": z}
        elif kind == "FARR":
            for q in (0, 1):
                for s in (0, 1):
                    yield f"{e.op}.{FARR.get((q, s), f'q{q}s{s}')}", {"q": q, "s": s}
        else:
            for q, name in enumerate(("8b", "16b") if kind == "QL" else ("64", "128")):
                yield f"{e.op}.{name}", {"q": q}

    def decode(self, w: int):
        """(entry, shape text or None, [(kind, value)] for the entry's args) or None for a word outside the table."""
        for m, v, e in self.pats:
            if w & m == v:
                return (e,) + self._values(e, w)
        return None

    def _values(self, e: Enc, w: int):
        pos = e.pos

        def get(letter):
            v = 0
            for b in pos[letter]:
                v = (v << 1) | ((w >> b) & 1)
            return v
        shape = None
        if e.shape:
            kind = e.shape[1]
            if kind == "ARR":
                q, z = get("q"), get("z")
                shape = ARR.get((q, z), f"q{q}z{z}")
            elif kind == "FARR":
                q, s = get("q"), get("s")
                shape = FARR.get((q, s), f"q{q}s{s}")
            else:
                shape = (("8b", "16b") if kind == "QL" else ("64", "128"))[get("q")]
        vals = []
        for letter, kind in e.args:
            if kind == "VE":
                vals.append((kind, ((get("M") << 4) | get("m"), (get("H") << 1) | get("L"))))
            elif kind == "ADR":
                vals.append((kind, _sext((get("i") << 2) | get("l"), 21)))
            elif kind == "B26":
                vals.append((kind, _sext(get("i"), 26) * 4))
            elif kind == "B19":
                vals.append((kind, _sext(get("i"), 19) * 4))
            elif kind == "S":
                vals.append((kind, _sext(get(letter), len(pos[letter]))))
            else:
                vals.append((kind, get(letter)))
        return shape, vals


def _sext(v: int, n: int) -> int:
    return v - (1 << n) if v >> (n - 1) else v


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


def _target(i: int, v: int, n: int):
    """A label target: a word boundary inside the cell or at its end. Anything else spells @<signed bytes>."""
    t = 4 * i + v
    return t if 0 <= t <= 4 * n and t % 4 == 0 else None


def _labels(table: Isa, words, kinds) -> dict:
    tg = set()
    for i, (w, k) in enumerate(zip(words, kinds)):
        if k == "x" and (d := table.decode(w)):
            for kd, v in d[2]:
                if kd in TARGETK and _target(i, v, len(words)) is not None:
                    tg.add(4 * i + v)
    return {t: f"L{j + 1}" for j, t in enumerate(sorted(tg))}


def _word_line(d, i: int, lab: dict) -> str:
    e, shape, vals = d
    toks, ks = [], []
    for kd, v in vals:
        ks.append(kd)
        if kd in REGK:
            toks.append(LETTERS[v])
        elif kd == "VE":
            toks.append(f"{LETTERS[v[0]]}{v[1]}")
        elif kd in TARGETK:
            toks.append(lab.get(4 * i + v, f"@{v:+d}"))
        elif kd == "C":
            toks.append(COND[v])
        else:
            toks.append(str(v))
    while toks and toks[-1] == "0" and ks[len(toks) - 1] in ("U", "S"):
        toks.pop()                                      # trailing zero fields drop, numeric ones only
    return " ".join([f"{e.op}.{shape}" if shape else e.op] + toks)


def item_line(it) -> str:
    tag, attrs, text = it
    return f"<{tag}{''.join(f' {k}={chr(34)}{v}{chr(34)}' for k, v in attrs)}>{html.escape(text, quote=False)}</{tag}>"


def render_body(words, kinds, items=None, isa_name: str = "a64") -> list:
    """The body lines. items: {word index: [(tag, ((attr, value), ...), text)]}; index len(words) is the cell's end."""
    table = isa(isa_name)
    items = items or {}
    lab = _labels(table, words, kinds)
    out = []

    def put(i, notes):
        for it in items.get(i, ()):
            if (it[0] == "ilk-note") == notes:
                out.append(item_line(it))
    for i, (w, k) in enumerate(zip(words, kinds)):
        put(i, True)
        if 4 * i in lab:
            out.append(lab[4 * i] + ":")
        put(i, False)
        if k == "d":
            s = f32(w)
            out.append(f".f {s}" if s else f".w {w:08x}")
        elif (d := table.decode(w)) is None:
            out.append(f".i {w:08x}")
        else:
            out.append(_word_line(d, i, lab))
    n = len(words)
    put(n, True)
    if 4 * n in lab:
        out.append(lab[4 * n] + ":")
    put(n, False)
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


def render_listing(path, cell: str, words, kinds, items=None, isa_name: str = "a64") -> str:
    """The whole file text. `path` fixes the one variable prologue line (the viewer script's relative path)."""
    kinds = list(kinds)
    return "\n".join(prologue(path, cell, isa_name) + render_body(words, kinds, items, isa_name) + ["</ilk-mc>"]) + "\n"


# ------------------------------------------------------------------------------------------------ text -> words

class Listing:
    """A read listing. `lines`: the file line (1-based) of each word, when read from text (a listing-only cell's
    source lines, a64cell.py); None when built in memory."""

    def __init__(self, cell, isa_name, words, kinds, items, lines=None):
        self.cell, self.isa, self.words, self.kinds, self.items = cell, isa_name, words, kinds, items
        self.lines = lines


def _assemble(table: Isa, line: str, at: int, labs: dict) -> int:
    toks = line.split(" ")
    hit = table.spell.get(toks[0])
    if hit is None:
        raise ValueError(f"no admitted encoding spells `{toks[0]}`")
    e, shape = hit
    args = toks[1:]
    if len(args) > len(e.args):
        raise ValueError(f"{toks[0]} takes {len(e.args)} fields, the line has {len(args)}")
    w = e.val

    def put(letter, v):
        nonlocal w
        bits = e.pos[letter]
        if v < 0 or v >> len(bits):
            raise ValueError(f"{v} does not fit field {letter} ({len(bits)} bits)")
        for j, b in enumerate(bits):
            w |= ((v >> (len(bits) - 1 - j)) & 1) << b
    for letter, v in shape.items():
        put(letter, v)
    for j, (letter, kind) in enumerate(e.args):
        if j >= len(args):
            if kind not in ("U", "S"):
                raise ValueError(f"{toks[0]} is missing field {j + 1}; only numeric trailing zeros may be dropped")
            a = "0"
        else:
            a = args[j]
        if kind in REGK:
            if len(a) != 1 or a not in LETTERS:
                raise ValueError(f"`{a}` is not a register letter")
            put(letter, LETTERS.index(a))
        elif kind == "VE":
            if len(a) < 2 or a[0] not in LETTERS or not a[1:].isascii() or not a[1:].isdigit():
                raise ValueError(f"`{a}` is not a register letter and an element index")
            r, ix = LETTERS.index(a[0]), int(a[1:])
            put("M", r >> 4), put("m", r & 15)
            if ix > 3:
                raise ValueError(f"element index {ix} is above 3")
            put("H", ix >> 1), put("L", ix & 1)
        elif kind in TARGETK:
            if a in labs:
                off = labs[a] - at
            elif re.fullmatch(r"@[+-][0-9]+", a):
                off = int(a[1:])
            else:
                raise ValueError(f"`{a}` is not a label of this listing or @<signed bytes>")
            if kind == "ADR":
                if not -(1 << 20) <= off < 1 << 20:
                    raise ValueError(f"adr offset {off} is out of range")
                u = off & ((1 << 21) - 1)
                put("i", u >> 2), put("l", u & 3)
            else:
                n = 26 if kind == "B26" else 19
                if off % 4 or not -(1 << (n + 1)) <= off < 1 << (n + 1):
                    raise ValueError(f"branch offset {off} is unaligned or out of range")
                put("i", (off // 4) & ((1 << n) - 1))
        elif kind == "C":
            if a not in COND:
                raise ValueError(f"`{a}` is not a condition")
            put(letter, COND.index(a))
        elif kind == "S":
            if not re.fullmatch(r"-?[0-9]+", a):
                raise ValueError(f"`{a}` is not a number")
            n = len(e.pos[letter])
            if not -(1 << (n - 1)) <= int(a) < 1 << (n - 1):
                raise ValueError(f"{a} does not fit signed field {letter} ({n} bits)")
            put(letter, int(a) & ((1 << n) - 1))
        else:
            if not re.fullmatch(r"[0-9]+", a):
                raise ValueError(f"`{a}` is not a number")
            put(letter, int(a))
    return w


def read_listing(text: str, path, isa_name: str = "a64") -> Listing:
    """Parse a listing. Anything the subset does not admit raises ListingError with file:line. Nothing is ignored."""
    if "\r" in text or "\t" in text or not text.endswith("\n"):
        k = next((n for n, l in enumerate(text.split("\n"), 1) if "\r" in l or "\t" in l), None)
        raise ListingError(path, k or text.count("\n") + 1, "the file must be LF-only, tab-free and end with one newline")
    lines = text[:-1].split("\n")
    if len(lines) < 7 or lines[-1] != "</ilk-mc>":
        raise ListingError(path, len(lines), "expected the six prologue lines, a body and `</ilk-mc>`")
    m = re.fullmatch(r'<ilk-mc isa="([a-z0-9]+)" cell="([A-Za-z0-9_]+)">', lines[5])
    if not m:
        raise ListingError(path, 6, 'expected <ilk-mc isa="a64" cell="NAME">')
    if m.group(1) != isa_name:
        raise ListingError(path, 6, f"isa {m.group(1)}: only {isa_name} listings are read here")
    cell = m.group(2)
    for n, (a, b) in enumerate(zip(lines[:6], prologue(path, cell, isa_name)), 1):
        if a != b:
            raise ListingError(path, n, f"the prologue is fixed; this line should be `{b}`")
    table = isa(isa_name)
    body = lines[6:-1]
    wrapped = [GEN.fullmatch(l) is not None for l in body]
    labs: dict = {}                                     # pass 1: where each label stands
    pos = 0
    for n, l in enumerate(body, 7):
        if wrapped[n - 7]:
            continue
        if LABEL.fullmatch(l):
            if l[:-1] in labs:
                raise ListingError(path, n, f"label {l[:-1]} is defined twice")
            labs[l[:-1]] = 4 * pos
        elif not l.startswith("<"):
            pos += 1
    words, kinds, items, pending, at = [], [], {}, [], []
    for n, l in enumerate(body, 7):
        if wrapped[n - 7] or LABEL.fullmatch(l):
            continue
        if l.startswith("<"):
            m = ELEMENT.fullmatch(l)
            if not m:
                raise ListingError(path, n, "not an allowed element line (<ilk-note>, <ilk-inv name=..>, <ilk-region name=.. access=..>)")
            tag, attrs = m.group(1), re.findall(r' ([a-z]+)="([^"]*)"', m.group(2))
            if tuple(k for k, _ in attrs) != ATTRS[tag]:
                raise ListingError(path, n, f"{tag} takes exactly the attributes {', '.join(ATTRS[tag]) or 'none'}")
            if tag == "ilk-region" and attrs[1][1] not in ("r", "w", "rw"):
                raise ListingError(path, n, "region access is r, w or rw")
            if any(ord(c) < 32 or ord(c) == 127 for c in m.group(3)):
                raise ListingError(path, n, "control character in element text")
            pending.append((tag, tuple(attrs), html.unescape(m.group(3))))
            continue
        if pending:
            items[len(words)], pending = pending, []
        try:
            if l[:3] in (".f ", ".w ", ".i "):
                if l[1] == "f":
                    if not re.fullmatch(r"-?[0-9]+(\.[0-9]+)?", l[3:]):
                        raise ValueError("a .f value is a plain decimal")
                    w = struct.unpack("<I", struct.pack("<f", float(l[3:])))[0]
                else:
                    if not re.fullmatch(r"[0-9a-f]{8}", l[3:]):
                        raise ValueError(f"a .{l[1]} value is 8 lowercase hex digits")
                    w = int(l[3:], 16)
                kinds.append("d" if l[1] in "fw" else "x")
            else:
                w = _assemble(table, l, 4 * len(words), labs)
                kinds.append("x")
        except (ValueError, OverflowError) as ex:
            raise ListingError(path, n, str(ex)) from None
        words.append(w)
        at.append(n)
    if pending:
        items[len(words)] = pending
    again = render_body(words, kinds, items, isa_name)     # one spelling per word: the re-render must be the input
    shown = [(n, l) for n, l in enumerate(body, 7) if not wrapped[n - 7]]
    for (n, a), b in zip(shown, again):
        if a != b:
            raise ListingError(path, n, f"not the canonical form: `{a}` is spelled `{b}`")
    if len(shown) != len(again):
        raise ListingError(path, shown[min(len(shown), len(again)) - 1][0] + 1 if shown else 7,
                           "not the canonical form: the line count differs after re-rendering")
    return Listing(cell, isa_name, words, kinds, items, at)


def read_file(path, isa_name: str = "a64") -> Listing:
    p = Path(path)
    try:
        text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError as ex:
        raise ListingError(path, 1, f"not UTF-8: {ex}") from None
    return read_listing(text, path, isa_name)


def words_of(path, isa_name: str = "a64") -> list:
    """Listing -> words: the reverse direction as a function."""
    return read_file(path, isa_name).words


# ------------------------------------------------------------------------------------------------ writing a cell

def carry(old: Listing, words, kinds):
    """Move the old listing's notes and annotations onto the new words. The two word sequences are aligned (a line
    diff); an item goes with its word. If its word changed or went away it goes to the next word that survived (or the
    cell's end). Returns (items, [message])."""
    new_of: dict = {}
    sm = difflib.SequenceMatcher(None, [(w, k) for w, k in zip(old.words, old.kinds)], list(zip(words, kinds)), autojunk=False)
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


def main(argv) -> int:
    if len(argv) >= 3 and argv[1] == "words":
        try:
            lst = read_file(argv[2])
        except ListingError as ex:
            print(ex, file=sys.stderr)
            return 1
        for w, k in zip(lst.words, lst.kinds):
            print(f"{w:08x} {k}" if "--kinds" in argv else f"{w:08x}")
        return 0
    if len(argv) >= 3 and argv[1] == "check":
        bad = 0
        for f in argv[2:]:
            try:
                lst = read_file(f)
                print(f"{f}: ok, {len(lst.words)} words")
            except ListingError as ex:
                print(ex, file=sys.stderr)
                bad += 1
        return 1 if bad else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
