"""Prototype lister and re-assembler for .ilk.a64.htm listings (design: proto/notes/ilk-mc-listing-design.md).
Words -> listing -> words, using the prototype table in a64.py. Not the implementation (task-ilk-mc-roundtrip)."""
import html, os, re, struct
import a64_proto as a64

LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEF"
REGK = {"X", "XS", "W", "WS", "V", "D"}
ARR = a64.ARR
FARR = a64.FARR
QW = {0: "64", 1: "128"}
LOGIC_Q = {0: "8b", 1: "16b"}
# op names: the Arm mnemonic of the encoding; a .form only where the table has several encodings for one mnemonic
NAME = {"ldp.d+": "ldp.dp", "stp.d!": "stp.dw", "ld1+": "ld1.p", "st1+": "st1.p", "ld1r+": "ld1r.p",
        "add.v": "add", "sub.v": "sub", "cmeq.v": "cmeq", "cmge.v": "cmge", "cmeq.0": "cmeq.z", "cmge.0": "cmge.z",
        "abs.v": "abs", "and.v": "and", "bic.v": "bic", "orr.v": "orr", "bit.v": "bit", "shl.v": "shl",
        "dup.g": "dup", "ins.g": "ins", "fmov.v": "fmov", "movi.s": "movi", "fcmlt.0": "fcmlt.z",
        "fmla.e": "fmla.x", "fmul.e": "fmul.x", "b.c": "b.c", "add.r": "add", "subs.r": "subs", "orr.r": "orr"}
ENTRY = {e[0]: e for e in a64.TAB}


def opname(name, vals):
    base = NAME.get(name, name)
    for kd, v in vals:
        if kd == "ARR":
            return f"{base}.{ARR.get(v, f'q{v[0]}z{v[1]}')}"
        if kd == "FARR":
            return f"{base}.{FARR.get(v, f'q{v[0]}s{v[1]}')}"
        if kd == "Q":
            return f"{base}.{(LOGIC_Q if name in ('and.v', 'bic.v', 'orr.v', 'bit.v') else QW)[v]}"
    return base


def f32(w):
    """Shortest decimal that reads back as this float32, for normal floats only (else None: render hex)."""
    if ((w >> 23) & 255) in (0, 255):
        return None
    x = struct.unpack("<f", struct.pack("<I", w))[0]
    for p in range(1, 10):
        s = f"{x:.{p}g}"
        if struct.unpack("<I", struct.pack("<f", float(s)))[0] == w:
            if "e" in s:
                return None                          # keep the grammar small: no exponent forms
            return s
    return None


def target(i, v, n):
    """A label target: a word boundary inside the cell, or its end. Anything else renders as @<signed byte offset>."""
    t = 4 * i + v
    return t if 0 <= t <= 4 * n and t % 4 == 0 else None


def labels(words, kinds):
    tg = set()
    for i, (w, k) in enumerate(zip(words, kinds)):
        if k == "x" and (d := a64.decode(w)):
            for kd, v in d[1]:
                if kd in ("B26", "B19", "ADR") and target(i, v, len(words)) is not None:
                    tg.add(4 * i + v)
    return {t: f"L{j + 1}" for j, t in enumerate(sorted(tg))}


def render(words, kinds, notes=None, annos=None):
    """Body lines. notes/annos: {word index: [line, ...]}; annotations go after the label, notes before it."""
    notes, annos = notes or {}, annos or {}
    lab = labels(words, kinds)
    out = []
    for i, (w, k) in enumerate(zip(words, kinds)):
        out += notes.get(i, [])
        if 4 * i in lab:
            out.append(lab[4 * i] + ":")
        out += annos.get(i, [])
        if k == "d":
            s = f32(w)
            out.append(f".f {s}" if s else f".w {w:08x}")
            continue
        d = a64.decode(w)
        if d is None:
            out.append(f".i {w:08x}")
            continue
        name, vals = d
        toks, kinds_ = [], []
        for kd, v in vals:
            if kd in ("ARR", "FARR", "Q"):
                continue
            kinds_.append(kd)
            if kd in REGK:
                toks.append(LETTERS[v])
            elif kd == "VE":
                toks.append(f"{LETTERS[v[0]]}{v[1]}")
            elif kd in ("B26", "B19", "ADR"):
                toks.append(lab.get(4 * i + v, f"@{v:+d}"))
            elif kd == "C":
                toks.append(a64.COND[v])
            else:
                toks.append(str(v))
        while toks and toks[-1] == "0" and kinds_[len(toks) - 1] in ("U", "S"):
            toks.pop()
        out.append(" ".join([opname(name, vals)] + toks))
    out += notes.get(len(words), [])
    if 4 * len(words) in lab:
        out.append(lab[4 * len(words)] + ":")
    return out


