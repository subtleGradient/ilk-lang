"""The syntax lab's engine: one interpreter for every listing variant (variants/*.py are data plus small hooks).

A variant gives, per table entry, an ordered list of *forms*. A form is a template such as
`add {R:d}, {R:n}, #{U:i}` with optional `when` (render only if it holds) and `fill` (complete the letters the
template does not show: fixed bits of an alias, or derived values). Holes `{F:args}` name a filter F from the
variant's filter set; a trailing `?` makes a hole droppable when it renders "0" at the end of the line; `{{` and
`}}` are literal braces.

Render (word -> line): the first form whose `when` holds and whose holes all render.
Parse (line -> word): every form whose regex matches; holes parse to letter values (they must agree), `fill`
completes them, the word is packed, then *re-rendered*. A strict variant accepts the line only if the re-render is
the same text, so each word has exactly one spelling. A lenient variant accepts any form that packs (its own, then
its `accept` variants') and its formatter rewrites the file canonically. Either way the words are 1:1.
"""
import difflib, html, json, os, re, struct, subprocess
import table as T

LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEF"
SHAPE_KINDS = {"ARR", "FARR", "Q", "QL"}
REG_KINDS = {"X", "XS", "W", "WS", "V", "D"}


class LineError(Exception):
    def __init__(self, msg, line=None):
        super().__init__(msg)
        self.msg, self.line = msg, line


class HoleError(Exception):
    """A hole that matched its regex but cannot be read (unknown label, out of range): reported as is."""


def sext(v, n):
    return v - (1 << n) if v >> (n - 1) else v


# ------------------------------------------------------------------------------------------------- filters
# A filter reads some pattern letters of the entry and renders them as one hole. parse(s, ctx) returns a dict of
# letter values (or virtual letters starting with "_", which a form's fill turns into real ones), or None.

class Filter:
    rx = r"\S+"
    ph = "?"

    def render(self, v, ctx):
        raise NotImplementedError

    def parse(self, s, ctx):
        raise NotImplementedError


def number(s):
    """Decimal (leading zeros allowed: `#07`) or 0x hex."""
    return int(s, 16 if "x" in s.lower() else 10)


class Enum(Filter):
    """A filter over a small domain, inverted by enumeration. The inverse is built lazily and must be injective."""

    def __init__(self, letters, widths, fn, ph, rx=None, fold=False, partial=False):
        """partial: the hole shows only part of its letters (another hole shows the rest), so it is not injective
        on its own; such a filter must override parse (the form's fill joins the parts)."""
        self.letters, self.widths, self.fn, self.ph, self.fold, self.partial = letters, widths, fn, ph, fold, partial
        self._inv = None
        if rx:
            self.rx = rx
        elif sum(widths) <= 8:
            self.rx = "|".join(sorted({re.escape(s) for s in self._table()}, key=len, reverse=True)) or "(?!)"

    def _table(self):
        if self._inv is None:
            inv = {}
            n = len(self.letters)
            for code in range(1 << sum(self.widths)):
                vals, c = [], code
                for w in reversed(self.widths):
                    vals.append(c & ((1 << w) - 1))
                    c >>= w
                vals.reverse()
                s = self.fn(*vals)
                if s is None:
                    continue
                if self.fold:
                    s = s.lower()
                assert self.partial or s not in inv, ("not injective", self.ph, s)
                inv[s] = tuple(vals)
            self._inv = inv
            assert n == len(self.widths)
        return self._inv

    def render(self, v, ctx):
        return self.fn(*(v[l] for l in self.letters))

    def parse(self, s, ctx):
        t = self._table().get(s.lower() if self.fold else s)
        return None if t is None else dict(zip(self.letters, t))


class Dec(Filter):
    """Unsigned (or signed) decimal of one field, optionally scaled: shows v*scale."""

    def __init__(self, letter, width, signed=False, scale=1, ph="N"):
        self.letter, self.width, self.signed, self.scale, self.ph = letter, width, signed, scale, ph
        self.rx = r"[-+]?(?:0x[0-9a-fA-F]+|\d+)"

    def render(self, v, ctx):
        x = v[self.letter]
        if self.signed:
            x = sext(x, self.width)
        return str(x * self.scale)

    def parse(self, s, ctx):
        x = number(s)
        if x % self.scale:
            raise HoleError(f"{s} is not a multiple of {self.scale}")
        x //= self.scale
        lo, hi = (-(1 << (self.width - 1)), 1 << (self.width - 1)) if self.signed else (0, 1 << self.width)
        if not lo <= x < hi:
            raise HoleError(f"{s} is out of range ({lo * self.scale} .. {(hi - 1) * self.scale})")
        return {self.letter: x & ((1 << self.width) - 1)}


