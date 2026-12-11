"""The ILK Lean subset gate (charter: ilk/lean/SUBSET.md; lists: ilk/lean/subset.toml). Stdlib only.

Two parts, both driven by subset.toml (read with tomllib; no list is written down in this file):

1. static pass  `check_source(text, scope, subset, name)` -> [Finding]. Comments and strings are blanked first (line
   numbers kept), then the tokens are checked for forbidden words, commands, attributes, imports, options and
   unadmitted tactics. Scope is `pkg` (package .ilk.lean files) or `lib` (ILK's own ilk/lean library).
2. axiom audit  `audit_text(names)` builds the `#print axioms` lines the driver appends to the generated file, and
   `audit_axioms(output, subset)` judges what Lean printed: an exact allowlist, so the per-proof `*._native.*` axioms
   of native_decide and bv_decide fail without being named anywhere. `#print axioms` is the same traversal as
   `Lean.collectAxioms`, without the `import Lean` that would otherwise have to be in the generated file.

The static pass is a lexical check, not a parser. What it cannot see is backed by the audit (axioms) and the kernel;
what it over-rejects (a term that looks like a tactic) is fixed by writing the proof differently or by an admission.
Known limit: tactic heads are found at the block column, after `;` `<;>` `·`, after `=>` of an alternative
(`| pat =>`, `case/next ... =>`) and after combinators (`try`, `repeat`, `first |` ...); a tactic hidden elsewhere in
a block is not seen by the static pass (only the axiom audit and the kernel judge it)."""
from __future__ import annotations

import fnmatch
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

SUBSET_PATH = Path(__file__).resolve().parent / "lean" / "subset.toml"

# Lean grammar, not policy: words that begin a command wherever they sit. A command word that is not in the scope's
# `[commands]` list is refused even when it is indented (so `  instance ...` cannot hide from the column-0 rule).
LEAN_COMMAND_WORDS = {"import", "namespace", "section", "end", "open", "theorem", "lemma", "def", "abbrev", "instance",
                      "example", "structure", "inductive", "class", "variable", "universe", "mutual", "export",
                      "private", "protected", "set_option", "attribute", "local", "scoped", "macro", "syntax",
                      "elab", "notation", "opaque", "axiom", "initialize", "deriving"}
# Lean grammar, not policy: tactic combinators whose next token starts another tactic.
TACTIC_COMBINATORS = {"try", "repeat", "repeat'", "first", "all_goals", "any_goals", "focus", "iterate", "on_goal",
                      "case", "next", "case'", "rotate_left", "rotate_right", "with_reducible", "classical"}
TACTIC_SEPARATORS = {";", "<;>", "·"}
ALT_HEADS = {"case", "next", "case'"}

TOKEN = re.compile(r"«[^»]*»|[^\W\d][\w']*(?:\.(?:«[^»]*»|[\w']+))*|\d[\w.]*|<;>|=>|@\[|[#@]\w[\w.]*|\S", re.UNICODE)


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    col: int
    rule: str       # forbidden-token, command, attribute, import, option, tactic, axiom
    msg: str

    def __str__(self):
        return f"{self.path}:{self.line}:{self.col}: {self.rule}: {self.msg}"


def load_subset(path=None):
    with open(path or SUBSET_PATH, "rb") as f:
        return tomllib.load(f)


