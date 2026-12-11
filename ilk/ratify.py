"""ilk ratify: run the machine gates of the law ratification procedure, check the agent artifacts, record the verdict.

    ilk.py ratify PKG --col C[,C2]

The procedure is ilk/lean/RATIFY.md; its settings are ilk/lean/ratify.toml. This file holds mechanism only: the version,
the budgets and the model families come from ratify.toml, and the list of gates and the artifact each one needs are read
from the gate table of RATIFY.md (a row `| **G1 Provenance** (M) | checks | artifacts |`; the artifacts are the
`backticked` file names or globs of the last cell; (A) marks an agent gate, whose files need front matter). One
function per gate; a gate in the table with no function here is refused ("amend ratify.py"), never skipped.

Order (the ladder: a gate needs only its own artifacts). (1) brief.md and the G6 inputs are generated; (2) each gate's
artifacts are checked for presence and, for an agent gate, front matter, family and session separation: a gate with an
artifact missing is recorded `missing` and the others still run; (3) G1 (cheap); only if it passes (4) the gates that
run things, each on its own: G3 G4 G5, then G2 G6 G7. Each verdict is written to the ledger record
`<pkg>:<col>/law@ratify` (status pass/fail/incomplete, the label earned, the evidence hash when it passes, per-gate
status and notes). Only when every gate passes does it write
`<col>.ratify/MANIFEST` and the law's first line. Otherwise it removes MANIFEST and resets the first line to
`-- status: UNRATIFIED`. Exit 0 ratified, 1 a gate refused, 3 no gate refused but some are missing, not run or
same-family (the label is printed: `cross-checked` needs only G1 and G3), 2 usage or toolchain problem.

Conventions this file defines (RATIFY.md does not say; amend it to match when it is revised):
  front matter   an agent file starts with `+++` / TOML / `+++` lines holding `model family session date brief`
                 (brief = sha256 of brief.md). Applies to every top-level file of an (A) gate; scripts in
                 subfolders (redteam/*.py) are covered by their gate's TOML. It is stripped before a file is run.
                 `family` must be what ratify.toml [families] says of `model`; the sessions of different roles differ.
  anchors.toml   `[drafter]` (model, family, session, date) is A, the family the others must differ from. `[[anchor]]`:
                 id, rank 1-4, then `path` (package-relative, sha256 of the file) or `url`+`rev`+`sha256` (not
                 fetched: unverified) or `section`+`quote` (sha256 of the quote) or, rank 3, `file`+`quote` (verbatim
                 in the file; sha256 of the file); `assume = true` with `why`, `bears = ["G4", ...]`, optional
                 `tier`. `covers` and `quote` also go into the brief. A rank-1 `path` absent on this host is a
                 warning (its declared sha256 is used); any other missing locator fails.
  clauses        top-level `def`/`abbrev`, and the top-level `∧` conjuncts of `pre`/`pre_<T>` named `pre.1`, `pre.2`...
                 (the parser splits at `∧` outside brackets, so write a quantifier's body in parentheses).
  scope.toml     `[sets]` name -> ints; `[domain]` name -> [lo, hi]; `[exempt]` "<literal>" -> why it is no boundary;
                 `[rank2] ledger = [keys]` records that must be status pass. G3's margin check: for each decimal
                 literal c of the law, some set holds every value of c-m..c+m inside its domain (m =
                 scope_literal_margin, domain default [0, ∞)).
  xcheck.py      `python3 xcheck.py LAWFILE` (cwd = repo root): runs the Lean law in LAWFILE against rank 2 on the
                 scope; exit 0 equal, 1 differ, 2 broken; last stdout line is JSON `{"cases": N, ...}`. ratify
                 builds IlkLean (`lake build`) and puts lake on PATH before it runs this or any pre/redteam command.
  pre.toml       `[capture] command` prints JSON lines `{"pred": "pre", "args": "<Lean args>"}` (real calls);
                 `[[witness]] pred args`; `[[conjunct]] id` with `reason`, or `violates` (args violating only that
                 conjunct) and `breaks` (a command, exit 0 = the guarded cell or the reference breaks the law).
  mutants.toml   `seed`, `reference = [defs mutated]`, `[supersede] law word flip cells` (`law` a Lean Prop with `{W}`
                 for the output word function, `word` its Lean term, `flip` a Lean `fun w a x => ...`, `cells` the
                 addresses), `[[survivor]] id equivalent`. Mutants (v1): < ≤, = ≠, ∧ ∨, > ≥ and literal ±1; branch
                 swaps and dropped conjuncts are not generated yet. A mutant that does not compile is skipped.
  equiv.toml     `[[def]] name method ("scope"; "proof" is refused until tactics are admitted) distinguishing settled_by`
                 per executable definition of A; scope = xcheck of draft-b against rank 2 on the same scope.
  judge.toml     `back` (sha256 of back.md), `sentences` (sha256 of g6-sentences.md), `[[sentence]] id verdict reason`,
                 `[[clause]] name verdict`; back.md front matter has `input` = sha256 of g6-law-stripped.ilk.lean.
                 No rank-1 anchor: the law needs `ex_<n>` closed laws (each cites a rank-3 quote; Lean must evaluate
                 them true) and a second judge `judge-2.toml` of another family.
  redteam.toml   front matter also has `minutes` (spent, at least redteam_minutes); `[[attack]] id command`; the
                 command exits 0 when the law held, 1 when the attack found a disagreement (law too weak).
  commands       `{dir}` `{law}` `{pkg}` expand to the .ratify folder, the law file and the package; run from the repo
                 root with ILK_PKG, ILK_COL, ILK_LAW in the environment.
Gap: G3 names rank 2's golden records by ledger key and checks `pass`, not that the record is at its current hash.
Gap: this file implements procedure v1 (IMPLEMENTS). Against a later RATIFY.md it still reads the gate table (so new
artifact names are required) but it ratifies nothing; .tasks/task-lawdd-ratify-tool-v2.md brings it up to date."""
from __future__ import annotations

import concurrent.futures
import datetime
import hashlib
import json
import random
import re
import subprocess
import sys
import tempfile
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace

import prove
import subset_gate

LEAN_DIR = prove.LEAN_DIR
SETTINGS = LEAN_DIR / "ratify.toml"
PROCEDURE = LEAN_DIR / "RATIFY.md"
IMPLEMENTS = 1    # the procedure version whose checks this file implements. RATIFY-LOG.md lists what each later version
                  # adds ("For the `ilk ratify` lane"). While ratify.toml's version is ahead of this, the gates below run
                  # as v<IMPLEMENTS> checks and no law is ratified: a status line must not name a version nobody checked.
REPO = Path(__file__).resolve().parent.parent
EXT = prove.EXT
FRONT_KEYS = ("model", "family", "session", "date", "brief")
STATUS_RE = re.compile(r"--\s*status:\s*RATIFIED\s+procedure\s+v(\d+)\s+(\S+)\s+evidence:([0-9a-f]{16})\s*$")
UNRATIFIED = "-- status: UNRATIFIED"