CDN = "https://cdn.jsdelivr.net/gh/subtleGradient/ilk-lang@mc-v1/ilk/mc/ilk-mc.js"   # tag: chosen by task-ilk-mc-viewer
STYLE = ("ilk-mc{display:block;white-space:pre;font-family:monospace}"
         "ilk-mc:before{content:'registers a-z A-F = 0-31, fields in Arm operand order, trailing zero fields dropped\\A';color:#888}"
         "ilk-note,ilk-inv,ilk-region{color:#666}ilk-inv:before{content:'inv ' attr(name) ': '}"
         "ilk-region:before{content:'region ' attr(name) ' ' attr(access) ': '}")


def prologue(path, cell, isa="a64"):
    up = os.path.relpath(os.path.join(ROOT, "ilk/mc/ilk-mc.js"), os.path.dirname(os.path.abspath(path)))
    return ["<!doctype html>", '<meta charset="utf-8">', f"<title>{cell}</title>", f"<style>{STYLE}</style>",
            f'<script defer src="{up}" onerror="document.head.append(Object.assign(document.createElement(\'script\'),'
            f'{{src:\'{CDN}\'}}))"></script>',
            f'<ilk-mc isa="{isa}" cell="{cell}">']


ROOT = os.environ.get("ILK_ROOT") or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def write(path, cell, words, kinds, notes=None, annos=None):
    lines = prologue(path, cell) + render(words, kinds, notes, annos) + ["</ilk-mc>"]
    text = "\n".join(lines) + "\n"
    open(path, "w", encoding="utf-8").write(text)
    return text


# ------------------------------------------------------------------------------------------- listing -> words

def parse(path):
    """Return (cell, words, kinds, annotations {word index: [(tag, attrs, text)]}). Rejects anything off-subset."""
    lines = open(path, encoding="utf-8").read().split("\n")
    assert lines[-1] == "", f"{path}: must end with one newline"
    lines = lines[:-1]
    m = re.fullmatch(r'<ilk-mc isa="a64" cell="([A-Za-z0-9_]+)">', lines[5])
    assert m, f"{path}:6: expected <ilk-mc isa=\"a64\" cell=...>"
    cell = m.group(1)
    want = prologue(path, cell)
    for n, (a, b) in enumerate(zip(lines[:6], want), 1):
        assert a == b, f"{path}:{n}: prologue differs from the canonical one"
    assert lines[-1] == "</ilk-mc>", f"{path}:{len(lines)}: expected </ilk-mc>"
    # <ilk-gen use=...> ... </ilk-gen> wrap generated lines; the wrapper is provenance only and is skipped here
    # (gen.js and `hello_exp.py gen` re-run it). Keep file line numbers for messages.
    GEN = re.compile(r'<ilk-gen use="[a-z0-9_]+"(?: [a-z]+="[^"<>&]*")*>|</ilk-gen>')
    numbered = [(n, l) for n, l in enumerate(lines[6:-1], 7) if not GEN.fullmatch(l)]
    body = [l for _, l in numbered]
    # pass 1: label positions
    pos, labs = 0, {}
    for n, l in numbered:
        if re.fullmatch(r"L[1-9][0-9]*:", l):
            labs[l[:-1]] = 4 * pos
        elif l.startswith("<ilk-"):
            pass
        else:
            pos += 1
    words, kinds, annos = [], [], {}
    pending = []
    for n, l in numbered:
        where = f"{path}:{n}"
        if re.fullmatch(r"L[1-9][0-9]*:", l):
            continue
        if l.startswith("<ilk-"):
            m = re.fullmatch(r'<(ilk-note|ilk-inv|ilk-region)((?: [a-z]+="[^"<>&]*")*)>([^<]*)</\1>', l)
            assert m, f"{where}: not an allowed element line"
            text = m.group(3)
            assert not re.search(r"&(?!(lt|gt|amp);)", text), f"{where}: only &lt; &gt; &amp; are allowed"
            pending.append((m.group(1), m.group(2).strip(), html.unescape(text)))
            continue
        i = len(words)
        if pending:
            annos[i], pending = pending, []
        if l.startswith(".f ") or l.startswith(".w "):
            w = struct.unpack("<I", struct.pack("<f", float(l[3:])))[0] if l[1] == "f" else int(l[3:], 16)
            words.append(w), kinds.append("d")
        elif l.startswith(".i "):
            words.append(int(l[3:], 16)), kinds.append("x")
        else:
            words.append(assemble(l, 4 * i, labs, where)), kinds.append("x")
    if pending:
        annos[len(words)] = pending
    # canonical form: re-rendering must give back the same body (rejects non-canonical spellings)
    notes_ = {}
    ann_ = {}
    for i, items in annos.items():
        for tag, attrs, text in items:
            line = f"<{tag}{(' ' + attrs) if attrs else ''}>{html.escape(text, quote=False)}</{tag}>"
            (notes_ if tag == "ilk-note" else ann_).setdefault(i, []).append(line)
    again = render(words, kinds, notes_, ann_)
    for (n, a), b in zip(numbered, again):
        assert a == b, f"{path}:{n}: not canonical: {a!r} renders as {b!r}"
    assert len(body) == len(again), f"{path}: body length differs on re-render"
    return cell, words, kinds, annos