class Label(Filter):
    """Branch or adr target: a label, or @±bytes when the target is not a word boundary inside the listing."""

    def __init__(self, kind, letter, lenient=False, rx=r"L[1-9][0-9]*"):
        self.kind, self.letter = kind, letter
        self.ph = "label"
        self.rx = r"[A-Za-z_][A-Za-z0-9_.]*|@[-+]\d+" if lenient else rf"{rx}|@[-+]\d+"

    def off(self, v):
        if self.kind == "ADR":
            return sext((v["i"] << 2) | v["l"], 21)
        return sext(v["i"], 26 if self.kind == "B26" else 19) * 4

    def render(self, v, ctx):
        o = self.off(v)
        return ctx["labels"].get(4 * ctx["i"] + o, f"@{o:+d}")

    def parse(self, s, ctx):
        if s.startswith("@"):
            o = int(s[1:])
        else:
            if s not in ctx["labaddr"]:
                raise HoleError(f"unknown label {s}")
            o = ctx["labaddr"][s] - 4 * ctx["i"]
        if self.kind == "ADR":
            if not -(1 << 20) <= o < 1 << 20:
                raise HoleError("adr target out of range")
            o &= (1 << 21) - 1
            return {"i": o >> 2, "l": o & 3}
        n = 26 if self.kind == "B26" else 19
        if o % 4 or not -(1 << (n + 1)) <= o < 1 << (n + 1):
            raise HoleError("branch target out of range or not word aligned")
        return {"i": (o // 4) & ((1 << n) - 1)}


class Op(Filter):
    """The op name, with an optional shape filter glued on after a dot."""

    def __init__(self, base, shape=None, fold=False):
        self.base, self.shape, self.fold = base, shape, fold
        self.ph = base + (".T" if shape else "")
        self.rx = re.escape(base) + (r"\.(?:" + shape.rx + ")" if shape else "")

    def render(self, v, ctx):
        if not self.shape:
            return self.base
        s = self.shape.render(v, ctx)
        return None if s is None else f"{self.base}.{s}"

    def parse(self, s, ctx):
        if not self.shape:
            return {} if (s.lower() == self.base.lower() if self.fold else s == self.base) else None
        n = len(self.base) + 1
        return self.shape.parse(s[n:], ctx)


# ------------------------------------------------------------------------------------------------ templates

HOLE = re.compile(r"\{\{|\}\}|\{([A-Za-z0-9_]+)(?::([^}?]*))?(\?)?\}")


class Form:
    def __init__(self, variant, entry, template, when=None, fill=None, src=None):
        self.v, self.e, self.template, self.when, self.fill = variant, entry, template, when, fill
        self.src = src or variant
        segs, lit, pos = [], "", 0          # segs: [(literal before, filter, droppable)]; tail literal
        for m in HOLE.finditer(template):
            lit += template[pos:m.start()]
            pos = m.end()
            if m.group(0) in ("{{", "}}"):
                lit += m.group(0)[0]
                continue
            f = variant.filter(m.group(1), m.group(2) or "", entry)
            segs.append((lit, f, bool(m.group(3))))
            lit = ""
        self.segs, self.tail = segs, lit + template[pos:]
        self.pre = ""                        # an op whose first hole may be dropped (`svc 0` -> `svc`) stays
        if segs and segs[0][2] and " " in segs[0][0]:
            self.pre, sep = segs[0][0].split(" ", 1)
            segs[0] = (" " + sep,) + segs[0][1:]
        rx, opt = self._lit(self.pre) if self.pre else "", 0
        for k, (lit, f, drop) in enumerate(segs):
            if drop:
                rx += "(?:"
                opt += 1
            rx += (self._lit(lit) if lit or k else "") + f"(?P<g{k}>{f.rx})"
        rx += ")?" * opt + (self._lit(self.tail) if self.tail else "")
        self.rx = re.compile(rx, re.I if variant.lenient and variant.fold_case else 0)

    def _lit(self, s):
        if not self.v.lenient:
            return re.escape(s)
        if not s:
            return self.v.glue_rx
        out = ""
        for ch in s:                         # lenient: any spacing, commas and '#' optional
            if ch == " ":
                out += self.v.space_rx
            elif ch == ",":
                out += r"\s*,?\s*"
            elif ch == "#":
                out += "#?"
            else:
                out += r"\s*" + re.escape(ch) + r"\s*"
        return out

    def render(self, v, ctx):
        if self.when and not self.when(v):
            return None
        parts = []
        for lit, f, drop in self.segs:
            s = f.render(v, ctx)
            if s is None:
                return None
            parts.append((lit, s, drop))
        if not self.tail:
            while parts and parts[-1][2] and parts[-1][1] == "0":
                parts.pop()
        return self.pre + "".join(l + s for l, s, _ in parts) + self.tail

    def usage(self):
        """The form as an example line: real register names (0, 1, 2.. in order), N for a number, [..] if optional."""
        out, seen = self.pre, {}
        for lit, f, drop in self.segs:
            ph = f.ph
            if ph in REG_KINDS:
                ph = self.v.reg_name(ph, 30 if self.e.name == "ret" else seen.setdefault(f.letters[0], len(seen)))
            elif ph == "label":
                ph = self.v.label_name(0)
            out += f"[{lit}{ph}]" if drop else lit + ph
        return out + self.tail

    def parse(self, line, ctx):
        m = self.rx.fullmatch(line)
        if not m:
            return None
        vals = {}
        for k, (lit, f, drop) in enumerate(self.segs):
            s = m.group(f"g{k}")
            r = f.parse("0" if s is None else s, ctx)
            if r is None:
                return None
            for l, x in r.items():
                if vals.setdefault(l, x) != x:
                    raise HoleError(f"operands disagree (field {l})")
        if self.fill:
            vals = self.fill(dict(vals))
            if vals is None:
                return None
        vals = {l: x for l, x in vals.items() if not l.startswith("_")}
        try:
            return T.pack(self.e, vals)
        except ValueError:
            return None


# ------------------------------------------------------------------------------------------------- variants

class Variant:
    """Subclass per hypothesis. Set the class attributes and fill forms(); see variants/h0.py."""
    name = "?"
    ext = ".txt"
    lenient = False
    label_rx = r"L[1-9][0-9]*"
    fold_case = True         # lenient: upper and lower case are the same (not where case carries meaning)
    space_rx = r"\s*"        # lenient: what a template's space matches
    glue_rx = ""             # lenient: what may stand between two holes that a template writes without a space
    rewrite = False          # ./check rewrites the listing whenever it parses, and shows the changed lines
    accept = ()              # lenient: other variants whose forms are also read
    head = ['<ilk-mc isa="a64" cell="{cell}">']
    foot = ["</ilk-mc>"]

    def __init__(self):
        self._forms = {}
        self.build()
        self._index = {}
        for e in T.ENTRIES:
            for f in self._forms[e.name]:
                self._index.setdefault(self.key(f.template), []).append(f)

    # --- to override ---
    def build(self):
        raise NotImplementedError

    def note(self, text):
        return f"<ilk-note>{html.escape(text, quote=False)}</ilk-note>"

    def read_note(self, line):
        m = re.fullmatch(r"<ilk-note>([^<]*)</ilk-note>", line)
        return html.unescape(m.group(1)) if m else None

    def data(self, w, kind):
        if kind == "d":
            s = T.a64_float(w)
            return f".f {s}" if s else f".w {w:08x}"
        return f".i {w:08x}"

    def read_data(self, line):
        m = re.fullmatch(r"\.([fwi]) (\S+)", line)
        if not m:
            return None
        k, a = m.groups()
        try:
            if k == "f":
                return struct.unpack("<I", struct.pack("<f", float(a)))[0], "d"
            if not re.fullmatch(r"[0-9a-f]{8}", a):
                raise LineError("hex word must be 8 lowercase hex digits")
            return int(a, 16), ("d" if k == "w" else "x")
        except (ValueError, OverflowError):
            raise LineError(f"bad data word {a!r}")

    def split_comment(self, line):
        """Lenient variants: a trailing comment becomes a note on this word."""
        return line, None

    def label(self, name):
        return name + ":"

    def read_label(self, line):
        m = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_.]*):" if self.lenient else f"({self.label_rx}):", line)
        return m.group(1) if m else None

    def gen_open(self, use, attrs):
        a = "".join(f' {k}="{self.gen_attr_out(k, v)}"' for k, v in attrs)
        return f'<ilk-gen use="{use}"{a}>'

    def read_gen_open(self, line):
        m = re.fullmatch(r'<ilk-gen use="([a-z0-9_]+)"((?: [a-z]+="[^"<>&]*")*)>', line)
        if not m:
            return None
        return m.group(1), [(k, self.gen_attr_in(k, v)) for k, v in re.findall(r' ([a-z]+)="([^"]*)"', m.group(2))]

    gen_close = "</ilk-gen>"

    def read_gen_close(self, line):
        return line == self.gen_close

    def gen_attr_out(self, k, v):     # doc attrs are neutral (reg = prototype letter); variants show their own
        return self.reg_name("X", LETTERS.index(v)) if k == "reg" else v

    def gen_attr_in(self, k, v):
        if k != "reg":
            return v
        f = self.filter("R", "d", T.BY_NAME["movz"])
        r = f.parse(v, {})
        if r is None:
            raise LineError(f"reg={v!r} is not a register")
        return LETTERS[r["d"]]

    def label_name(self, j):
        return f"L{j + 1}"

    # --- shared machinery ---
    def key(self, template):
        m = re.match(r"[A-Za-z0-9]+", template)
        return (m.group(0) if m else "").lower()

    def forms(self, e):
        return self._forms[e.name]

    def add(self, e, template, when=None, fill=None):
        self._forms.setdefault(e.name if hasattr(e, "name") else e, []).append(
            Form(self, T.BY_NAME[e] if isinstance(e, str) else e, template, when, fill))

    def filter(self, fname, args, e):
        return getattr(self, "f_" + fname)(args, e)

    def reg_name(self, kind, r):
        raise NotImplementedError

    # --- lines ---
    def render_word(self, w, kind, ctx):
        if kind == "d":
            return self.data(w, "d")
        d = T.decode(w)
        if d is None:
            return self.data(w, "x")
        e, v = d
        for f in self._forms[e.name]:
            s = f.render(v, ctx)
            if s is not None:
                return s
        raise AssertionError(f"{self.name}: no form renders {e.name} {w:08x}")

    def candidates(self, line):
        k = self.key(line)
        out = list(self._index.get(k, []))
        for vn in self.accept:
            out += variant(vn)._index.get(k, [])
        return out

    def parse_insn(self, line, ctx):
        """-> word. Raises LineError with a message a weak model can act on."""
        words, errs = [], []
        for f in self.candidates(line):
            try:
                w = f.parse(line, ctx)
            except HoleError as ex:
                errs.append(str(ex))
                continue
            if w is not None and w not in words:
                words.append(w)
        canon = [(w, self.render_word(w, "x", ctx)) for w in words]
        for w, s in canon:
            if s == line or (self.lenient and self.norm(s) == self.norm(line)):
                return w
        if canon:
            if self.lenient:
                return canon[0][0]
            raise LineError(f"write it as: {canon[0][1]}")
        if errs:
            raise LineError(errs[0])
        k = self.key(line)
        fs = self._index.get(k, [])
        shown = [f for f in fs if f is self._forms[f.e.name][0] or f is not self._forms[f.e.name][-1]]    # no raw fallbacks
        n = len(self.norm(line).split(" "))
        usage = sorted({f.usage() for f in shown}, key=lambda u: (
            u.split(" ")[0] != line.split(" ")[0], bool(re.search(r"\b\d", line)) != bool(re.search(r"N(?![A-Za-z])", u)),
            abs(len(self.norm(u).split(" ")) - n), u))
        if usage:
            raise LineError("cannot read this line. It must look like one of: " + "  |  ".join(usage[:6])
                            + ("  (N = a number)" if any(re.search(r"N(?![A-Za-z])", u) for u in usage[:6]) else ""))
        if re.fullmatch(r"[\w.]+:", line):
            a, b = self.label_name(0), self.label_name(1)
            raise LineError(f"labels must be named {a}, {b}, ... in order from the top")
        ops = {f.usage().split(" ")[0] for fs in self._index.values() for f in fs}
        near = difflib.get_close_matches(line.split(" ")[0], sorted(ops), 6, 0.5)
        raise LineError(f"there is no op `{line.split(' ')[0]}`" + (f"; similar: {' '.join(near)}" if near else ""))

    def norm(self, s):
        return re.sub(r"\s+", " ", s.replace(",", " ").replace("#", "")).strip().lower()