def law_body(data):
    """The law minus its status line (str or bytes). A law whose first line is not a status line is all body."""
    first, nl, rest = data.partition("\n" if isinstance(data, str) else b"\n")
    return rest if (first.startswith("-- status:") if isinstance(data, str) else first.startswith(b"-- status:")) else data


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def load_settings(path=None):
    with open(path or SETTINGS, "rb") as f:
        return tomllib.load(f)


def family_of(settings, model):
    m = model.lower()
    for fam, prefixes in settings["families"].items():
        if any(m.startswith(p) for p in prefixes):
            return fam
    return None


def gate_table(path=None):
    """[{id, name, kind: 'M'|'A', artifacts: [names or globs]}] from the gate table of RATIFY.md, in order."""
    gates = []
    for line in (path or PROCEDURE).read_text().splitlines():
        m = re.match(r"\|\s*\*\*(G\d+)\s+([^*]*)\*\*\s*\((\w)[^)]*\)\s*\|(.*)\|\s*(.*?)\s*\|\s*$", line)
        if m:
            arts = [a for a in re.findall(r"`([^`]+)`", re.sub(r"\([^)]*\)", "", m.group(5))) if re.fullmatch(r"[\w.\-/*<>]+\.\w+", a)]
            gates.append({"id": m.group(1), "name": m.group(2).strip(), "kind": m.group(3), "artifacts": arts})
    return gates


def procedure_version(path=None):
    m = re.search(r"procedure\s*[—-]+\s*version\s+(\d+)", (path or PROCEDURE).read_text())
    return int(m.group(1)) if m else None


def split_front(text):
    """(front matter dict or None, body). The block is `+++` TOML `+++` at the very start."""
    if not text.startswith("+++\n"):
        return None, text
    end = text.find("\n+++\n", 3)
    if end < 0:
        return None, text
    try:
        return tomllib.loads(text[4:end + 1]), text[end + 5:]
    except tomllib.TOMLDecodeError:
        return None, text


def read_toml(path):
    meta, body = split_front(path.read_text())
    return tomllib.loads(body)


# ------------------------------------------------------------------------------------------------- the law's text

DECL = re.compile(r"^(def|abbrev)\s+([\w']+)", re.M)
BOUNDARY = re.compile(r"^(?:def|abbrev|theorem|lemma|example|instance|structure|inductive|namespace|end|open|section|"
                      r"variable|#|@\[|/-)", re.M)


def top_split(body):
    """Split at `∧` outside brackets."""
    parts, depth, cur = [], 0, []
    for ch in body:
        if ch in "([{⟨":
            depth += 1
        elif ch in ")]}⟩":
            depth -= 1
        if ch == "∧" and depth == 0:
            parts.append("".join(cur).strip()); cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur).strip())
    return [p for p in parts if p]


def split_head(head):
    """(binders, type) of the text between a definition's name and `:=`: the type follows the last `:` outside brackets."""
    depth, cut = 0, None
    for i, ch in enumerate(head):
        if ch in "([{⟨":
            depth += 1
        elif ch in ")]}⟩":
            depth -= 1
        elif ch == ":" and depth == 0:
            cut = i
    return (head.strip(), "") if cut is None else (head[:cut].strip(), head[cut + 1:].strip())


def parse_law(text):
    """-> {'defs': [{name, kind, binders, type, body}], 'clauses': [names], 'conj': {pred: [text]}}. `defs` are the
    top-level def/abbrev of the law with comments blanked; `pre`/`pre_<T>` contribute `pre.N` clauses instead of
    themselves."""
    clean = subset_gate.blank(text)
    marks = [(m.start(), m) for m in DECL.finditer(clean)]
    defs, clauses, conj = [], [], {}
    for start, m in marks:
        nxt = BOUNDARY.search(clean, m.end())
        end = nxt.start() if nxt else len(clean)
        chunk = clean[start:end]
        h = re.match(r"(?:def|abbrev)\s+[\w']+(.*?):=(.*)$", chunk, re.S)
        if not h:
            continue
        binders, typ = split_head(h.group(1))
        body = h.group(2).strip()
        name = m.group(2)
        defs.append({"name": name, "kind": m.group(1), "binders": binders, "type": typ, "body": body})
        if re.fullmatch(r"pre(_\w+)?", name) and typ == "Prop":
            parts = top_split(body)
            conj[name] = parts
            clauses += [f"{name}.{i + 1}" for i in range(len(parts))]
        else:
            clauses.append(name)
    return {"defs": defs, "clauses": clauses, "conj": conj}


def citations(text):
    """{clause: [anchor ids]} from the `--@ <clause>: <id> ...` lines."""
    out = {}
    for m in re.finditer(r"^[ \t]*--@[ \t]*([\w.']+)[ \t]*:(.*)$", text, re.M):
        out.setdefault(m.group(1), []).extend(m.group(2).split())
    return out


def strip_comments(text):
    return "\n".join(ln.rstrip() for ln in subset_gate.blank(text).split("\n")).strip() + "\n"


def literals(text):
    return sorted({int(x) for x in re.findall(r"(?<![\w#.'])\d+(?![\w.'])", subset_gate.blank(text))})


def bools(lines):
    """The `true`/`false` lines of Lean's output (warnings are printed among them)."""
    return [ln.strip() for ln in lines if ln.strip() in ("true", "false")]


def first_error(text):
    """The first line that says `error` (else the first line), trimmed."""
    lines = text.strip().splitlines() or [""]
    return next((ln for ln in lines if "error" in ln), lines[0])[:300]


# ------------------------------------------------------------------------------------------------- the context

@dataclass
class Verdict:
    """One gate's verdict. `state` is what the ledger records: pass, fail, missing (its artifacts are not there: the
    gate was not run, which is not a refusal), not-run (an earlier gate it needs did not pass), same-family (an agent
    gate whose roles share a model family: real evidence, never `pass`)."""
    ok: bool
    notes: list = field(default_factory=list)
    status: str = ""

    @property
    def state(self):
        if self.status in ("missing", "not-run"):
            return self.status
        return "fail" if not self.ok else (self.status or "pass")