REV = None


def assemble(line, at, labs, where):
    global REV
    if REV is None:
        REV = {}
        for name, mask, val, pos, fields in a64.TAB:
            REV.setdefault(NAME.get(name, name), []).append(name)
    toks = line.split(" ")
    op, args = toks[0], toks[1:]
    for base in sorted(REV, key=len, reverse=True):
        if op == base or op.startswith(base + "."):
            suffix = op[len(base) + 1:]
            for name in REV[base]:
                w = try_encode(name, suffix, args, at, labs)
                if w is not None:
                    return w
    raise AssertionError(f"{where}: no admitted encoding spells {line!r}")


def try_encode(name, suffix, args, at, labs):
    _, mask, val, pos, fields = ENTRY[name]
    w = val
    flds = [(l, k) for l, k in fields if k not in ("ARR", "FARR", "Q")]
    shape = [(l, k) for l, k in fields if k in ("ARR", "FARR", "Q")]
    if bool(shape) != bool(suffix):
        return None

    def put(letter, v):
        nonlocal w
        bits = pos[letter]
        if v < 0 or v >= 1 << len(bits):
            raise ValueError
        for j, b in enumerate(bits):
            w |= ((v >> (len(bits) - 1 - j)) & 1) << b
    try:
        if shape:
            kd = shape[0][1]
            if kd == "ARR":       # every (q, size), reserved ones included, spelled as opname spells it
                q, z = next((q, z) for q in (0, 1) for z in range(4) if ARR.get((q, z), f"q{q}z{z}") == suffix)
                put("q", q), put("z", z)
            elif kd == "FARR":
                q, s = next((q, s) for q in (0, 1) for s in (0, 1) if FARR.get((q, s), f"q{q}s{s}") == suffix)
                put("q", q), put("s", s)
            else:
                tab = LOGIC_Q if name in ("and.v", "bic.v", "orr.v", "bit.v") else QW
                put("q", next(k for k, s in tab.items() if s == suffix))
        if len(args) > len(flds):
            return None
        args = args + ["0"] * (len(flds) - len(args))
        for (letter, kd), a in zip(flds, args):
            if kd in REGK:
                put(letter, LETTERS.index(a)) if len(a) == 1 and a in LETTERS else (_ for _ in ()).throw(ValueError)
            elif kd == "VE":
                r, ix = LETTERS.index(a[0]), int(a[1:])
                put("M", r >> 4), put("m", r & 15), put("H", ix >> 1), put("L", ix & 1)
            elif kd in ("B26", "B19", "ADR"):
                off = labs[a] - at if a in labs else int(a[1:])
                if kd == "ADR":
                    put("i", (off >> 2) & ((1 << 19) - 1)), put("l", off & 3)
                else:
                    if off % 4:
                        raise ValueError
                    n = 26 if kd == "B26" else 19
                    put("i", (off // 4) & ((1 << n) - 1))
            elif kd == "C":
                put(letter, a64.COND.index(a))
            elif kd == "S":
                v, n = int(a), len(pos[letter])
                put(letter, v & ((1 << n) - 1))
            else:
                put(letter, int(a))
    except (ValueError, StopIteration, KeyError, IndexError):
        return None
    d = a64.decode(w)
    return w if d and d[0] == name else None