_VARIANTS = {}
VARIANT_NAMES = ["h0", "h1", "h2", "h2s", "h3", "h3l", "h4", "h5"]


def variant(name):
    if name not in _VARIANTS:
        import importlib
        _VARIANTS[name] = importlib.import_module(f"variants.{name}").V()
    return _VARIANTS[name]


# --------------------------------------------------------------------------------------------------- docs
# A doc is a listing with the syntax taken out: {"cell", "words", "kinds", "notes": {i: [text]},
# "gens": [{"start", "end", "use", "attrs": [(k, v)]}]}. Labels are derived from branch targets.

def labels(words, kinds, name=lambda j: f"L{j + 1}"):
    tg = set()
    for i, (w, k) in enumerate(zip(words, kinds)):
        if k != "x" or not (d := T.decode(w)):
            continue
        e, v = d
        for l, kd in e.fields:
            if kd in ("B26", "B19", "ADR"):
                o = Label(kd, l, False).off(v)
                t = 4 * i + o
                if 0 <= t <= 4 * len(words) and t % 4 == 0:
                    tg.add(t)
    return {t: name(j) for j, t in enumerate(sorted(tg))}


def render(V, doc):
    words, kinds = doc["words"], doc["kinds"]
    lab = labels(words, kinds, V.label_name)
    opens = {g["start"]: g for g in doc.get("gens", [])}
    closes = {}
    for g in doc.get("gens", []):
        closes.setdefault(g["end"], []).append(g)
    out = [h.format(cell=doc.get("cell", "cell")) for h in V.head]
    for i in range(len(words) + 1):
        if i in closes and i > 0:
            out += [V.gen_close for g in closes[i] if g["start"] != g["end"]]
        out += [V.note(t) for t in doc.get("notes", {}).get(i, [])]
        if 4 * i in lab:
            out.append(V.label(lab[4 * i]))
        if i in opens:
            g = opens[i]
            out.append(V.gen_open(g["use"], g["attrs"]))
            if g["start"] == g["end"]:
                out.append(V.gen_close)
        if i < len(words):
            out.append(V.render_word(words[i], kinds[i], {"i": i, "labels": lab}))
    out += V.foot
    return "\n".join(out) + "\n"