class Ctx:
    def __init__(self, pkg, col, settings, gates, ilkmod=None, procedure=None):
        self.procedure = procedure or PROCEDURE      # RATIFY.md in force (tests pass another)
        self.pkg, self.col = Path(pkg).resolve(), col
        self.name = self.pkg.name.removesuffix(".ilk")
        self.settings, self.gates, self.ilk = settings, gates, ilkmod
        self.law = self.pkg / "laws" / f"{col}{EXT}"
        self.dir = self.pkg / "laws" / f"{col}.ratify"
        self.text = self.law.read_text()
        self.ns = f"{prove.ident(self.name)}.{prove.ident(col)}"
        self._anchors = None
        self._lake = None

    # -- files
    def file(self, name):
        return self.dir / name

    def have(self, name):
        return self.file(name).is_file()

    def toml(self, name):
        return read_toml(self.file(name))

    def front(self, name):
        return split_front(self.file(name).read_text())[0]

    def body(self, name):
        return split_front(self.file(name).read_text())[1]

    def gate(self, gid):
        return next((g for g in self.gates if g["id"] == gid), None)

    def artifact_files(self, gid):
        g = self.gate(gid)
        out = []
        for a in (g["artifacts"] if g else []):
            out += sorted(p for p in self.dir.glob(a) if p.is_file())
        return out

    # -- anchors
    @property
    def anchors(self):
        if self._anchors is None:
            f = self.file("anchors.toml")
            self._anchors = read_toml(f) if f.is_file() else {}
        return self._anchors

    def anchor_list(self):
        return self.anchors.get("anchor", [])

    def drafter(self):
        return self.anchors.get("drafter", {})

    def has_rank1(self):
        return any(a.get("rank") == 1 for a in self.anchor_list())

    # -- running things
    def sub(self, cmd):
        return (cmd.replace("{dir}", str(self.dir)).replace("{law}", str(self.law)).replace("{pkg}", str(self.pkg)))

    def lean_ready(self, required=True):
        """Build the IlkLean library once per case -> (lake, env with lake on PATH), or (None, environ) when Lean
        is absent and not `required`. Every package script (xcheck.py, pre.toml and redteam commands) runs after
        this, because their drivers `import IlkLean` and `lake env lean` does not build it: on a lane dir with no
        ilk/lean/.lake build yet, G2/G3 used to fail with "No directory 'IlkLean' or file 'IlkLean.olean'"
        (task-ilk-flaky-tosh)."""
        import os
        lake = prove.find_tool("lake")
        if not lake:
            if required:
                raise RuntimeError("Lean not found (PATH or ~/.elan/bin)")
            return None, dict(os.environ)
        env = {**os.environ, "PATH": str(Path(lake).parent) + os.pathsep + os.environ.get("PATH", "")}
        if not self._lake:
            b = subprocess.run([lake, "build"], cwd=LEAN_DIR, env=env, capture_output=True, text=True)
            if b.returncode:
                raise RuntimeError("building IlkLean failed:\n" + b.stdout + b.stderr)
            self._lake = lake
        return lake, env

    def run_cmd(self, cmd, timeout=900):
        env = {**self.lean_ready(required=False)[1], "ILK_PKG": str(self.pkg), "ILK_COL": self.col,
               "ILK_LAW": str(self.law)}
        return subprocess.run(self.sub(cmd), shell=True, cwd=REPO, env=env, capture_output=True, text=True,
                              timeout=timeout)

    def xcheck(self, lawfile):
        """-> (rc, info dict or None, output) of xcheck.py on a law file."""
        r = subprocess.run([sys.executable, str(self.file("xcheck.py")), str(lawfile)], cwd=REPO,
                           env=self.lean_ready(required=False)[1], capture_output=True, text=True, timeout=1800)
        info = None
        for ln in reversed(r.stdout.strip().splitlines()):
            if ln.startswith("{"):
                try:
                    info = json.loads(ln)
                except ValueError:
                    pass
                break
        return r.returncode, info, (r.stdout + r.stderr).strip()

    def lean(self, tail, law_text=None, name="ratify"):
        """Run Lean on: prelude, the shared laws, the law in its namespace, `open`, then `tail` (lines).
        -> (rc, output lines of stdout, stderr)."""
        lake, env = self.lean_ready()
        law_text = self.text if law_text is None else law_text
        parts = [prove.PRELUDE.strip()]
        parts += [f.read_text() for f in sorted((self.pkg / "laws").glob("_*" + EXT))]
        props = [d["name"] for d in parse_law(law_text)["defs"] if d["type"] == "Prop"]
        for n in props:                             # in the driver only, a Prop `def` is an `abbrev`, so `decide` can unfold it
            law_text = re.sub(rf"^def(\s+{re.escape(n)}\b)", r"abbrev\1", law_text, flags=re.M)
        parts += [f"namespace {self.ns}", law_text, f"end {self.ns}", f"open {self.ns}", ""] + list(tail)
        with tempfile.TemporaryDirectory(prefix="ilk-ratify-") as tmp:
            f = Path(tmp) / f"{name}.lean"
            f.write_text("\n".join(parts) + "\n")
            r = subprocess.run([lake, "env", "lean", str(f)], cwd=LEAN_DIR, env=env, capture_output=True, text=True)
        return r.returncode, r.stdout.splitlines(), r.stderr + (r.stdout if r.returncode else "")

    def decide(self, props, law_text=None):
        """Evaluate Lean Props with `decide`. -> ([bool], error text or '')."""
        if not props:
            return [], ""
        rc, out, err = self.lean([f"#eval decide ({p})" for p in props], law_text)
        out = bools(out)
        if rc or len(out) != len(props):
            return [], first_error(err or "\n".join(out))
        return [o == "true" for o in out], ""


# ------------------------------------------------------------------------------------------------- manifest

def anchor_hashes(c):
    """{id: sha256} as G1 verifies them: a file's bytes, else the declared hash. Used by the manifest and by prove."""
    out = {}
    for a in c.anchor_list():
        f = a.get("path") or a.get("file")
        p = (c.pkg / f) if f else None
        if p is not None and p.is_file():
            out[a["id"]] = sha(p.read_bytes())
        else:
            out[a["id"]] = a.get("sha256", "")
    return out


def manifest_lines(c):
    """The MANIFEST of the law and its artifacts, as {path: line}, in the `sha256sum` format (package-relative paths;
    anchors as `anchor:<id>`)."""
    pkg = c.pkg
    rows = {}
    rest = law_body(c.law.read_bytes())
    rows[str(c.law.relative_to(pkg))] = sha(rest)
    for f in sorted((pkg / "laws").glob("_*" + EXT)):
        rows[str(f.relative_to(pkg))] = sha(f.read_bytes())
    if c.dir.is_dir():
        for f in sorted(c.dir.rglob("*")):
            if f.is_file() and f.name != "MANIFEST" and "__pycache__" not in f.parts and f.suffix != ".pyc":
                rows[str(f.relative_to(pkg))] = sha(f.read_bytes())
    for i, h in anchor_hashes(c).items():
        rows[f"anchor:{i}"] = h
    return {k: f"{rows[k]}  {k}" for k in sorted(rows)}


def manifest_text(c):
    return "\n".join(manifest_lines(c).values()) + "\n"


def evidence(c):
    return sha(manifest_text(c))


def ledger_key(c):
    return f"{c.name}:{c.col}/law@ratify"


def read_ledger(pkg):
    f = Path(pkg).parent / "ledger.json"
    return json.loads(f.read_text()) if f.is_file() else {"cells": {}, "history": []}


import labels  # noqa: E402
LADDER = labels.law_ladder()   # ilk/labels.toml: the one source of the rungs