def blank(text):
    """Text with comments and string/char literals replaced by spaces (newlines kept), so offsets and line numbers
    still match the source. Handles nested /- -/ comments and escapes in strings."""
    out, i, n = [], 0, len(text)

    def fill(s):
        return "".join(c if c == "\n" else " " for c in s)

    while i < n:
        c = text[i]
        if text.startswith("--", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(fill(text[i:j])); i = j
        elif text.startswith("/-", i):
            depth, j = 1, i + 2
            while j < n and depth:
                if text.startswith("/-", j):
                    depth += 1; j += 2
                elif text.startswith("-/", j):
                    depth -= 1; j += 2
                else:
                    j += 1
            out.append(fill(text[i:j])); i = j
        elif c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            j = min(j + 1, n)
            out.append(fill(text[i:j])); i = j
        elif c == "'" and not (i and (text[i - 1].isalnum() or text[i - 1] in "_'")):
            m = re.match(r"'(\\.|\\x..|\\u....|[^\\'])'", text[i:])   # char literal, e.g. '"'
            if m:
                out.append(fill(m.group(0))); i += len(m.group(0))
            else:
                out.append(c); i += 1
        else:
            out.append(c); i += 1
    return "".join(out)


def tokens(clean):
    """[(text, line, col, first_on_line)] over blanked text. Lines and columns are 1-based / 0-based."""
    out = []
    for ln, line in enumerate(clean.split("\n"), 1):
        first = True
        for m in TOKEN.finditer(line):
            out.append((m.group(0), ln, m.start(), first))
            first = False
    return out


def parts(tok):
    return [p.strip("«»") for p in tok.split(".")]


def import_ok(mod, allowed, scope="pkg"):
    # Every allowance comes from subset.toml's [imports]; nothing is implicit here (explicit over magic).
    for a in allowed:
        if a == "ilk-lib" and (mod == "IlkLean" or mod.startswith("IlkLean.")):
            return True
        if a == mod:
            return True
    return False


def check_source(text, scope, subset, name="<text>"):
    """Static pass over one source file. Returns the findings, ordered by line."""
    clean = blank(text)
    toks = tokens(clean)
    found = []

    def add(t, rule, msg):
        found.append(Finding(name, t[1], t[2] + 1, rule, msg))

    forb = subset["forbidden"]
    cmds_ok = set(subset["commands"][scope])
    imports_ok = subset["imports"][scope]
    opt_ok, opt_never = set(subset["options"]["allowed"]), set(subset["options"]["never"])
    tac_ok = set(subset["tactics"]["allowed"])
    attr_forbid = forb["attributes"]

    def listed(tok, pats):
        return any(fnmatch.fnmatchcase(tok, p) for p in pats)

    for i, t in enumerate(toks):
        s = t[0]
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        if s.startswith("@["):
            if "*" in attr_forbid:
                add(t, "attribute", "attributes are not admitted (@[...])")
            continue
        if re.match(r"#[A-Za-z_]", s):
            # a # command is `#` + a name (#print, #eval, #exit). `#32` (a BitVec width, as in 0xFF800000#32) and
            # `#[...]` (an array literal) are terms, not commands.
            if listed(s, forb["commands"]):
                add(t, "command", f"`{s}` is forbidden (every # command is)")
            continue
        words = parts(s)
        hit = [w for w in words if w in forb["tokens"]]
        if hit:
            add(t, "forbidden-token", f"`{hit[0]}` is forbidden" + (f" (in `{s}`)" if s != hit[0] else ""))
            continue
        if s in forb["commands"] or (s in LEAN_COMMAND_WORDS and s not in cmds_ok and s != "set_option"):
            why = "forbidden" if s in forb["commands"] else "not an admitted command in scope " + scope
            add(t, "command", f"`{s}` is {why}")
            continue
        if s == "set_option":
            if nxt is None or not re.match(r"[A-Za-z_]", nxt[0]):
                add(t, "option", "set_option without an option name")
            elif nxt[0] in opt_never:
                add(t, "option", f"`set_option {nxt[0]}` can never be admitted (invisible to the axiom audit)")
            elif nxt[0] not in opt_ok:
                add(t, "option", f"`set_option {nxt[0]}` is not admitted")
            continue
        if s == "import" and t[3]:
            if nxt is None or not import_ok(nxt[0], imports_ok, scope):
                mod = nxt[0] if nxt else "?"
                add(t, "import", f"`import {mod}` is not allowed in scope {scope}"
                    + (" (Lean core only)" if not imports_ok else f" (allowed: {', '.join(imports_ok)})"))
            continue
        if t[3] and t[2] == 0 and re.match(r"[^\W\d]", s) and s not in cmds_ok and s not in LEAN_COMMAND_WORDS:
            add(t, "command", f"`{s}` is not an admitted command in scope {scope} (admitted: {', '.join(sorted(cmds_ok))})")
        if s == "by":
            check_tactic_block(toks, i, tac_ok, add)
    found.sort(key=lambda f: (f.line, f.col))
    seen, uniq = set(), []
    for f in found:
        if (f.line, f.col, f.rule) not in seen:
            seen.add((f.line, f.col, f.rule)); uniq.append(f)
    return uniq


def check_tactic_block(toks, i, tac_ok, add):
    """Tactic heads of the block opened by `by` at toks[i]; each must be in [tactics].allowed. An empty list means
    term-mode proofs only, so `by` itself is the finding."""
    if not tac_ok:
        add(toks[i], "tactic", "`by` (tactic block): no tactic is admitted yet, write the proof as a term")
        return
    j = i + 1
    if j >= len(toks):
        return
    block_col = toks[j][2]
    expect = True           # the next token is a tactic head
    alt = False
    for k in range(j, len(toks)):
        t = toks[k]
        if k > j and t[3] and t[2] < block_col:
            break
        if k > j and t[3] and t[2] == block_col:
            expect, alt = True, False
        s = t[0]
        if expect:
            expect = False
            if s in ("(", "·", "<;>", ";"):
                expect = True
                continue
            if s == "|":
                alt = t[3] or alt
                expect = not t[3]
                continue
            if s == "=>":
                expect = alt
                continue
            if re.match(r"[^\W\d]", s) or s.startswith("«"):
                alt_here = s in ALT_HEADS
                if s not in tac_ok:
                    add(t, "tactic", f"tactic `{s}` is not admitted")
                if s in TACTIC_COMBINATORS and not alt_here:
                    expect = True
                alt = alt_here or alt
            continue
        if s in TACTIC_SEPARATORS or s == "|" and k > j and toks[k - 1][0] == "first":
            expect = True
        elif s == "|" and t[3]:
            alt = True
        elif s == "=>" and alt:
            expect = True
        elif s == "(" and toks[k - 1][0] in TACTIC_SEPARATORS | TACTIC_COMBINATORS:
            expect = True
        elif s == "first":
            expect = True


def check_files(files, scope, subset, base=None):
    """Static pass over [(path, scope)]-style lists: `files` is an iterable of Paths all of one scope."""
    out = []
    for f in files:
        f = Path(f)
        name = str(f.relative_to(base)) if base and base in f.parents else str(f)
        out.extend(check_source(f.read_text(), scope, subset, name))
    return out


# -- axiom audit -------------------------------------------------------------------------------------------------

def audit_text(names):
    """The commands the driver appends to the generated file (the proof files themselves can contain no `#`)."""
    return "".join(f"#print axioms {n}\n" for n in names)


def judge_axiom(ax, subset):
    """None if allowed, else the reason."""
    a = subset["axioms"]
    if ax in a["allowed"]:
        return None
    if ax in a["forbidden"]:
        return f"forbidden axiom `{ax}`"
    for p in a["forbidden_patterns"]:
        if fnmatch.fnmatchcase(ax, p):
            return f"`{ax}` is a per-proof native-evaluation axiom (native_decide / bv_decide); trusts the compiler"
    return f"axiom `{ax}` is not on the allowlist ({', '.join(a['allowed']) or 'empty'})"


def audit_axioms(output, names, subset):
    """Judge Lean's `#print axioms` output for `names` (each must be reported). -> [(name, reason)] failures."""
    flat = re.sub(r"\n\s+", " ", output)
    got = {}
    for m in re.finditer(r"^'([^']+)' (?:does not depend on any axioms|depends on axioms: \[(.*?)\])\s*$", flat, re.M):
        got[m.group(1)] = [x.strip() for x in (m.group(2) or "").split(",") if x.strip()]
    bad = []
    for n in names:
        hit = got.get(n)
        if hit is None:
            bad.append((n, "no axiom report from Lean (the theorem did not elaborate, or the report was lost)"))
            continue
        for ax in hit:
            why = judge_axiom(ax, subset)
            if why:
                bad.append((n, why))
    return bad