def parse(V, text, cell=None):
    """-> (doc, [LineError with .line]). Line numbers are 1-based file lines."""
    errs = []
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    elif not V.lenient:
        errs.append(LineError("the file must end with a newline", len(lines)))
    n0, n1 = 0, len(lines)
    if V.head:
        m = re.fullmatch(re.escape(V.head[0]).replace(re.escape("{cell}"), "([A-Za-z0-9_]+)"), lines[0].strip()) if lines else None
        if m:
            cell, n0 = m.group(1), 1
        elif not V.lenient:
            errs.append(LineError(f"first line must be {V.head[0].format(cell=cell or 'NAME')}", 1))
            n0 = 1
    if V.foot:
        if lines and lines[-1].strip() == V.foot[0]:
            n1 -= 1
        elif not V.lenient:
            errs.append(LineError(f"last line must be {V.foot[0]}", len(lines)))
    items, pending, labaddr, nw = [], [], {}, 0
    gens, open_g = [], None
    for ln in range(n0, n1):
        raw = lines[ln]
        line = raw.strip() if V.lenient else raw
        no = ln + 1
        if not line:
            if not V.lenient:
                errs.append(LineError("blank lines are not allowed", no))
            continue
        try:
            t = V.read_note(line)
            if t is not None:
                pending.append(t)
                continue
            g = V.read_gen_open(line)
            if g is not None:
                if open_g:
                    raise LineError("generator blocks do not nest")
                open_g = {"start": nw, "use": g[0], "attrs": g[1], "open": no}
                continue
            if V.read_gen_close(line):
                if not open_g:
                    raise LineError("generator close without open")
                open_g["end"], open_g["close"] = nw, no
                gens.append(open_g)
                open_g = None
                continue
            lab = V.read_label(line)
            if lab is not None:
                if lab in labaddr:
                    raise LineError(f"label {lab} defined twice")
                labaddr[lab] = 4 * nw
                continue
            line, tnote = V.split_comment(line)
            if tnote is not None:
                pending.append(tnote)
            items.append((no, nw, line, pending))
            pending = []
            nw += 1
        except LineError as ex:
            ex.line = no
            errs.append(ex)
    if open_g:
        errs.append(LineError("generator block is not closed", open_g["open"]))
    words, kinds, notes = [], [], {}
    labnames = {a: n for n, a in sorted(labaddr.items(), reverse=True)}
    for no, i, line, pn in items:
        if pn:
            notes[i] = pn
        try:
            try:
                d = V.read_data(line)
            except (ValueError, OverflowError):
                raise LineError("this is not a number that fits here")
            if d is not None:
                w, k = d
            else:
                w, k = V.parse_insn(line, {"i": i, "labaddr": labaddr, "labels": labnames}), "x"
        except LineError as ex:
            ex.line = no
            errs.append(ex)
            w, k = 0, "x"
        words.append(w)
        kinds.append(k)
    if pending:
        notes[len(words)] = pending
    doc = {"cell": cell or "cell", "words": words, "kinds": "".join(kinds), "notes": notes, "labaddr": labaddr,
           "gens": gens, "lines": [no for no, _, _, _ in items]}
    if not errs and not V.lenient:
        errs += canon_errors(V, text, doc)
    return doc, errs