def law_label(pkg, col, settings=None, gates=None):
    """(label, note) for the law of `col`: the highest label its evidence earns now, and what is missing.
      ratified vN   the status line, MANIFEST, current inputs and a passing ledger record agree (an older N also
                    says `(current vM)`)
      cross-checked a ledger record for exactly the current inputs shows G1 and G3 passed (provenance holds and
                    the Lean reference agrees with rank 2); the note lists the gates not yet passed
      draft         anything else (no run yet, or inputs changed since the last run: the note says which)"""
    settings = settings or load_settings()
    pkg = Path(pkg)
    c = Ctx(pkg, col, settings, gates or gate_table())
    ids = [g["id"] for g in c.gates]
    rec = read_ledger(pkg).get("cells", {}).get(ledger_key(c))
    first = c.law.read_text().partition("\n")[0]
    cur = manifest_lines(c)
    why = ""
    m = STATUS_RE.match(first)
    if m:
        mf = c.file("MANIFEST")
        old = {ln.split("  ", 1)[1]: ln for ln in mf.read_text().splitlines() if "  " in ln} if mf.is_file() else None
        changed = sorted({k for k in set(old or {}) | set(cur) if (old or {}).get(k) != cur.get(k)})
        if old is None:
            why = "MANIFEST missing"
        elif changed:
            why = "changed since ratification: " + ", ".join(changed[:4]) + (" ..." if len(changed) > 4 else "")
        elif sha(manifest_text(c))[:16] != m.group(3):
            why = "status line evidence does not match the inputs"
        elif not rec or rec.get("status") != "pass" or not str(rec.get("evidence", "")).startswith(m.group(3)):
            why = "no passing ledger record with this evidence"
        else:
            now = settings["version"]
            ver = int(m.group(1))
            return f"ratified v{ver}", ("" if ver == now else f"(current v{now})")
    elif first.startswith("-- status: RATIFIED"):
        why = "old status form: run ilk ratify"
    if rec and rec.get("inputs") == sha(manifest_text(c)):
        gates = rec.get("gates", {})
        done = {g for g, v in gates.items() if v.get("status") == "pass"}
        missing = [g + ("" if gates.get(g, {}).get("status", "missing") == "missing" else f" ({gates[g]['status']})")
                   for g in ids if g not in done]
        label = "cross-checked" if {"G1", "G3"} <= done else "draft"
        return label, why or ("missing " + ", ".join(missing) if missing else "")
    return "draft", why or ("inputs changed since the last ilk ratify run" if rec else "ilk ratify has not run")


# ------------------------------------------------------------------------------------------------- generated inputs

def sentences(c):
    """The rank-3 text split into numbered sentences: [(id, text)]."""
    out = []
    for a in c.anchor_list():
        if a.get("rank") != 3:
            continue
        text = a.get("quote")
        if text is None and a.get("file") and (c.pkg / a["file"]).is_file():
            text = (c.pkg / a["file"]).read_text()
        for s in re.split(r"(?<=[.!?])\s+|\n\s*\n", text or ""):
            if s.strip():
                out.append((f"s{len(out) + 1}", s.strip()))
    return out


def signature_skeleton(c):
    """Names and argument types of the column, from spec.ilk when there is one."""
    if c.ilk is None or not (c.pkg / "spec.ilk").is_file():
        return "(no spec.ilk: no signature)"
    try:
        prog = c.ilk.parse(c.pkg)
        col = next(x for x in prog.columns if x.name == c.col)
    except Exception as e:   # noqa: BLE001 - a package that does not parse has no skeleton
        return f"(signature unavailable: {e})"
    parts = [f"{p.kind} {p.name}" + (f": {p.dtype}" if p.kind not in ("int", "ptr") else "")
             + ("[" + ", ".join(p.dims) + "]" if p.dims else "") for p in col.sig]
    lines = [f"column {col.name}({'; '.join(parts)})"]
    for tier in ("in", "cap"):
        if col.cell(tier):
            lines.append(f"\\{tier}: {col.cell(tier)}")
    return "\n".join(lines)


def make_brief(c):
    """brief.md: rank 1-3 anchors (locator, covers, quote; rank-3 files inlined), the assume list as ids only, and the
    signature skeleton. No drafter wording, and no anchor may point into laws/ (G1), so no draft reaches it."""
    out = [f"# Brief for {c.name}:{c.col}", "", "Write the formal law from this alone.", "", "## Anchors"]
    for a in c.anchor_list():
        if a.get("assume"):
            continue
        loc = a.get("path") or a.get("file") or a.get("url") or ""
        out.append(f"- {a['id']} (rank {a['rank']}): {loc}" + (f" @ {a['rev']}" if a.get("rev") else "")
                   + (f" section {a['section']}" if a.get("section") else "")
                   + (f" -- covers: {a['covers']}" if a.get("covers") else ""))
        if a.get("quote"):
            out.append("  > " + a["quote"].replace("\n", "\n  > "))
        elif a["rank"] == 3 and a.get("file") and (c.pkg / a["file"]).is_file():
            out.append("  ```\n" + (c.pkg / a["file"]).read_text().rstrip() + "\n  ```")
    out += ["", "## Assumptions the drafter used (ids only)"]
    out += [f"- {a['id']}: bears on {', '.join(a.get('bears', []))}" + (f"; tier {a['tier']}" if a.get("tier") else "")
            for a in c.anchor_list() if a.get("assume")]
    out += ["", "## Interface skeleton", "", signature_skeleton(c)]
    return "\n".join(out) + "\n"


def generate(c):
    c.dir.mkdir(parents=True, exist_ok=True)
    c.file("brief.md").write_text(make_brief(c))
    c.file("g6-law-stripped" + EXT).write_text(strip_comments(c.text))
    c.file("g6-sentences.md").write_text("".join(f"{i}. {s}\n" for i, s in sentences(c)))


# ------------------------------------------------------------------------------------------------- the gates

ROLES = {"draft-b.ilk.lean": "draft B", "back.md": "back-translator", "judge.toml": "judge",
         "judge-2.toml": "second judge", "redteam.toml": "red team"}


ROLE_GATE = {"draft B": "G2", "back-translator": "G6", "judge": "G6", "second judge": "G6", "red team": "G7"}


def missing_artifacts(c, gid):
    """The artifact names (or globs) of gate `gid` with no file here; judge-2.toml joins G6 when there is no rank-1 anchor."""
    g = c.gate(gid)
    want = list(g["artifacts"]) if g else []
    if gid == "G6" and not c.has_rank1():
        want.append("judge-2.toml")
    return [a for a in want if not any(p.is_file() for p in c.dir.glob(a))]


