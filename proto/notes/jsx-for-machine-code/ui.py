#!/usr/bin/env python3
"""UI notation lab: five surface notations, one IR, a checker and a headless host. Stdlib only.

    python3 ui.py check   NOTATION FILE        # parse + check; prints the label reached and what is missing
    python3 ui.py snap    NOTATION FILE        # the semantic snapshot an agent reads (JSON)
    python3 ui.py tui     NOTATION FILE        # deterministic text layout: rects as numbers + the frame
    python3 ui.py rows    NOTATION FILE        # the canonical wire rows (what a machine-code host walks)

NOTATION is one of: xml, indent, sexp, rows, json (see spec/). The vocabulary, value types and actions come
from vocab.toml; nothing about them is hard-coded here. See ../jsx-for-machine-code.md.

Labels this tool prints, lowest first (each earned only by its own check):
    parsed     the text parses in its notation
    vocab      every role, attribute, state type and action verb is in vocab.toml
    wired      every bind, action and {interpolation} names declared state of the right type
    accepted   the headless host instantiates it and renders a snapshot
    task       (tasks.py) the app's scripted transcript passes
"""
import json, re, sys, tomllib, xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
VOCAB = tomllib.loads((HERE / "vocab.toml").read_text())
ROLES = VOCAB["role"]
TYPES = VOCAB["types"]
VERBS = set(VOCAB["actions"])
LADDER = ["parsed", "vocab", "wired", "accepted", "task"]
RULE = dict(VOCAB["rules"]["r3"])  # the rules in force (vocab.toml [rules]); set_rev switches them


def set_rev(rev):
    RULE.clear(); RULE.update(VOCAB["rules"][rev])


def ctype(t):
    t = str(t)
    return VOCAB["type_alias"].get(t.lower(), t) if RULE["aliases"] else t


class Bad(Exception):
    pass


@dataclass
class Node:
    role: str
    label: str = ""
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)


@dataclass
class App:
    title: str
    state: dict  # name -> [type, init]
    root: Node


# ---------- shared value parsing ----------

def parse_init(typ, tok):
    if tok is None or tok == "":
        return json.loads(json.dumps(TYPES.get(typ, None)))
    if isinstance(tok, (int, float, bool, list)) and not isinstance(tok, str):
        return tok
    t = str(tok).strip()
    if typ == "num":
        return float(t)
    if typ == "bool":
        if t.lower() in ("true", "false"):
            return t.lower() == "true"
        raise Bad(f"bool init {t!r}")
    if typ == "list":
        if t.startswith("["):
            inner = t[1:-1].strip()
            return [x.strip().strip('"') for x in inner.split(",")] if inner else []
        raise Bad(f"list init {t!r}")
    if typ == "text":
        return t[1:-1] if len(t) >= 2 and t[0] == t[-1] == '"' else t
    raise Bad(f"unknown state type {typ!r}")


def norm_attr(k, v):
    if k in ("min", "max", "step"):
        return float(v)
    if k == "secure":
        return v is True or str(v).lower() in ("true", "1", "yes")
    if k == "options":
        if isinstance(v, list):
            return [str(x) for x in v]
        return [x.strip() for x in str(v).split(",") if x.strip()]
    return v if isinstance(v, str) else str(v)


def mknode(role, label, attrs, children):
    return Node(role, label or "", {k: norm_attr(k, v) for k, v in attrs.items()}, children)


# ---------- the five surface notations ----------