def canon_errors(V, text, doc):
    a, b = text.split("\n"), render(V, doc).split("\n")
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        if op == "replace" and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                out.append(LineError(f"not canonical: write `{b[j1 + k]}`", i1 + k + 1))
        elif op == "delete":
            for k in range(i1, i2):
                out.append(LineError("not canonical: remove this line (a label nothing branches to?)", k + 1))
        else:
            out.append(LineError("not canonical: should read: " + " / ".join(f"`{x}`" for x in b[j1:j2]), i1 + 1))
    return out


def concepts(doc):
    """Variant-independent concept count: op (with its shape) + each non-shape field, per code word; 1 per data word
    or unknown word; 1 per label. Notes and generator wrappers are not counted."""
    n = len(labels(doc["words"], doc["kinds"]))
    for w, k in zip(doc["words"], doc["kinds"]):
        d = T.decode(w) if k == "x" else None
        n += 1 if d is None else 1 + sum(1 for l, kd in d[0].fields if kd not in SHAPE_KINDS)
    return n


# ----------------------------------------------------------------------------------------------- generators

def gen_source():
    """The prototype's gen.js: beside this file in a packet's check.pyz, else in ../ilk-mc-listing/."""
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        return __loader__.get_data(os.path.join(here, "gen.js")).decode()
    except (OSError, AttributeError):
        return open(os.path.join(here, "..", "ilk-mc-listing", "gen.js"), encoding="utf-8").read()