def check_artifacts(c):
    """-> {gate id: Verdict} for the gates whose artifacts are all present: front matter on each top-level file of an
    (A) gate, and the separation of roles (each family differs from A, the judge's from the back-translator's, the second
    judge's from both and from the first; sessions all differ). A gate whose artifacts are missing gets no entry here:
    the caller records it `missing`. The drafter's own record ([drafter] in anchors.toml) is checked under G1."""
    out = {g["id"]: Verdict(True) for g in c.gates if not missing_artifacts(c, g["id"])}
    brief = sha(c.file("brief.md").read_bytes()) if c.have("brief.md") else ""
    fronts = {}
    for g in c.gates:
        if g["id"] not in out or g["kind"] != "A":
            continue
        v = out[g["id"]]
        names = list(g["artifacts"]) + (["judge-2.toml"] if g["id"] == "G6" and not c.has_rank1() else [])
        for a in names:
            for p in sorted(c.dir.glob(a)):
                if not p.is_file() or p.parent != c.dir:
                    continue
                fm = split_front(p.read_text())[0]
                if fm is None:
                    v.ok = False; v.notes.append(f"{p.name} has no front matter (+++ TOML +++)")
                    continue
                miss = [k for k in FRONT_KEYS if not str(fm.get(k, "")).strip()]
                if miss:
                    v.ok = False; v.notes.append(f"{p.name} front matter lacks {', '.join(miss)}")
                    continue
                fam = family_of(c.settings, fm["model"])
                if fam is None:
                    v.ok = False; v.notes.append(f"{p.name}: model {fm['model']} is not listed in ratify.toml [families]")
                elif fam != fm["family"]:
                    v.ok = False; v.notes.append(f"{p.name} says family {fm['family']} but model {fm['model']} is {fam}")
                if fm["brief"] != brief:
                    v.ok = False; v.notes.append(f"{p.name} was written from another brief (hash differs)")
                fronts[p.name] = fm
    a = c.drafter()
    fams, sess = {"drafter A": a.get("family")}, {"drafter A": a.get("session")}
    for name, role in ROLES.items():
        if name in fronts:
            fams[role], sess[role] = fronts[name]["family"], fronts[name]["session"]
    apart = {"draft B": ["drafter A"], "back-translator": ["drafter A"], "red team": ["drafter A"],
             "judge": ["drafter A", "back-translator"], "second judge": ["drafter A", "back-translator", "judge"]}
    for role, others in apart.items():
        v = out.get(ROLE_GATE[role])
        for o in others:
            if v is not None and role in fams and o in fams and fams[role] and fams[role] == fams[o]:
                v.notes.append(f"same-family: {role} and {o} are both family {fams[role]}")
                v.status = v.status or "same-family"
    for r1 in sess:
        for r2 in sess:
            if r1 < r2 and sess[r1] and sess[r1] == sess[r2]:
                for r in (r1, r2):
                    v = out.get(ROLE_GATE.get(r, "G1"))
                    if v is not None:
                        v.ok = False; v.notes.append(f"{r1} and {r2} share session {sess[r1]}")
    return out


def g1(c):
    v = Verdict(True)
    fail = lambda m: (setattr(v, "ok", False), v.notes.append(m))   # noqa: E731
    if not c.have("anchors.toml"):
        return Verdict(False, ["anchors.toml missing"])
    a = c.drafter()
    if not (a.get("family") and a.get("session") and a.get("model")):
        fail("anchors.toml [drafter] needs model, family and session")
    elif family_of(c.settings, a["model"]) != a["family"]:
        fail(f"drafter A says family {a['family']} but model {a['model']} is {family_of(c.settings, a['model'])}")
    anchors, ids = c.anchor_list(), {}
    if not anchors:
        fail("anchors.toml has no [[anchor]]")
    for a in anchors:
        i = a.get("id")
        if not i or i in ids:
            fail(f"anchor id missing or repeated: {i!r}"); continue
        ids[i] = a
        if a.get("rank") not in (1, 2, 3, 4):
            fail(f"{i}: rank must be 1-4")
        if a.get("assume"):
            if a.get("rank") != 4 or not a.get("why") or not a.get("bears"):
                fail(f"{i}: an assume anchor is rank 4 with `why` and `bears`")
            elif any(c.gate(b) is None for b in a["bears"]):
                fail(f"{i}: bears on a gate RATIFY.md does not have")
            continue
        f = a.get("path") or a.get("file")
        if f:
            p = (c.pkg / f).resolve()
            if c.pkg / "laws" in p.parents:
                fail(f"{i}: an anchor may not point into laws/")
            if not p.is_file():
                if a["rank"] == 1 and a.get("sha256"):
                    v.notes.append(f"{i}: rank-1 file not on this host ({f}); declared sha256 used, not verified")
                else:
                    fail(f"{i}: {f} does not exist")
                continue
            if a.get("path") and a.get("sha256") != sha(p.read_bytes()):
                fail(f"{i}: sha256 of {f} is {sha(p.read_bytes())[:16]}..., anchors.toml says "
                     f"{str(a.get('sha256'))[:16]}...")
            if a.get("quote") and a["quote"] not in p.read_text():
                fail(f"{i}: the quote does not occur verbatim in {f}")
        elif a.get("url"):
            if not (a.get("rev") and a.get("sha256")):
                fail(f"{i}: a url anchor needs rev and sha256")
            else:
                v.notes.append(f"{i}: url anchor not fetched (declared sha256)")
        elif a.get("section") and a.get("quote"):
            if a.get("sha256") != sha(a["quote"]):
                fail(f"{i}: sha256 is not the hash of the quote")
        else:
            fail(f"{i}: no locator (path, file+quote, url+rev+sha256, section+quote)")
    law = parse_law(c.text)
    cites = citations(c.text)
    for name in cites:
        if name not in law["clauses"]:
            fail(f"--@ line names {name}, which is not a clause of the law")
    assume_only = []
    for cl in law["clauses"]:
        got = cites.get(cl)
        if not got:
            fail(f"clause {cl} has no `--@ {cl}: <anchor>` line"); continue
        unknown = [x for x in got if x not in ids]
        if unknown:
            fail(f"clause {cl} cites unknown anchors {', '.join(unknown)}")
        for x in got:
            t = ids.get(x, {}).get("tier")
            if t and not cl.startswith(f"pre_{t}"):
                fail(f"clause {cl} cites tier anchor {x}, allowed only in pre_{t}")
        if got and all(ids.get(x, {}).get("assume") for x in got):
            assume_only.append((cl, got))
    for cl, got in assume_only:                 # the clause must appear in the artifact of every gate its anchors bear on
        for gid in sorted({b for x in got if x in ids for b in ids[x].get("bears", [])} - {"G1"}):
            if missing_artifacts(c, gid):
                v.notes.append(f"assumption-only clause {cl} bears on {gid}, whose artifacts are not here yet")
                continue
            texts = [p.read_text() for p in c.artifact_files(gid) if p.suffix in (".toml", ".md", ".lean")]
            if gid != "G1" and not any(cl in t for t in texts):
                fail(f"assumption-only clause {cl} is not in the artifacts of {gid}")
    if not c.has_rank1():                       # no upstream: closed example laws
        exs = [d["name"] for d in law["defs"] if re.fullmatch(r"ex_\d+", d["name"])]
        if not exs:
            fail("no rank-1 anchor and no ex_<n> closed laws from the rank-3 examples")
        for e in exs:
            cited = [ids[x] for x in cites.get(e, []) if x in ids]
            if not any(a["rank"] == 3 and a.get("quote") for a in cited):
                fail(f"{e} does not cite a rank-3 quote")
        if exs and v.ok:
            res, err = c.decide(exs)
            if err:
                fail("evaluating the ex_ laws failed: " + err)
            for e, r in zip(exs, res):
                if not r:
                    fail(f"{e} evaluates false")
    return v