def extract(text):
    """The code an answer holds: the first fenced block if any, minus <think>; else the whole text."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    m = re.search(r"```[^\n]*\n(.*?)```", text, re.S)
    if m:
        return m.group(1)
    m = re.search(r"```[^\n]*\n(.*)$", text, re.S)  # unterminated fence
    return m.group(1) if m else text


def p_xml(src):
    try:
        root = ET.fromstring(src.strip())
    except ET.ParseError as e:
        raise Bad(f"xml: {e}")
    if root.tag != "app":
        raise Bad("xml: root must be <app>")
    state = {}

    def conv(el):
        kids = []
        for c in el:
            if c.tag == "state":
                n, t = c.get("name"), c.get("type")
                if not n or not t:
                    raise Bad("xml: <state> needs name and type")
                t = ctype(t); state[n] = [t, parse_init(t, c.get("value"))]
            else:
                kids.append(conv(c))
        a = dict(el.attrib)
        label = a.pop("label", None)
        if label is None and el.tag != "app":
            label = (el.text or "").strip()  # JSX habit: <button>+</button>
        return mknode(el.tag, label, a, kids)

    title = root.get("title", "")
    r = conv(root)
    r.attrs.pop("title", None)
    r.label = title
    return App(title, state, r)


def _tokens(line):
    """Line tokens by the walker's rule (walk.py is normative; jsx-for-machine-code.md §6.1): a token is a bare
    word, a quoted string, or key=value where the value is bare or quoted. A quote runs to the next quote of the
    same kind: no escapes, no shell-style concatenation, and a closing quote must be followed by space or end."""
    out, i, n = [], 0, len(line)
    while i < n:
        if line[i] == " ":
            i += 1; continue
        j = i
        while j < n and line[j] not in " \"'":
            j += 1
        if j < n and line[j] in "\"'" and (j == i or line[j - 1] == "="):
            q = line[j]
            k = line.find(q, j + 1)
            if k < 0:
                raise Bad(f"unterminated quote: {line!r}")
            if k + 1 < n and line[k + 1] != " ":
                raise Bad(f"text right after a closing quote: {line!r}")
            out.append(line[i:j] + line[j + 1:k]); i = k + 1
        elif j < n and line[j] in "\"'":
            raise Bad(f"quote inside a word: {line!r}")
        else:
            out.append(line[i:j]); i = j
    return out


def _role_line(toks):
    role, label, attrs = toks[0], None, {}
    for t in toks[1:]:
        if "=" in t and re.match(r"^[A-Za-z_]+=", t):
            k, v = t.split("=", 1)
            attrs[k] = v
        elif label is None:
            label = t
        else:
            raise Bad(f"stray token {t!r} after label")
    return role, label, attrs


def p_indent(src):
    lines = [l.rstrip() for l in src.replace("\t", "  ").splitlines() if l.strip() and not l.strip().startswith("#")]
    if not lines:
        raise Bad("empty")
    toks = _tokens(lines[0])
    if toks[0] == "app":
        root, body = Node("app", toks[1] if len(toks) > 1 else ""), lines[1:]
    elif RULE["implicit_app"]:
        root, body = Node("app", ""), lines
    else:
        raise Bad("first line must be: app \"Title\"")
    state, stack = {}, [(-1, root)]
    for l in body:
        ind = len(l) - len(l.lstrip())
        toks = _tokens(l)
        if toks[0] == "state":
            if len(toks) < 3:
                raise Bad(f"state needs name and type: {l!r}")
            toks[2] = ctype(toks[2])
            state[toks[1]] = [toks[2], parse_init(toks[2], " ".join(toks[3:]) if len(toks) > 3 else None)]
            if len(toks) > 3 and toks[2] == "text":
                state[toks[1]][1] = toks[3]
            continue
        role, label, attrs = _role_line(toks)
        n = mknode(role, label, attrs, [])
        while stack[-1][0] >= ind:
            stack.pop()
        stack[-1][1].children.append(n)
        stack.append((ind, n))
    return App(root.label, state, root)


def _sexp_read(src):
    toks = re.findall(r'\(|\)|"(?:[^"\\]|\\.)*"|[^\s()]+', src)
    pos = 0

    def rd():
        nonlocal pos
        if pos >= len(toks):
            raise Bad("sexp: unexpected end")
        t = toks[pos]; pos += 1
        if t == "(":
            out = []
            while pos < len(toks) and toks[pos] != ")":
                out.append(rd())
            if pos >= len(toks):
                raise Bad("sexp: missing )")
            pos += 1
            return out
        if t == ")":
            raise Bad("sexp: unexpected )")
        if t.startswith('"'):
            return ("str", json.loads(t) if "\\" in t else t[1:-1])
        return t

    v = rd()
    if pos != len(toks):
        raise Bad("sexp: text after the top form")
    return v


def p_sexp(src):
    form = _sexp_read(src.strip())
    if not isinstance(form, list) or not form or form[0] != "app":
        raise Bad("sexp: top form must be (app ...)")
    state = {}

    def val(x):
        return x[1] if isinstance(x, tuple) else x

    def conv(f):
        if not isinstance(f, list) or not f or isinstance(f[0], (list, tuple)):
            raise Bad(f"sexp: not a form: {f!r}")
        role, label, attrs, kids, i = f[0], None, {}, [], 1
        while i < len(f):
            x = f[i]
            if isinstance(x, list):
                if x and x[0] == "state":
                    if len(x) < 3:
                        raise Bad("sexp: (state name type [init])")
                    t = ctype(x[2]); state[x[1]] = [t, parse_init(t, val(x[3]) if len(x) > 3 else None)]
                else:
                    kids.append(conv(x))
            elif isinstance(x, str) and x.startswith(":"):
                if i + 1 >= len(f):
                    raise Bad(f"sexp: {x} needs a value")
                attrs[x[1:]] = val(f[i + 1]); i += 1
            elif label is None:
                label = val(x)
            else:
                raise Bad(f"sexp: stray {x!r}")
            i += 1
        return mknode(role, label, attrs, kids)

    r = conv(form)
    return App(r.label, state, r)


def p_rows(src):
    nodes, state, root = {}, {}, None
    for l in src.splitlines():
        if not l.strip() or l.strip().startswith("#"):
            continue
        toks = _tokens(l)
        if toks[0] == "state":
            if len(toks) < 3:
                raise Bad(f"state needs name and type: {l!r}")
            t = ctype(toks[2]); state[toks[1]] = [t, parse_init(t, toks[3] if len(toks) > 3 else None)]
            continue
        if len(toks) < 3:
            raise Bad(f"row needs: ID PARENT ROLE: {l!r}")
        nid, parent = toks[0], toks[1]
        role, label, attrs = _role_line(toks[2:])
        n = mknode(role, label, attrs, [])
        if nid in nodes:
            raise Bad(f"duplicate id {nid}")
        nodes[nid] = n
        if parent == "-":
            if root:
                raise Bad("two roots")
            root = n
        elif parent in nodes:
            nodes[parent].children.append(n)
        else:
            raise Bad(f"parent {parent} not defined before row {nid}")
    if not root or root.role != "app":
        raise Bad("rows: first root must be app")
    return App(root.label, state, root)


def p_json(src):
    try:
        d = json.loads(src)
    except json.JSONDecodeError as e:
        raise Bad(f"json: {e}")
    if not isinstance(d, dict) or "ui" not in d:
        raise Bad('json: needs {"title", "state", "ui"}')
    state = {}
    for s in d.get("state", []):
        t = ctype(s["type"]); state[s["name"]] = [t, parse_init(t, s.get("value"))]

    def conv(o):
        if not isinstance(o, dict) or "role" not in o:
            raise Bad(f"json: node needs role: {str(o)[:60]}")
        a = {k: v for k, v in o.items() if k not in ("role", "label", "children")}
        return mknode(o["role"], o.get("label"), a, [conv(c) for c in o.get("children", [])])

    return App(d.get("title", ""), state, Node("app", d.get("title", ""), {}, [conv(c) for c in d["ui"]]))


PARSERS = {"xml": p_xml, "indent": p_indent, "sexp": p_sexp, "rows": p_rows, "json": p_json}


def parse(notation, text):
    try:
        app = PARSERS[notation](extract(text))
        if RULE["infer"]:
            infer(app)
        return app
    except Bad:
        raise
    except (KeyError, ValueError, TypeError, IndexError, AttributeError) as e:
        raise Bad(f"{notation}: {type(e).__name__}: {e}")


# ---------- actions ----------

VALUE = r'(-?\d+(?:\.\d+)?|true|false|"[^"]*"|[A-Za-z_]\w*)'
ACT = {
    "set": re.compile(rf"^set\s+([A-Za-z_]\w*)\s*=\s*{VALUE}$"),
    "add": re.compile(rf"^add\s+([A-Za-z_]\w*)\s+{VALUE}$"),
    "toggle": re.compile(r"^toggle\s+([A-Za-z_]\w*)$"),
    "push": re.compile(rf"^push\s+([A-Za-z_]\w*)\s+{VALUE}$"),
    "drop": re.compile(rf"^drop\s+([A-Za-z_]\w*)\s+{VALUE}$"),
    "clear": re.compile(r"^clear\s+([A-Za-z_]\w*)$"),
}


CALC = re.compile(rf"^set\s+([A-Za-z_]\w*)\s*=\s*{VALUE}\s*([+-])\s*{VALUE}$")
UPD = re.compile(rf"^set\s+([A-Za-z_]\w*)\s*([+-])=\s*{VALUE}$")
DROP_PICKED = re.compile(r"^drop\s+([A-Za-z_]\w*)$")


PICKED = ("picked", "selected", "it", "selection")
ENGLISH = [  # r3, vocab.toml [rules]: HyperTalk-style statements -> canonical tuples
    (re.compile(rf"^add\s+{VALUE}\s+to\s+([A-Za-z_]\w*)$"), "addto"),
    (re.compile(rf"^subtract\s+{VALUE}\s+from\s+([A-Za-z_]\w*)$"), "subfrom"),
    (re.compile(rf"^(?:remove|delete)\s+{VALUE}\s+from\s+([A-Za-z_]\w*)$"), "removefrom"),
    (re.compile(rf"^put\s+{VALUE}\s+into\s+([A-Za-z_]\w*)$"), "putinto"),
    (re.compile(rf"^set\s+([A-Za-z_]\w*)\s+to\s+{VALUE}$"), "setto"),
]


def _english(stmt, state):
    for rx, kind in ENGLISH:
        m = rx.match(stmt)
        if not m:
            continue
        a, b = m.groups()
        if kind == "addto":
            v, x = a, b
            num = re.match(r"^-?\d", v) or (state and v in state and state[v][0] == "num") or \
                (state and x in state and state[x][0] == "num")
            return ("calc", x, x, "+", v) if num else ("push", x, v)
        if kind == "subfrom":
            return ("calc", b, b, "-", a)
        if kind == "removefrom":
            return ("drop", b, None) if a in PICKED else ("drop", b, a)
        if kind == "putinto":
            return ("set", b, a)
        if kind == "setto":
            return ("set", a, b)
    return None


def parse_actions(s, state=None):
    """Statements -> tuples: (verb, X, V) for the six verbs, ("calc", X, A, op, B) for r2 arithmetic,
    ("drop", L, None) for r2's drop-the-picked-item. r3's English forms map onto the same tuples; `add V to X`
    needs `state` (or a number V) to tell a sum from a push, and is a push otherwise."""
    out = []
    for stmt in [x.strip() for x in str(s).split(";") if x.strip()]:
        if RULE["english"]:
            stmt = stmt.replace("${", "{")
            stmt = re.sub(r"'([^'\"]*)'", r'"\1"', stmt)
            stmt = re.sub(r"^(remove|delete)\s+(?:the\s+)?(picked|selected)(?:\s+item)?\s+", r"\1 \2 ", stmt)
        if RULE["arith"]:  # {name} outside a "string" means the name
            stmt = "".join(seg if k % 2 else re.sub(r"\{([A-Za-z_]\w*)\}", r"\1", seg)
                           for k, seg in enumerate(re.split(r'("[^"]*")', stmt)))
        if RULE["english"] and (e := _english(stmt, state)):
            out.append(e)
            continue
        verb = stmt.split()[0]
        if verb not in VERBS or verb not in ACT:
            raise Bad(f"unknown action {stmt!r}")
        m = ACT[verb].match(stmt)
        if m:
            out.append((verb, *m.groups()))
            continue
        if RULE["arith"] and (m := CALC.match(stmt)):
            out.append(("calc", *m.groups()))
            continue
        if RULE["arith"] and (m := UPD.match(stmt)):
            out.append(("calc", m.group(1), m.group(1), m.group(2), m.group(3)))
            continue
        if RULE["list_pick"] and (m := DROP_PICKED.match(stmt)):
            out.append(("drop", m.group(1), None))
            continue
        raise Bad(f"malformed action {stmt!r}")
    return out


def canon_actions(s, state=None):
    """The one spelling the wire carries for each action (ui.rows)."""
    out = []
    for a in parse_actions(s, state):
        if a[0] == "calc":
            out.append(f"set {a[1]} = {a[2]} {a[3]} {a[4]}")
        else:
            v = a[2] if len(a) > 2 else None
            out.append(" ".join(x for x in (a[0], a[1], "=" if a[0] == "set" else None, v) if x))
    return "; ".join(out)


def infer(app):
    """r2: give every used-but-undeclared name a type (vocab.toml [rules], the order is written there)."""
    st = app.state

    def put(name, t):
        if name and re.match(r"^[A-Za-z_]\w*$", name) and name not in st and t in TYPES:
            st[name] = [t, json.loads(json.dumps(TYPES[t]))]

    nodes = [n for n, _ in walk(app.root)]
    for n in nodes:
        if n.role in ROLES and ROLES[n.role]["bind"] and isinstance(n.attrs.get("bind"), str):
            put(n.attrs["bind"], ROLES[n.role]["bind"])
        if n.role == "list" and isinstance(n.attrs.get("select"), str):
            put(n.attrs["select"], "text")
    acts = []
    for n in nodes:
        if "press" in n.attrs:
            try:
                acts += parse_actions(n.attrs["press"], st)
            except Bad:
                pass
    for a in acts:
        v = a[0]
        if v == "calc":
            for x in (a[1], a[2], a[4]):
                if not re.match(r"^-?\d", x):
                    put(x, "num")
        elif v == "add":
            put(a[1], "num")
            if a[2] and not re.match(r"^-?\d", a[2]):
                put(a[2], "num")
        elif v == "toggle":
            put(a[1], "bool")
        elif v in ("push", "drop"):
            put(a[1], "list")
            if a[2] and not a[2].startswith('"'):
                put(a[2], "text")
    for a in acts:
        if a[0] == "set":
            t = vtype(a[2], st)
            put(a[1], t if isinstance(t, str) else "text")
            if isinstance(t, tuple):
                put(a[2], st.get(a[1], ["text"])[0])
    for n in nodes:
        for r in interp_refs(n.label):
            put(r, "text")
    for a in acts:
        if a[0] == "set" and a[2].startswith('"'):
            for r in interp_refs(a[2]):
                put(r, "text")


def vtype(tok, state):
    if tok is None:
        return None
    if re.match(r"^-?\d", tok):
        return "num"
    if tok in ("true", "false"):
        return "bool"
    if tok.startswith('"'):
        return "text"
    return state[tok][0] if tok in state else ("?", tok)


def interp_refs(s):
    return re.findall(r"\{([A-Za-z_]\w*)\}", s or "")


# ---------- checker ----------

def walk(n, depth=0):
    yield n, depth
    for c in n.children:
        yield from walk(c, depth + 1)


def check(app):
    """Returns (label, problems). Label = highest rung of parsed/vocab/wired reached."""
    vprobs, wprobs = [], []
    for t, _ in app.state.values():
        if t not in TYPES:
            vprobs.append(f"unknown state type {t!r}")
    for n, d in walk(app.root):
        if n.role not in ROLES:
            vprobs.append(f"unknown role {n.role!r}")
            continue
        spec = ROLES[n.role]
        if d > 0 and n.role == "app":
            vprobs.append("app inside app")
        if spec["kind"] == "leaf" and n.children:
            vprobs.append(f"{n.role} cannot have children")
        for k in n.attrs:
            if k not in spec["attrs"]:
                vprobs.append(f"{n.role} takes no attribute {k!r}")
        if spec["bind"]:
            b = n.attrs.get("bind")
            if not b:
                wprobs.append(f"{n.role} {n.label!r} needs bind=")
            elif b not in app.state:
                wprobs.append(f"{n.role} binds undeclared {b!r}")
            elif app.state[b][0] != spec["bind"]:
                wprobs.append(f"{n.role} binds {b!r} of type {app.state[b][0]}, needs {spec['bind']}")
        if n.role == "button" and not n.attrs.get("press"):
            wprobs.append(f"button {n.label!r} has no press")
        if n.role == "select" and not n.attrs.get("options"):
            wprobs.append(f"select {n.label!r} has no options")
        if n.role == "slider" and n.attrs.get("min", 0) >= n.attrs.get("max", 100):
            wprobs.append("slider min >= max")
        if n.role == "list" and n.attrs.get("select"):
            s = n.attrs["select"]
            if s not in app.state or app.state[s][0] != "text":
                wprobs.append(f"list select {s!r} must be declared text state")
        for r in interp_refs(n.label):
            if r not in app.state:
                wprobs.append(f"{{{r}}} in {n.label!r} is undeclared")
        if "press" in n.attrs:
            try:
                acts = parse_actions(n.attrs["press"], app.state)
            except Bad as e:
                vprobs.append(str(e))
                continue
            for verb, x, *rest in acts:
                v = rest[0] if rest else None
                if verb == "calc":
                    for y in (x, rest[0], rest[2]):
                        if not re.match(r"^-?\d", y) and (y not in app.state or app.state[y][0] != "num"):
                            wprobs.append(f"set {x} = {rest[0]} {rest[1]} {rest[2]}: {y!r} is not declared num")
                    continue
                if verb == "drop" and v is None:
                    if x not in app.state or app.state[x][0] != "list":
                        wprobs.append(f"drop {x}: not a declared list")
                    continue
                if x not in app.state:
                    wprobs.append(f"{verb} {x}: undeclared")
                    continue
                tx, tv = app.state[x][0], vtype(v, app.state)
                if isinstance(tv, tuple):
                    wprobs.append(f"{verb} {x} {v}: {v!r} undeclared")
                    continue
                if v and v.startswith('"'):
                    for r in interp_refs(v):
                        if r not in app.state:
                            wprobs.append(f"{{{r}}} in action is undeclared")
                need = {"set": (tx, tx), "add": ("num", "num"), "toggle": ("bool", None), "push": ("list", "text"),
                        "drop": ("list", "text"), "clear": (tx, None)}[verb]
                if tx != need[0] or (need[1] and tv != need[1]):
                    wprobs.append(f"{verb} {x}({tx}) {v or ''}: type mismatch")
    if vprobs:
        return "parsed", vprobs + wprobs
    if wprobs:
        return "vocab", wprobs
    return "wired", []


def laws(app):
    """Agent-addressability laws over the tree (lints; not gates). Returns broken-law strings."""
    out, seen = [], {}
    for n, _ in walk(app.root):
        if n.role in ROLES and ROLES[n.role]["acts"]:
            if not n.label.strip():
                out.append(f"L1 every actionable control has a label: {n.role} has none")
            key = (n.role, n.label)
            if key in seen:
                out.append(f"L2 labels are unique per role: two {n.role} {n.label!r}")
            seen[key] = 1
        if n.role == "textfield" and re.search(r"pass", n.label, re.I) and not n.attrs.get("secure"):
            out.append(f"L3 a password field is secure: {n.label!r} is not")
    return out


# ---------- headless host ----------

def fmt(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    if isinstance(v, list):
        return ", ".join(v)
    return str(v)


class Host:
    """The reference interpreter. State lives here; the tree is re-read on every snapshot (retained, keyed by order)."""

    def __init__(self, app):
        self.app = app
        self.state = {k: json.loads(json.dumps(v[1])) for k, v in app.state.items()}
        self.log = []
        self.picked = {}

    def text(self, s):
        return re.sub(r"\{([A-Za-z_]\w*)\}", lambda m: fmt(self.state.get(m.group(1), "")), s or "")

    def value(self, tok):
        if re.match(r"^-?\d", tok):
            return float(tok)
        if tok in ("true", "false"):
            return tok == "true"
        if tok.startswith('"'):
            return self.text(tok[1:-1])
        return json.loads(json.dumps(self.state[tok]))

    def nodes(self):
        return [n for n, _ in walk(self.app.root) if n.role != "app"]

    def snapshot(self):
        out = []
        for i, n in enumerate(self.nodes()):
            spec = ROLES[n.role]
            e = {"ref": f"n{i}", "role": n.role, "label": self.text(n.label)}
            b = n.attrs.get("bind")
            if b:
                e["value"] = self.state[b]
            if n.role == "slider":
                e["min"], e["max"] = n.attrs.get("min", 0.0), n.attrs.get("max", 100.0)
            if n.role == "select":
                e["options"] = n.attrs["options"]
            if n.role == "textfield" and n.attrs.get("secure"):
                e["secure"] = True
                e["value"] = "•" * len(self.state[b])
            if n.role == "list":
                e["picked"] = self.picked.get(b)
            if spec["acts"]:
                e["actions"] = spec["acts"]
            out.append(e)
        return out

    def act(self, ref, verb, arg=None):
        n = self.nodes()[int(ref[1:])]
        if verb not in ROLES[n.role]["acts"]:
            raise Bad(f"{n.role} cannot {verb}")
        b = n.attrs.get("bind")
        if verb == "press":
            for v, x, *rest in parse_actions(n.attrs["press"], self.app.state):
                y = rest[0] if rest else None
                if v == "calc":
                    a, b = self.value(rest[0]), self.value(rest[2])
                    self.state[x] = float(a) + float(b) if rest[1] == "+" else float(a) - float(b)
                elif v == "drop" and y is None:
                    p = self.picked.get(x)
                    if p in self.state[x]:
                        self.state[x] = list(self.state[x]); self.state[x].remove(p)
                    self.picked.pop(x, None)
                elif v == "set":
                    self.state[x] = self.value(y)
                elif v == "add":
                    self.state[x] = float(self.state[x]) + self.value(y)
                elif v == "toggle":
                    self.state[x] = not self.state[x]
                elif v == "push":
                    self.state[x] = self.state[x] + [str(self.value(y))]
                elif v == "drop":
                    y = self.value(y)
                    if y in self.state[x]:
                        self.state[x] = list(self.state[x]); self.state[x].remove(y)
                elif v == "clear":
                    self.state[x] = json.loads(json.dumps(TYPES[self.app.state[x][0]]))
        elif verb == "type":
            self.state[b] = str(arg)
        elif verb == "toggle":
            self.state[b] = not self.state[b]
        elif verb == "set":
            lo, hi = n.attrs.get("min", 0.0), n.attrs.get("max", 100.0)
            if not lo <= float(arg) <= hi:
                raise Bad(f"slider value {arg} outside {lo}..{hi}")
            self.state[b] = float(arg)
        elif verb == "choose":
            if arg not in n.attrs["options"]:
                raise Bad(f"{arg!r} not an option")
            self.state[b] = arg
        elif verb == "pick":
            if arg not in self.state[b]:
                raise Bad(f"{arg!r} not in the list")
            self.picked[b] = arg
            if n.attrs.get("select"):
                self.state[n.attrs["select"]] = arg
        self.log.append((ref, verb, arg))


def accept(app):
    """`accepted`: instantiate and snapshot. Returns (ok, problem)."""
    try:
        Host(app).snapshot()
        return True, ""
    except Exception as e:  # noqa: BLE001 - any failure here is the host refusing the program
        return False, f"{type(e).__name__}: {e}"


# ---------- deterministic text layout (the TUI host, and numbers to assert on) ----------

def leaf_text(h, n):
    s = h.state
    b = n.attrs.get("bind")
    lab = h.text(n.label)
    if n.role == "text":
        return [lab]
    if n.role == "button":
        return [f"[ {lab} ]"]
    if n.role == "textfield":
        v = "•" * len(s[b]) if n.attrs.get("secure") else s[b]
        return [f"{lab}: [{v:<12}]"]
    if n.role in ("switch", "checkbox"):
        mark = ("[on] " if s[b] else "[off]") if n.role == "switch" else ("[x]" if s[b] else "[ ]")
        return [f"{mark} {lab}"]
    if n.role == "slider":
        lo, hi = n.attrs.get("min", 0.0), n.attrs.get("max", 100.0)
        k = round(10 * (s[b] - lo) / (hi - lo))
        return [f"{lab} [{'=' * k}{'-' * (10 - k)}] {fmt(s[b])}"]
    if n.role == "select":
        return [f"{lab} < {s[b] or '-'} v >"]
    if n.role == "list":
        pick = h.picked.get(b)
        return ([lab] if lab else []) + [("> " if it == pick else "  ") + it for it in s[b]] or ["  (empty)"]
    return [lab]


def layout(h, n=None, x=0, y=0, rects=None):
    """Returns (w, h, rects). Column stacks, row places side by side with gap 1, group adds a title line + indent 2."""
    n = n or h.app.root
    rects = [] if rects is None else rects
    if ROLES[n.role]["kind"] == "leaf":
        lines = leaf_text(h, n)
        w, ht = max((len(l) for l in lines), default=0), len(lines)
        rects.append({"role": n.role, "label": h.text(n.label), "x": x, "y": y, "w": w, "h": ht, "lines": lines})
        return w, ht, rects
    cx, cy, W, H = x, y, 0, 0
    if n.role in ("group", "app"):
        title = h.text(n.label)
        rects.append({"role": n.role, "label": title, "x": x, "y": y, "w": len(title), "h": 1, "lines": [title]})
        cy, H, W = y + 1, 1, len(title)
        cx = x + (2 if n.role == "group" else 0)
    for c in n.children:
        w, ht, _ = layout(h, c, cx, cy, rects)
        if n.role == "row":
            cx += w + 1; W = cx - x - 1; H = max(H, ht)
        else:
            cy += ht; H = cy - y; W = max(W, cx - x + w)
    return W, H, rects


def frame(h):
    W, H, rects = layout(h)
    grid = [[" "] * W for _ in range(H)]
    for r in rects:
        for i, l in enumerate(r["lines"]):
            for j, ch in enumerate(l):
                if r["y"] + i < H and r["x"] + j < W:
                    grid[r["y"] + i][r["x"] + j] = ch
    return "\n".join("".join(row).rstrip() for row in grid)


# ---------- canonical wire rows ----------

def rows(app):
    """One line per node, depth-first: DEPTH<TAB>ROLE<TAB>LABEL<TAB>k=v... State rows first, as `S`.
    A host reads them with a byte scanner and a depth stack; see jsx-for-machine-code.md, "Wire"."""
    out = [f"S\t{k}\t{t}\t{json.dumps(v)}" for k, (t, v) in app.state.items()]
    for n, d in walk(app.root):
        a = {k: (canon_actions(v, app.state) if k == "press" else v) for k, v in n.attrs.items()}
        attrs = "\t".join(f"{k}={','.join(v) if isinstance(v, list) else fmt(v)}" for k, v in a.items())
        out.append(f"{d}\t{n.role}\t{n.label}" + (f"\t{attrs}" if attrs else ""))
    return "\n".join(out) + "\n"


# ---------- printers (IR -> each notation), for round-trip positive controls ----------

def _aval(v):
    return ",".join(v) if isinstance(v, list) else fmt(v)


def _init_tok(t, v):
    if t == "text":
        return json.dumps(v) if v else ""
    if t == "list":
        return "[]" if not v else "[" + ",".join(v) + "]"
    return fmt(v)


def _q(s):  # shell-style quote for indent/rows
    return "'" + s + "'" if '"' in s else '"' + s + '"'


def emit(app, notation):
    st = app.state.items()
    if notation in ("indent", "rows"):
        out, ids = [], {}
        if notation == "indent":
            out.append(f'app "{app.title}"')
        else:
            out.append(f'0 - app "{app.title}"')
        out += [f"state {k} {t} {_init_tok(t, v)}".rstrip() for k, (t, v) in st]
        nid = [0]

        def line(n):
            parts = [n.role] + ([_q(n.label)] if n.label else [])
            parts += [f"{k}={_q(_aval(v)) if ' ' in _aval(v) or '\"' in _aval(v) else _aval(v)}" for k, v in n.attrs.items()]
            return " ".join(parts)

        def rec(n, d, parent):
            for c in n.children:
                nid[0] += 1
                me = nid[0]
                out.append(("  " * d + line(c)) if notation == "indent" else f"{me} {parent} {line(c)}")
                rec(c, d + 1, me)

        rec(app.root, 0, 0)
        return "\n".join(out) + "\n"
    if notation == "xml":
        from xml.sax.saxutils import quoteattr

        def rec(n, d):
            a = "".join(f" {k}={quoteattr(_aval(v))}" for k, v in (([("label", n.label)] if n.label else []) + list(n.attrs.items())))
            if not n.children:
                return "  " * d + f"<{n.role}{a}/>"
            return "\n".join(["  " * d + f"<{n.role}{a}>"] + [rec(c, d + 1) for c in n.children] + ["  " * d + f"</{n.role}>"])

        sts = [f'  <state name="{k}" type="{t}"' + (f" value={quoteattr(_init_tok(t, v).strip(chr(34)))}" if _init_tok(t, v) else "") + "/>" for k, (t, v) in st]
        kids = [rec(c, 1) for c in app.root.children]
        return "\n".join([f"<app title={quoteattr(app.title)}>"] + sts + kids + ["</app>"]) + "\n"
    if notation == "sexp":
        def rec(n, d):
            parts = [n.role] + ([json.dumps(n.label)] if n.label else [])
            for k, v in n.attrs.items():
                s = _aval(v)
                parts.append(f":{k} " + (s if re.match(r"^[\w.\-]+$", s) else json.dumps(s)))
            head = "  " * d + "(" + " ".join(parts)
            if not n.children:
                return head + ")"
            return head + "\n" + "\n".join(rec(c, d + 1) for c in n.children) + ")"

        sts = [f"  (state {k} {t} {_init_tok(t, v)}".rstrip() + ")" for k, (t, v) in st]
        return "\n".join([f"(app {json.dumps(app.title)}"] + sts + [rec(c, 1) for c in app.root.children]) + ")\n"
    if notation == "json":
        def rec(n):
            o = {"role": n.role}
            if n.label:
                o["label"] = n.label
            o.update(n.attrs)
            if n.children:
                o["children"] = [rec(c) for c in n.children]
            return o
        return json.dumps({"title": app.title, "state": [{"name": k, "type": t, "value": v} for k, (t, v) in st],
                           "ui": [rec(c) for c in app.root.children]}, indent=1) + "\n"
    raise Bad(notation)


def main(argv):
    if len(argv) == 4 and argv[0] == "emit":
        sys.stdout.write(emit(parse(argv[1], Path(argv[3]).read_text()), argv[2])); return 0
    if len(argv) != 3:
        print(__doc__); return 2
    cmd, notation, path = argv
    app = parse(notation, Path(path).read_text())
    if cmd == "check":
        label, probs = check(app)
        if label == "wired":
            ok, why = accept(app)
            label, probs = ("accepted", []) if ok else (label, [why])
        missing = LADDER[LADDER.index(label) + 1:]
        print(f"label: {label}   missing: {', '.join(missing) or 'none'}")
        for p in probs + laws(app):
            print("  ", p)
        return 0 if label == "accepted" else 1
    if cmd == "snap":
        print(json.dumps(Host(app).snapshot(), indent=1))
    elif cmd == "tui":
        h = Host(app)
        print(frame(h))
        for r in layout(h)[2]:
            print(f"  {r['role']:<9} {r['label'][:24]!r:<26} x={r['x']} y={r['y']} w={r['w']} h={r['h']}")
    elif cmd == "rows":
        sys.stdout.write(rows(app))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