def gen_outputs(doc):
    """Run every generator of doc (the prototype's gen.js, all blocks in one node process).
    Returns one {"words", "kinds"} or {"error"} per block."""
    gens = doc.get("gens", [])
    if not gens:
        return []
    ds = [dict(g["attrs"], use=g["use"]) for g in gens]
    js = ("const m={exports:{}};new Function('module','require',process.argv[1])(m,{});const {GEN}=m.exports;const [bs,doc]=JSON.parse(process.argv[2]);"
          "const out=bs.map(b=>{try{return GEN[b.use]?GEN[b.use](b,doc):{error:'no generator '+b.use}}"
          "catch(e){return {error:String(e.message)}}});process.stdout.write(JSON.stringify(out))")
    r = subprocess.run(["node", "-e", js, gen_source(), json.dumps([ds, ds])], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("generator run failed: " + r.stderr[-400:])
    return json.loads(r.stdout)


def regen(V, text):
    """Parse, re-run generators, splice regenerated lines into the text (labels keep their names, so branch offsets
    are re-resolved), parse again. -> (text, doc, errors, [messages about regenerated blocks])."""
    doc, errs = parse(V, text)
    if errs or not doc["gens"]:
        return text, doc, errs, []
    outs = gen_outputs(doc)
    lines, msgs = text.split("\n"), []
    for g, out in sorted(zip(doc["gens"], outs), key=lambda p: -p[0]["open"]):
        if "error" in out:
            errs.append(LineError(f"generator {g['use']}: {out['error']}", g["open"]))
            continue
        s, e = g["start"], g["end"]
        if doc["words"][s:e] == out["words"] and doc["kinds"][s:e] == out["kinds"]:
            continue
        new = [V.render_word(w, k, {"i": s + j, "labels": {}}) for j, (w, k) in enumerate(zip(out["words"], out["kinds"]))]
        lines[g["open"]:g["close"] - 1] = new
        msgs.append(f"line {g['open']}: regenerated <{g['use']}> block ({e - s} -> {len(new)} words)")
    if errs or not msgs:
        return text, doc, errs, msgs
    text = "\n".join(lines)
    doc, errs = parse(V, text)
    return text, doc, errs, msgs