def g2(c):
    v = Verdict(True)
    fail = lambda m: (setattr(v, "ok", False), v.notes.append(m))   # noqa: E731
    b_text = c.body("draft-b.ilk.lean")
    if law_body(b_text).strip() == law_body(c.text).strip():
        fail("draft B is a copy of draft A")
    law_a, law_b = parse_law(c.text), parse_law(b_text)
    names_b = {d["name"] for d in law_b["defs"]}
    equiv = {d.get("name"): d for d in c.toml("equiv.toml").get("def", [])}
    for d in law_a["defs"]:
        if d["type"] == "Prop" or d["name"] in ("pre",) or re.fullmatch(r"pre_\w+", d["name"]):
            continue
        e = equiv.get(d["name"])
        if not e:
            fail(f"equiv.toml has no entry for executable definition {d['name']}"); continue
        if d["name"] not in names_b:
            fail(f"draft B does not define {d['name']}")
        if e.get("method") == "proof":
            fail(f"{d['name']}: method proof is not admitted in v1 (no tactics in subset.toml); use scope")
        elif e.get("method") != "scope":
            fail(f"{d['name']}: method must be scope")
        if e.get("distinguishing") and not e.get("settled_by"):
            fail(f"{d['name']}: distinguishing inputs without the anchor that settled them")
        ids = {a["id"]: a for a in c.anchor_list()}
        if e.get("settled_by") and ids.get(e["settled_by"], {}).get("rank", 9) > 2:
            fail(f"{d['name']}: settled_by must be a rank 1-2 anchor")
    if not v.ok:
        return v
    if not c.have("xcheck.py"):
        return Verdict(False, ["xcheck.py missing (G3 glue is needed to check draft B over the scope)"])
    with tempfile.TemporaryDirectory(prefix="ilk-ratify-b-") as tmp:
        b = Path(tmp) / "draft-b.ilk.lean"
        b.write_text(b_text)
        rc, info, out = c.xcheck(b)
    if rc != 0:
        fail(f"draft B disagrees with rank 2 over the scope (xcheck exit {rc}): {out.splitlines()[-1] if out else ''}")
    else:
        v.notes.append(f"draft B equals rank 2 on the scope ({info and info.get('cases')} cases)")
    return v


def g3(c):
    v = Verdict(True)
    fail = lambda m: (setattr(v, "ok", False), v.notes.append(m))   # noqa: E731
    sc = c.toml("scope.toml")
    m = c.settings["budgets"]["scope_literal_margin"]
    sets = {k: set(x) for k, x in sc.get("sets", {}).items()}
    dom = sc.get("domain", {})
    exempt = sc.get("exempt", {})
    for lit in literals(c.text):
        if str(lit) in exempt:
            continue
        for name, s in sets.items():
            lo, hi = dom.get(name, [0, None])
            need = {x for x in range(lit - m, lit + m + 1) if x >= lo and (hi is None or x <= hi)}
            if need and need <= s:
                break
        else:
            fail(f"literal {lit}: no scope set holds {lit - m}..{lit + m} inside its domain (or exempt it with a reason)")
    for key in sc.get("rank2", {}).get("ledger", []) or []:
        rec = read_ledger(c.pkg).get("cells", {}).get(key)
        if not rec or rec.get("status") != "pass":
            fail(f"rank-2 record {key} is not a passing ledger record")
    if not sc.get("rank2", {}).get("ledger"):
        fail("scope.toml [rank2] ledger names no golden record")
    rc, info, out = c.xcheck(c.law)
    if rc != 0:
        fail(f"xcheck.py: Lean reference and rank 2 disagree or broke (exit {rc}): {out.splitlines()[-1] if out else ''}")
    elif not info or not info.get("cases"):
        fail("xcheck.py printed no JSON line with a positive `cases`")
    else:
        v.notes.append(f"xcheck: {info.get('cases')} cases equal to rank 2")
    return v


def g4(c):
    v = Verdict(True)
    fail = lambda m: (setattr(v, "ok", False), v.notes.append(m))   # noqa: E731
    pre = c.toml("pre.toml")
    law = parse_law(c.text)
    preds = {d["name"]: d for d in law["defs"] if re.fullmatch(r"pre(_\w+)?", d["name"])}
    if "pre" not in preds:
        return Verdict(False, ["the law defines no `pre`"])
    wit = pre.get("witness", [])
    for p in preds:
        if not any(w.get("pred", "pre") == p for w in wit):
            fail(f"no witness for {p}")
    # (a) witnesses
    res, err = c.decide([f"{w.get('pred', 'pre')} {w['args']}" for w in wit])
    if err:
        fail("evaluating the witnesses failed: " + err)
    for w, r in zip(wit, res):
        if not r:
            fail(f"witness {w.get('pred', 'pre')} {w['args'][:60]} does not satisfy the precondition")
    # (b) real calls
    cmd = pre.get("capture", {}).get("command")
    if not cmd:
        fail("pre.toml [capture] command is missing (real calls)")
    else:
        r = c.run_cmd(cmd)
        calls = []
        for ln in r.stdout.splitlines():
            try:
                o = json.loads(ln)
                calls.append((o.get("pred", "pre"), o["args"]))
            except (ValueError, KeyError):
                pass
        if r.returncode or not calls:
            fail(f"capture command gave exit {r.returncode} and {len(calls)} calls")
        else:
            res, err = c.decide([f"{p} {a}" for p, a in calls])
            if err:
                fail("evaluating the real calls failed: " + err)
            bad = [calls[i] for i, ok in enumerate(res) if not ok]
            if bad:
                fail(f"{len(bad)} of {len(calls)} real calls violate {bad[0][0]}: {bad[0][1][:80]}")
            else:
                v.notes.append(f"{len(calls)} real calls satisfy their preconditions")
    # (c) necessity of each assumption-only conjunct
    cites, ids = citations(c.text), {a["id"]: a for a in c.anchor_list()}
    entries = {e.get("id"): e for e in pre.get("conjunct", [])}
    for cl in law["clauses"]:
        pred, _, k = cl.partition(".")
        if not k or not cites.get(cl) or not all(ids.get(x, {}).get("assume") for x in cites[cl]):
            continue
        e = entries.get(cl)
        if not e:
            fail(f"assumption-only conjunct {cl} has neither a necessity witness nor a reason"); continue
        if e.get("reason"):
            continue
        if not (e.get("violates") and e.get("breaks")):
            fail(f"{cl}: give `reason`, or `violates` and `breaks`"); continue
        d = preds[pred]
        parts = law["conj"][pred]
        defs = [f"abbrev __c{i + 1} {d['binders']} : Prop := {t}" for i, t in enumerate(parts)]
        props = [f"__c{i + 1} {e['violates']}" for i in range(len(parts))]
        rc, out, errt = c.lean(defs + [f"#eval decide ({p})" for p in props])
        out = bools(out)
        if rc or len(out) != len(parts):
            fail(f"{cl}: evaluating the necessity witness failed: {first_error(errt)}"); continue
        truth = [o == "true" for o in out]
        want = [j != int(k) - 1 for j in range(len(parts))]
        if truth != want:
            fail(f"{cl}: `violates` must break conjunct {k} and no other (got {truth})")
        elif c.run_cmd(e["breaks"]).returncode != 0:
            fail(f"{cl}: the breaking run did not demonstrate a violation of the law")
    return v


MUTATIONS = [("<", "≤"), ("≤", "<"), (">", "≥"), ("≥", ">"), ("∧", "∨"), ("∨", "∧"), ("≠", "="), ("=", "≠")]


def mutants(text, defs, seed):
    """Deterministic list of (id, mutated text) over the named definitions' bodies."""
    clean = subset_gate.blank(text)
    out = []
    spans = []
    for m in DECL.finditer(clean):
        if m.group(2) in defs:
            nxt = BOUNDARY.search(clean, m.end())
            spans.append((m.group(2), clean.index(":=", m.end()) + 2, nxt.start() if nxt else len(clean)))
    for name, lo, hi in spans:
        body = clean[lo:hi]
        for i, ch in enumerate(body):
            at = lo + i
            prev, nxt = body[i - 1:i], body[i + 1:i + 2]
            if ch in "<>" and (nxt in ("=", ">", ";", "|") or prev in ("<", "-", "=")):
                continue                              # <=, <>, <;>, ->, =>, >> are not comparisons
            if ch == "=" and (prev in (":", "<", ">", "=", "!") or nxt in ("=", ">")):
                continue
            if ch in "<≤>≥∧∨≠=":
                new = dict(MUTATIONS)[ch]
                out.append((f"{name}@{at}:{ch}>{new}", text[:at] + new + text[at + 1:]))
        for m in re.finditer(r"(?<![\w#.'])\d+(?![\w.'])", body):
            at, n = lo + m.start(), int(m.group(0))
            for d in (+1, -1):
                if n + d >= 0:
                    out.append((f"{name}@{at}:{n}>{n + d}", text[:at] + str(n + d) + text[at + len(m.group(0)):]))
    random.Random(seed).shuffle(out)
    return out


def g5(c):
    v = Verdict(True)
    fail = lambda m: (setattr(v, "ok", False), v.notes.append(m))   # noqa: E731
    mt = c.toml("mutants.toml")
    s = mt.get("supersede")
    if not s or not all(s.get(k) for k in ("law", "word", "flip", "cells")):
        fail("mutants.toml [supersede] needs law (with {W}), word, flip and cells")
    else:
        w = f"({s['word']})"
        props = [s["law"].replace("{W}", w)] + [s["law"].replace("{W}", f"(({s['flip']}) {w} {a})") for a in s["cells"]]
        res, err = c.decide(props)
        if err:
            fail("evaluating the supersede check failed: " + err)
        elif not res[0]:
            fail("the law does not hold of the reference output")
        elif any(res[1:]):
            n = sum(res[1:])
            fail(f"flipping a single output element still satisfies the law in {n} of {len(s['cells'])} cells")
        else:
            v.notes.append(f"flipping any of {len(s['cells'])} output elements breaks the law")
    if not c.have("xcheck.py"):
        return Verdict(False, v.notes + ["xcheck.py missing (the mutants are checked against rank 2)"])
    low = c.settings["budgets"]["mutants_min"]
    pool = mutants(c.text, set(mt.get("reference", [])), mt.get("seed", 0))
    surv = {x.get("id"): x for x in mt.get("survivor", [])}
    killed, survived, skipped, tried = 0, [], 0, 0

    def one(item):
        with tempfile.TemporaryDirectory(prefix="ilk-mutant-") as tmp:
            f = Path(tmp) / "mutant.ilk.lean"
            f.write_text(item[1])
            return item[0], c.xcheck(f)[0]

    cap = 5 * low
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        while killed < low and tried < min(cap, len(pool)):
            batch = pool[tried:tried + 4]
            tried += len(batch)
            for mid, rc in ex.map(one, batch):
                if rc == 1:
                    killed += 1
                elif rc == 0:
                    survived.append(mid)
                else:
                    skipped += 1
    for mid in survived:
        e = surv.get(mid)
        if not e or not e.get("equivalent"):
            fail(f"mutant {mid} survives and mutants.toml does not prove it equivalent: widen the scope or fix the law")
    if killed < low:
        fail(f"only {killed} mutants killed ({skipped} did not compile, {len(survived)} survived), need {low}")
    else:
        v.notes.append(f"{killed} mutants killed, {len(survived)} survivors, {skipped} skipped (did not compile)")
    return v


def g6(c):
    v = Verdict(True)
    fail = lambda m: (setattr(v, "ok", False), v.notes.append(m))   # noqa: E731
    fb = c.front("back.md")
    if fb.get("input") != sha(c.file("g6-law-stripped" + EXT).read_bytes()):
        fail("back.md front matter `input` is not the hash of g6-law-stripped.ilk.lean (not translated from the stripped law)")
    if len(c.body("back.md").strip()) < 20:
        fail("back.md has no translation")
    sents = sentences(c)
    law = parse_law(c.text)
    judges = ["judge.toml"] + ([] if c.has_rank1() else ["judge-2.toml"])
    for jf in judges:
        if not c.have(jf):
            fail(f"missing {jf}"); continue
        j = c.toml(jf)
        if j.get("back") != sha(c.file("back.md").read_bytes()):
            fail(f"{jf}: judged another back.md")
        if j.get("sentences") != sha(c.file("g6-sentences.md").read_bytes()):
            fail(f"{jf}: judged other rank-3 sentences")
        by_s = {x.get("id"): x for x in j.get("sentence", [])}
        for sid, _ in sents:
            x = by_s.get(sid)
            if not x or x.get("verdict") not in ("covered", "contradicted", "out-of-scope"):
                fail(f"{jf}: sentence {sid} has no valid verdict")
            elif x["verdict"] == "contradicted":
                fail(f"{jf}: sentence {sid} is contradicted: {x.get('reason', '')}")
            elif x["verdict"] == "out-of-scope" and not x.get("reason"):
                fail(f"{jf}: sentence {sid} is out-of-scope without a reason")
        by_c = {x.get("name"): x for x in j.get("clause", [])}
        for cl in law["clauses"]:
            x = by_c.get(cl)
            if not x or x.get("verdict") not in ("intended", "unexplained"):
                fail(f"{jf}: clause {cl} has no valid verdict")
            elif x["verdict"] == "unexplained":
                fail(f"{jf}: clause {cl} is unexplained")
    return v


def g7(c):
    v = Verdict(True)
    fail = lambda m: (setattr(v, "ok", False), v.notes.append(m))   # noqa: E731
    fm, rt = c.front("redteam.toml"), c.toml("redteam.toml")
    b = c.settings["budgets"]
    if not isinstance(fm.get("minutes"), (int, float)) or fm["minutes"] < b["redteam_minutes"]:
        fail(f"red team recorded {fm.get('minutes')} minutes, need at least {b['redteam_minutes']}")
    attacks = rt.get("attack", [])
    if len(attacks) < b["redteam_attacks_min"]:
        fail(f"{len(attacks)} recorded attacks, need at least {b['redteam_attacks_min']}")
    cmds = " ".join(a.get("command", "") for a in attacks)
    for p in sorted((c.dir / "redteam").glob("*.py")) if (c.dir / "redteam").is_dir() else []:
        if p.name not in cmds:
            fail(f"redteam/{p.name} is not used by any attack")
    for a in attacks:
        if not a.get("id") or not a.get("command"):
            fail("an attack needs id and command"); continue
        r = c.run_cmd(a["command"])
        if r.returncode == 1:
            fail(f"attack {a['id']} succeeded: the law is too weak ({(r.stdout + r.stderr).strip()[-200:]})")
        elif r.returncode != 0:
            fail(f"attack {a['id']} did not run (exit {r.returncode}): {(r.stderr or r.stdout).strip()[-200:]}")
    if v.ok:
        v.notes.append(f"{len(attacks)} attacks replayed; the law held")
    return v


GATES = {"G1": g1, "G2": g2, "G3": g3, "G4": g4, "G5": g5, "G6": g6, "G7": g7}
CHEAP = ("G1",)                       # run before the gates that run things
COSTLY = ("G3", "G4", "G5", "G2", "G6", "G7")


# ------------------------------------------------------------------------------------------------- the command

ORDER = CHEAP + COSTLY               # cost order; a gate runs only when its artifacts are here and G1 passed
NEEDS = {"G2": ("scope.toml", "xcheck.py"), "G5": ("scope.toml", "xcheck.py")}   # G3's glue, which these gates run
                                     # rank 2 through (RATIFY.md: B over both scopes; mutants on the G3 scope). Absent,
                                     # the gate is `not-run`, not refused; G3 need not have passed.


def ratify(c, write=True):
    """Run every gate that can run, each on its own artifacts. -> (ok, {gate: Verdict}); ok only when every gate of
    the table passed (not missing, not same-family) and this file implements the procedure's version. The caller
    writes the ledger record and, on success, MANIFEST and the status line."""
    ver = procedure_version(c.procedure)
    if ver != c.settings["version"]:
        raise RuntimeError(f"RATIFY.md says version {ver}, ratify.toml says {c.settings['version']}")
    generate(c)
    verdicts = {}
    present = check_artifacts(c)
    table = [g["id"] for g in c.gates]
    for gid in [g for g in ORDER if g in table] + [g for g in table if g not in ORDER]:
        miss = missing_artifacts(c, gid)
        if miss:
            verdicts[gid] = Verdict(False, [f"missing artifact {a}" for a in miss], "missing")
            continue
        if gid != "G1" and verdicts.get("G1", Verdict(False)).state != "pass":
            verdicts[gid] = Verdict(False, ["not run: G1 (provenance) has not passed"], "not-run")
            continue
        art = present[gid]
        if not art.ok:
            verdicts[gid] = art
            continue
        glue = [n for n in NEEDS.get(gid, ()) if not c.have(n)]
        if glue:
            verdicts[gid] = Verdict(False, [f"not run: needs G3's {', '.join(glue)}"], "not-run")
            continue
        fn = GATES.get(gid)
        v = fn(c) if fn else Verdict(False, [f"{gid} is in RATIFY.md but ratify.py has no such gate"])
        v.notes = art.notes + v.notes
        if v.ok and art.status:
            v.status = art.status
        verdicts[gid] = v
    if c.settings["version"] != IMPLEMENTS:
        verdicts["procedure"] = Verdict(False, [
            f"ilk ratify implements procedure v{IMPLEMENTS} and the procedure is v{c.settings['version']}: the verdicts "
            f"here are v{IMPLEMENTS} checks, and no law is ratified until ratify.py has what RATIFY-LOG.md lists"])
    ok = all(v.state == "pass" for v in verdicts.values()) and all(g in verdicts for g in table)
    return ok, verdicts


def earned(verdicts):
    """The ladder (labels.toml, RATIFY.md): ratified when every gate passed, cross-checked when G1 and G3 did."""
    st = {k: v.state for k, v in verdicts.items()}
    if all(s == "pass" for s in st.values()):
        return "ratified"
    return "cross-checked" if st.get("G1") == "pass" and st.get("G3") == "pass" else "draft"


def record(c, ok, verdicts, ev):
    root = c.pkg.parent
    prog = SimpleNamespace(root=root, name=c.name)
    led = c.ilk.load_ledger(prog)
    led["cells"][ledger_key(c)] = {
        "status": "pass" if ok else ("fail" if any(v.state == "fail" for v in verdicts.values()) else "incomplete"),
        "label": earned(verdicts), "procedure": c.settings["version"], "implements": IMPLEMENTS,
        "inputs": sha(manifest_text(c)), "evidence": ev,
        "checked": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "gates": {k: {"status": v.state, "notes": v.notes} for k, v in verdicts.items()}}
    c.ilk.save_ledger(prog, led)


def run(pkg, cols, ilkmod, settings_path=None, gates_path=None):
    """`settings_path`, `gates_path`: other ratify.toml / RATIFY.md, for tests only (there is deliberately no CLI flag)."""
    settings = load_settings(settings_path)
    gates = gate_table(gates_path)
    if not gates or not cols:
        print("usage: ilk.py ratify PKG --col C[,C2]", file=sys.stderr)
        return 2
    rc = 0
    for col in cols:
        pkgp = Path(pkg)
        if not (pkgp / "laws" / f"{col}{EXT}").is_file():
            print(f"ilk ratify: no formal law laws/{col}{EXT}", file=sys.stderr)
            return 2
        c = Ctx(pkgp, col, settings, gates, ilkmod, gates_path)
        try:
            ok, verdicts = ratify(c)
        except RuntimeError as e:
            print(f"ilk ratify: {e}", file=sys.stderr)
            return 2
        label = f"{c.name}:{col}"
        for k, vd in verdicts.items():
            print(f"  {k}: {vd.state}")
            for n in vd.notes:
                print(f"        {n}")
        body = law_body(c.law.read_text())
        if ok:
            (c.dir / "MANIFEST").write_text(manifest_text(c))
            ev = evidence(c)
            line = (f"-- status: RATIFIED procedure v{settings['version']} "
                    f"{datetime.date.today().isoformat()} evidence:{ev[:16]}")
            c.law.write_text(line + "\n" + body)
            record(c, True, verdicts, ev)
            print(f"ratify: {label} ratified v{settings['version']} (every gate of RATIFY.md passed; evidence:{ev[:16]})")
        else:
            mf = c.dir / "MANIFEST"
            if mf.exists():
                mf.unlink()
            c.law.write_text(UNRATIFIED + "\n" + body)
            record(c, False, verdicts, "")
            refused = [k for k, v in verdicts.items() if v.state == "fail"]
            open_ = [f"{k} {v.state}" for k, v in verdicts.items() if v.state not in ("pass", "fail")]
            print(f"ratify: {label} not ratified" + (f": refused by {', '.join(refused)}" if refused else "")
                  + (f"; not passed yet: {', '.join(open_)}" if open_ else ""))
            rc = max(rc, 1 if refused else 3)
        lab, note = law_label(c.pkg, col, settings, c.gates)
        missing = [r for r in LADDER if LADDER.index(r) > LADDER.index(lab.split()[0])]
        print(f"ratify: {label} highest label earned: {lab}" + (f" ({note})" if note else "")
              + (f" · missing: {', '.join(missing)}" if missing else ""))
    return rc
