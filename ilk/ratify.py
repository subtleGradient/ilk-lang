r"""ilk ratify: run the gates of the law ratification procedure, each on its own artifacts, and record the label earned.

    ilk.py ratify PKG --col C[,C2]

The procedure is ilk/lean/RATIFY.md; its settings are ilk/lean/ratify.toml; RATIFY-LOG.md beside them gives each
version's file hashes. This file holds mechanism only: the version, the budgets, the model families and the attack
classes come from ratify.toml, and the list of gates and the artifact each one needs are read from the gate table of
RATIFY.md (a row `| **G1 Provenance** (M) | checks | artifacts |`; the artifacts are the `backticked` file names or
globs of the last cell; (A) marks an agent gate, whose files need front matter). One function per gate; a gate in
the table with no function here is refused ("amend ratify.py"), never skipped.

Order (the ladder: a gate needs only its own artifacts). (1) brief.md and every agent gate's input folder are
generated; (2) each gate's artifacts are checked for presence and, for an agent gate, front matter, family and
session separation: a gate with an artifact missing is recorded `missing` and the others still run; (3) G1 (cheap);
only if it passes (4) the gates that run things, each on its own: G3 G4 G5, then G2 G6 G7. G2 and G5 run rank 2
through G3's glue (scope.toml, xcheck.py), so without it they are `not-run`. Each verdict is written to the ledger
record `<pkg>:<col>/law@ratify` (status pass/fail/incomplete, the label earned, the evidence hash when it passes,
per-gate status and notes). Labels (labels.toml): `ratified vN` when every gate passed and this file implements vN;
`cross-checked` when G1 and G3 passed; else `draft`. An agent gate whose roles share a family is `same-family`, never
`pass`. Only a ratification writes `<col>.ratify/MANIFEST` and the law's first line; otherwise MANIFEST is removed and
the first line reset to `-- status: UNRATIFIED`. The run ends with the rank-3 quotes the law cites (RATIFY.md: the
user sees them). Exit 0 ratified, 1 a gate refused, 3 no gate refused but some are missing, not run or same-family,
2 usage or toolchain problem.

Conventions this file defines (RATIFY.md does not fix them; fold them into it when it is next revised):
  law files      laws/<col>.ilk.lean (its first line is the status line) and laws/<col>.<T>.ilk.lean (law_<T>,
                 spliced after tier T's cell words, as `ilk prove` does). Both are the law: clauses, citations,
                 MANIFEST (minus a first status line), G5's rejection witnesses and G6's back-translation cover both.
  clauses        top-level `def`/`abbrev` of every law file, and the top-level `∧` conjuncts of `pre`/`pre_<T>` named
                 `pre.1`, `pre.2`... (the parser splits at `∧` outside brackets: write a quantifier's body in parentheses).
  front matter   an agent file starts with `+++` / TOML / `+++` holding `model family session date brief` (brief =
                 sha256 of brief.md). Applies to every top-level file of an (A) gate; scripts in subfolders
                 (redteam/*.py) are covered by their gate's TOML. It is stripped before a file is read or run. A model
                 ratify.toml [families] does not list is refused; `family` must be the one it lists.
  anchors.toml   `[drafter]` model family session date: A. `[[anchor]]` id, rank, and one locator:
                   rank 1/2  `path` (package-relative) + `sha256`; rank 1 also `url`+`rev`+`sha256` (never fetched:
                             rank 4 on this host) or `std = "<name>"` (the shared checklist ilk/lean/anchors/<name>.toml)
                   rank 3    `quote` + `said = "<file>:<line>"` (package-relative; committed in git and unmodified; the
                             quote occurs verbatim in the file, its first line on that line; the path or line holds a
                             date YYYY-MM-DD)
                   rank 4    `drafted = true` + `quote` (agent prose), or `assume = true` + `why` + `bears = [gates]`
                             (+ `tier`)
                 `covers` goes into the brief. A rank-1 anchor this host cannot read counts as rank 4 here (noted).
  mandatory      added by the tool (ids start `m:`; a drafter may cite them, not define them), from spec.ilk and
                 hooks.py: `m:spec` (rank 2: the column's block of spec.ilk), `m:ref:<path>` (rank 2: hooks.py and
                 each file of its law_sources hook), `m:intent.N` / `m:in.N` (rank 3: each “ ” span of @intent and of
                 the column's \in), `m:drafted` (rank 4: @intent and \in outside quotes, and \cap), `m:source.N`
                 (rank 1: each `·` part of @source whose first word is a readable file; else rank 4 here), and
                 `m:abi:<std>` (rank 1) for each tier T with a laws/<col>.<T>.ilk.lean: every checklist
                 ilk/lean/anchors/<std>.toml whose `tiers` lists T; none is a G1 refusal. A package with no spec.ilk
                 (hello, which AGENTS.md exempts from it) has none, and G1 says so; a spec.ilk that does not parse or
                 has no such column is a G1 refusal.
  checklists     ilk/lean/anchors/<std>.toml: `title`, `tiers = [...]`, `[author] model family`, `[review] model
                 family session date`, `[[item]] n text` (verbatim sentences). The review's family must differ from
                 the author's (same family: G1 is `same-family`).
  executable     "no rank 1 or 2" (RATIFY.md) means: no rank-1 anchor readable here and no rank-2 anchor other than
                 m:spec. Then the law needs closed laws `ex_<n>` citing a rank-3 quote (evaluated true), and
                 judge-2.toml of a third family.
  assumption-only a clause citing only rank-4 anchors (as ranked here), a clause reach.toml names for a survivor
                 (reference-only), or a `pre` conjunct draft B does not have (by its normalized text).
  scope.toml     `[sets]` name -> ints; `[domain]` name -> [lo, hi]; `[exempt]` "<literal>" or "<a>=<b>" -> why;
                 `[sizes]` size argument -> set name (every `int` argument of the column; G3 checks each two can
                 differ); `[pre]` binder of pre -> set name (default: the set of that name); `[rank2] ledger =
                 [keys]`: rank 2's golden records, each `pass` with golden evidence, at least one verified at its
                 current hash on this host. G3's margin check: for each decimal literal c of the law, some set holds
                 c-m..c+m inside its domain (m = scope_literal_margin, domain default [0, ∞)). scope-b.toml (G2) has
                 the same form; the scope of G3 is scope.toml joined with scope-b.toml when that exists.
  xcheck.py      `python3 xcheck.py LAWFILE SCOPE...` (cwd = repo root): runs the Lean law in LAWFILE against rank 2
                 on the joined scopes; exit 0 equal, 1 differ, 2 broken; last stdout line JSON `{"cases": N, ...}`.
  reach.toml     G3(c). `command` runs rank 2's golden check with ILK_REACH_SOURCE (a mutated copy of one rank-2
                 source) and ILK_REACH_ANCHOR (the original's path) in the environment: exit 0 golden holds (the
                 mutant survives), 1 golden fails (killed), other: broken. Mutated: every rank-2 `.py` anchor except
                 hooks.py, or `[[source]] anchor functions` to name the functions, nested ones too (a drafter's choice
                 the summary prints; hooks.py is mutated when a [[source]] names it). A chosen function brings the
                 module constants it reads (`WIN = 64`). Mutants (Python ast): < <= > >= == != swapped, and/or and
                 & / | swapped, an operand of one dropped (NumPy writes its ∧ ∨ as & |), int literals ±1, if/else
                 branches swapped. `[[survivor]] id clause` (id: reach_ids): every survivor names
                 the clause stating the same thing; that clause becomes reference-only and must cite an assume anchor.
  pre.toml       `[[witness]] pred args`; `[capture] command` prints JSON lines `{"pred", "args", "sizes": {name: n}}`
                 (real calls) and `[capture] ends = {name = [lo, hi]}` for every `int` argument of the column: some
                 call has each end; `[[conjunct]] id` with `reason`, or `violates` (args violating only that conjunct)
                 and `breaks` (a command: the reference breaks the law, exit 0) or `[conjunct.tiers] <T> = command`
                 (each tier's guarded cell breaks it). A `pre` conjunct needs every tier of the column there; fewer
                 means it is those cells' limit and moves to pre_<T>.
  mutants.toml   `[supersede] law word cells bits` (`law` a Lean Prop with `{W}` for the output word function, `word`
                 its Lean term, `cells` the addresses, `bits` the element width): the tool flips every bit of every
                 cell. `[[survivor]] id proof` (a file here defining `theorem equivalent : <statement>`; the tool
                 states it: `∀ binders, A.f x.. = mutant.f x..`). Mutants: every executable definition of the law
                 (not a Prop, not pre); < ≤ > ≥ = ≠ swapped, ∧ ∨ && || swapped, literals ±1, if/else branches
                 swapped, a conjunct of a top-level `∧`/`&&` chain dropped. All of them run; `seed` is ignored.
  reject.ilk.lean for each top-level conjunct i of each law Prop P with arguments (not pre, not ex_<n>), in every law
                 file: `theorem reject_<P>_<i> : ∃ <P's binders>, ¬ <P>__c<i> <args>`; the tool defines
                 `<P>__c<i>` as that conjunct and checks the file with Lean, the subset gate and the axiom audit.
  equiv.toml     `[[def]] name method ("scope"; "proof" is refused until tactics are admitted) distinguishing settled_by`
                 per executable definition of A. G2 also compares `pre` of A and B with Lean on the joined scopes.
  inputs/        written here for each agent role, to be copied into its fresh directory: G2/brief.md;
                 G6-back/law.ilk.lean (every law file, comments stripped); G6-judge/sentences.md (and back.md once it
                 exists); G7/brief.md, G7/law.ilk.lean, G7/attacks.md.
  judge.toml     `back` (sha256 of back.md), `sentences` (sha256 of inputs/G6-judge/sentences.md), `[[sentence]] id
                 verdict (covered contradicted missing out-of-scope) reason law overruled_by`, `[[clause]] name verdict
                 (intended assumed unexplained) anchor`. back.md front matter has `input` = sha256 of
                 inputs/G6-back/law.ilk.lean. A `missing` sentence names in `law` the law that covers it, else it
                 blocks; a `contradicted` drafted sentence is overruled only by a rank 1-2 `overruled_by` anchor.
  redteam.toml   front matter also has `minutes` (spent, at least redteam_minutes); `[[attack]] id class` with
                 `command` (exit 0 the law held, 1 the attack found a disagreement: the law is too weak), or
                 `claimed = "..."` + `refuted_by` (a theorem of reject.ilk.lean), or `na` (the reason the class does
                 not apply). Every class of ratify.toml [attacks] has one; replayable attacks >= redteam_attacks_min.
  history/       a blocking verdict of an agent gate (G2 B disagrees, G6 contradicted/missing/unexplained, G7 attack
                 succeeded or a claim stands) is written to history/<gate>-<inputs hash>.toml; while one exists for
                 the gate's current inputs (G2: brief.md; G6: the stripped law and sentences; G7: brief and law), the
                 gate is refused, so a new artifact cannot shop for a pass.
  other hosts    an anchor the host that ran the gates could not read (a file outside the repo) has no hash there; the
                 ledger record lists it in `unread`. A host that can read it does not call the record stale for that:
                 the verdicts never used the file. (The other way round, the record is stale.)
  MANIFEST       also `procedure:RATIFY.md` and `procedure:ratify.toml`. A later procedure change does not void a
                 ratification; it shows `ratified v<old> (current v<new>)` (RATIFY.md, "Learning").
  commands       `{dir}` `{law}` `{pkg}` `{python}` expand to the .ratify folder, the law file, the package and the
                 Python running this (the one with NumPy; plain python3 may have none); run from the repo root with ILK_PKG, ILK_COL, ILK_LAW in the environment, after IlkLean is built (Ctx.lean_ready).
Not implemented (so IMPLEMENTS stays 1, and no law is stamped v2): G5(a) places the outputs by `ilk`'s own memory
layout for the signature (the word function and cells still come from mutants.toml), and the rejection witnesses of
law Props without arguments (law_<T> over the run) are not stated by the tool, only reported."""
from __future__ import annotations

import ast
import concurrent.futures
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace

import prove
import subset_gate

LEAN_DIR = prove.LEAN_DIR
SETTINGS = LEAN_DIR / "ratify.toml"
PROCEDURE = LEAN_DIR / "RATIFY.md"
IMPLEMENTS = 1    # the procedure version whose checks this file implements in full. The gates below are v2's (RATIFY-LOG.md,
                  # "For the `ilk ratify` lane"), except what the docstring lists under "Not implemented"; until that is
                  # done this stays 1 and no law is ratified: a status line must not name a version nobody checked.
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
    gate was not run, which is not a refusal), not-run (something it needs is not there or has not passed),
    same-family (an agent gate whose roles share a model family: real evidence, never `pass`). `blocking` lists the
    findings of an agent gate that are kept in history/."""
    ok: bool
    notes: list = field(default_factory=list)
    status: str = ""
    blocking: list = field(default_factory=list)

    @property
    def state(self):
        if self.status in ("missing", "not-run"):
            return self.status
        return "fail" if not self.ok else (self.status or "pass")

    def fail(self, msg, blocking=False):
        self.ok = False
        self.notes.append(msg)
        if blocking:
            self.blocking.append(msg)


_HASHES = {}


def file_sha(p):
    """sha256 of a file's bytes, cached by size and mtime (sources such as model files are large)."""
    p = Path(p)
    st = p.stat()
    key = (str(p), st.st_size, st.st_mtime_ns)
    if key not in _HASHES:
        _HASHES[key] = sha(p.read_bytes())
    return _HASHES[key]


def rel(p, base):
    return os.path.relpath(Path(p).resolve(), Path(base).resolve())


class Ctx:
    def __init__(self, pkg, col, settings, gates, ilkmod=None, procedure=None, settings_path=None):
        self.procedure = Path(procedure or PROCEDURE)        # RATIFY.md in force (tests pass another)
        self.settings_path = Path(settings_path or SETTINGS)
        self.pkg, self.col = Path(pkg).resolve(), col
        self.name = self.pkg.name.removesuffix(".ilk")
        self.settings, self.gates, self.ilk = settings, gates, ilkmod
        self.law = self.pkg / "laws" / f"{col}{EXT}"
        self.dir = self.pkg / "laws" / f"{col}.ratify"
        self.text = self.law.read_text()
        self.ns = f"{prove.ident(self.name)}.{prove.ident(col)}"
        self._anchors = None
        self._spec = None
        self._checked = None
        self._lake = None

    # -- files
    def file(self, name):
        return self.dir / name

    def have(self, name):
        return self.file(name).is_file()

    def toml(self, name):
        return read_toml(self.file(name))

    def front(self, name):
        return split_front(self.file(name).read_text())[0] or {}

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

    def tier_laws(self):
        """{tier: path} of laws/<col>.<T>.ilk.lean."""
        out = {}
        for f in sorted((self.pkg / "laws").glob(f"{self.col}.*{EXT}")):
            t = f.name[len(self.col) + 1:-len(EXT)]
            if t and "." not in t:
                out[t] = f
        return out

    def law_files(self):
        """[(path, text)] of the law: the column's file, then each tier's."""
        return [(self.law, self.text)] + [(f, f.read_text()) for f in self.tier_laws().values()]

    def parsed(self):
        """parse_law over every law file: defs, clauses, conj, and `where`: clause -> tier or None."""
        out = {"defs": [], "clauses": [], "conj": {}, "where": {}}
        for (f, text), tier in zip(self.law_files(), [None] + list(self.tier_laws())):
            p = parse_law(law_body(text))
            out["defs"] += [{**d, "tier": tier} for d in p["defs"]]
            out["clauses"] += p["clauses"]
            out["conj"].update(p["conj"])
            out["where"].update({cl: tier for cl in p["clauses"]})
        return out

    def cites(self):
        out = {}
        for _, text in self.law_files():
            for k, v in citations(text).items():
                out.setdefault(k, []).extend(v)
        return out

    # -- spec.ilk
    def spec(self):
        """(program, column, error): the package parsed by ilk, for the mandatory anchors, sizes and tiers."""
        if self._spec is None:
            if not (self.pkg / "spec.ilk").is_file():
                self._spec = (None, None, "no spec.ilk")
            else:
                if self.ilk is None:
                    import ilk as ilkmod
                    self.ilk = ilkmod
                try:
                    prog = self.ilk.parse(self.pkg)
                    col = next((x for x in prog.columns if x.name == self.col), None)
                    self._spec = (prog, col, None if col else f"spec.ilk has no column {self.col}")
                except (SystemExit, Exception) as e:   # noqa: BLE001 - a package that does not parse has no anchors
                    self._spec = (None, None, f"spec.ilk does not parse: {e}")
        return self._spec

    def int_args(self):
        prog, col, err = self.spec()
        return [p.name for p in col.sig if p.kind == "int"] if col else []

    def col_tiers(self):
        """Every tier with a cell for this column (not empty tiers), or None when spec.ilk cannot say."""
        prog, col, err = self.spec()
        if not col:
            return None
        return sorted(t for t in col.impls if prog.tiers.get(t) is not None and prog.tiers[t].kind != "empty")

    # -- anchors
    @property
    def anchors(self):
        if self._anchors is None:
            f = self.file("anchors.toml")
            self._anchors = read_toml(f) if f.is_file() else {}
        return self._anchors

    def own_anchors(self):
        return self.anchors.get("anchor", [])

    def anchor_list(self):
        """The drafter's anchors and the mandatory ones the tool adds."""
        return self.own_anchors() + mandatory_anchors(self)[0]

    def drafter(self):
        return self.anchors.get("drafter", {})

    def checked(self):
        """{id: (rank here, sha256 or '', [failures], [notes])} for every anchor (cached)."""
        if self._checked is None:
            self._checked = {a.get("id"): check_anchor(self, a) for a in self.anchor_list()}
        return self._checked

    def rank(self, aid):
        return self.checked().get(aid, (9,))[0]

    def has_exec_anchor(self):
        """RATIFY.md "No rank 1 or 2?": False when no rank-1 anchor is readable here and no rank-2 anchor but m:spec."""
        return any(r == 1 or (r == 2 and i != "m:spec") for i, (r, *_x) in self.checked().items())

    # -- running things
    def sub(self, cmd):
        return (cmd.replace("{dir}", str(self.dir)).replace("{law}", str(self.law)).replace("{pkg}", str(self.pkg))
                .replace("{python}", sys.executable))

    def lean_ready(self, required=True):
        """Build the IlkLean library once per case -> (lake, env with lake on PATH), or (None, environ) when Lean
        is absent and not `required`. Every package script (xcheck.py, pre.toml, reach.toml and redteam commands)
        runs after this, because their drivers `import IlkLean` and `lake env lean` does not build it: on a lane dir
        with no ilk/lean/.lake build yet, G2/G3 used to fail with "No directory 'IlkLean' or file 'IlkLean.olean'"
        (task-ilk-flaky-tosh)."""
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

    def run_cmd(self, cmd, timeout=900, extra=None):
        env = {**self.lean_ready(required=False)[1], "ILK_PKG": str(self.pkg), "ILK_COL": self.col,
               "ILK_LAW": str(self.law), **(extra or {})}
        return subprocess.run(self.sub(cmd), shell=True, cwd=REPO, env=env, capture_output=True, text=True,
                              timeout=timeout)

    def scopes(self):
        """The scope files G3 runs on: scope.toml, joined with scope-b.toml once G2's draft is here."""
        return [self.file(n) for n in ("scope.toml", "scope-b.toml") if self.have(n)]

    def xcheck(self, lawfile):
        """-> (rc, info dict or None, output) of xcheck.py on a law file, over the joined scopes."""
        r = subprocess.run([sys.executable, str(self.file("xcheck.py")), str(lawfile)] + [str(s) for s in self.scopes()],
                           cwd=REPO, env=self.lean_ready(required=False)[1], capture_output=True, text=True, timeout=1800)
        info = None
        for ln in reversed(r.stdout.strip().splitlines()):
            if ln.startswith("{"):
                try:
                    info = json.loads(ln)
                except ValueError:
                    pass
                break
        return r.returncode, info, (r.stdout + r.stderr).strip()

    def lean(self, tail, law_text=None, name="ratify", tiers=False, ns=None):
        """Run Lean on: prelude, the shared laws, the law in its namespace (with `tiers`: then each tier's cell words
        and laws/<col>.<T>.ilk.lean, as `ilk prove` splices them), `open`, then `tail` (lines).
        -> (rc, output lines of stdout, stderr)."""
        lake, env = self.lean_ready()
        ns = ns or self.ns
        law_text = law_body(self.text if law_text is None else law_text)
        texts = [law_text] + ([law_body(f.read_text()) for f in self.tier_laws().values()] if tiers else [])
        props = [d["name"] for t in texts for d in parse_law(t)["defs"] if d["type"] == "Prop"]
        for n in props:                             # in the driver only, a Prop `def` is an `abbrev`, so `decide` can unfold it
            texts = [re.sub(rf"^def(\s+{re.escape(n)}\b)", r"abbrev\1", t, flags=re.M) for t in texts]
        parts = [prove.PRELUDE.strip()]
        parts += [f.read_text() for f in sorted((self.pkg / "laws").glob("_*" + EXT))]
        parts += [f"namespace {ns}", texts[0], f"end {ns}"]
        if tiers:
            for (tier, _f), t in zip(self.tier_laws().items(), texts[1:]):
                parts += [prove.cell_hook(self.pkg, self.col, tier), f"namespace {ns}", t, f"end {ns}"]
        parts += [f"open {ns}", ""] + list(tail)
        with tempfile.TemporaryDirectory(prefix="ilk-ratify-") as tmp:
            f = Path(tmp) / f"{name}.lean"
            f.write_text("\n".join(parts) + "\n")
            r = subprocess.run([lake, "env", "lean", str(f)], cwd=LEAN_DIR, env=env, capture_output=True, text=True)
        return r.returncode, r.stdout.splitlines(), r.stderr + (r.stdout if r.returncode else "")

    def decide(self, props, law_text=None, tiers=False):
        """Evaluate Lean Props with `decide`. -> ([bool], error text or '')."""
        if not props:
            return [], ""
        rc, out, err = self.lean([f"#eval decide ({p})" for p in props], law_text, tiers=tiers)
        out = bools(out)
        if rc or len(out) != len(props):
            return [], first_error(err or "\n".join(out))
        return [o == "true" for o in out], ""

    def decide_list(self, props, law_text=None, chunk=400):
        """Like decide, for many props: one `#eval` of a list per chunk. -> ([bool], error)."""
        got = []
        for i in range(0, len(props), chunk):
            part = props[i:i + chunk]
            rc, out, err = self.lean(["#eval [" + ", ".join(f"decide ({p})" for p in part) + "]"], law_text)
            lists = re.findall(r"\[[^\[\]]*\]", "\n".join(out))     # Lean wraps a long list over several lines
            if rc or not lists:
                return [], first_error(err or "\n".join(out))
            vals = [x.strip() == "true" for x in lists[-1][1:-1].split(",") if x.strip()]
            if len(vals) != len(part):
                return [], "Lean printed a list of another length"
            got += vals
        return got, ""


# ------------------------------------------------------------------------------------------------- anchors

QUOTE = re.compile(r"“([^”]*)”")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def spec_block(spec_text, line):
    """The column's block of spec.ilk: from its `-- col` line (1-based) to the next column, sentence or EOF."""
    lines = spec_text.splitlines()
    out = [lines[line - 1]]
    for ln in lines[line:]:
        if ln.startswith("-- ") or ln.startswith("== "):
            break
        out.append(ln)
    return "\n".join(out).rstrip() + "\n"


def checklists():
    """{std: (path, data)} of ilk/lean/anchors/*.toml."""
    d = LEAN_DIR / "anchors"
    return {f.stem: (f, tomllib.loads(f.read_text())) for f in sorted(d.glob("*.toml"))} if d.is_dir() else {}


def mandatory_anchors(c):
    """([anchor], [problems]): the anchors RATIFY.md makes mandatory, built from spec.ilk and hooks.py, cached."""
    if getattr(c, "_mandatory", None) is not None:
        return c._mandatory
    prog, col, err = c.spec()
    out, probs = [], []
    if err == "no spec.ilk":                 # a package without a contract (hello, exempt from spec.ilk): nothing to add
        c._mandatory = ([], [])
        return c._mandatory
    if err:
        c._mandatory = ([], [f"the mandatory anchors cannot be added: {err}"])
        return c._mandatory
    spec_file = col.origin[0].spec if col.origin else prog.spec
    block = spec_block(spec_file.read_text(), col.line)
    out.append({"id": "m:spec", "rank": 2, "section": f"{rel(spec_file, c.pkg)} -- col {c.col}", "quote": block,
                "sha256": sha(block), "covers": "the column's signature and text tiers", "mandatory": True})
    home = Path(col.home or prog.path)
    srcs = ([home / "hooks.py"] if (home / "hooks.py").is_file() else []) + c.ilk.hook_files(home, "law_sources")
    for f in srcs:
        r = rel(f, c.pkg)
        out.append({"id": f"m:ref:{r}", "rank": 2, "path": r, "sha256": file_sha(f), "mandatory": True,
                    "covers": "the executable reference and its helpers"})
    drafted = []
    for key, text in (("intent", prog.meta.get("intent", "")), ("in", col.cell("in") or "")):
        for i, q in enumerate(QUOTE.findall(text), 1):
            out.append({"id": f"m:{key}.{i}", "rank": 3, "quote": q, "said": rel(spec_file if key == "in" else prog.spec, c.pkg),
                        "sha256": sha(q), "mandatory": True})
        rest = QUOTE.sub("“…”", text).strip()
        if rest:
            drafted.append(("@intent" if key == "intent" else "\\in") + ": " + " ".join(rest.split()))
    if col.cell("cap"):
        drafted.append("\\cap: " + " ".join(col.cell("cap").split()))
    if drafted:
        q = "\n".join(drafted)
        out.append({"id": "m:drafted", "rank": 4, "drafted": True, "quote": q, "sha256": sha(q), "mandatory": True})
    for i, part in enumerate([p.strip() for p in prog.meta.get("source", "").split("·") if p.strip()], 1):
        word = part.split()[0]
        cands = [Path(word)] if Path(word).is_absolute() else [prog.path / word, prog.root / word]
        f = next((x for x in cands if x.is_file()), None)
        a = {"id": f"m:source.{i}", "rank": 1, "covers": part, "mandatory": True}
        if f is not None:
            a.update(path=rel(f, c.pkg), sha256=file_sha(f))
        else:
            a.update(url=word)
        out.append(a)
    lists = checklists()
    for tier in c.tier_laws():
        hit = [s for s, (f, d) in lists.items() if tier in d.get("tiers", [])]
        if not hit:
            probs.append(f"no ABI checklist lists tier {tier} (ilk/lean/anchors/<std>.toml with tiers = [\"{tier}\"])")
        for s in hit:
            if not any(a["id"] == f"m:abi:{s}" for a in out):
                out.append({"id": f"m:abi:{s}", "rank": 1, "std": s, "sha256": file_sha(lists[s][0]), "mandatory": True,
                            "covers": lists[s][1].get("title", s)})
    c._mandatory = (out, probs)
    return c._mandatory


def git_clean(path):
    """True when `path` is tracked by git and unmodified against HEAD."""
    d = str(Path(path).parent)
    t = subprocess.run(["git", "-C", d, "ls-files", "--error-unmatch", Path(path).name], capture_output=True)
    if t.returncode:
        return False
    return subprocess.run(["git", "-C", d, "diff", "--quiet", "HEAD", "--", Path(path).name], capture_output=True).returncode == 0


def check_anchor(c, a):
    """(rank here, sha256, [failures], [notes]) of one anchor (G1's per-anchor checks)."""
    i, rank = a.get("id"), a.get("rank")
    fails, notes = [], []
    if rank not in (1, 2, 3, 4):
        return 9, "", [f"{i}: rank must be 1-4"], []
    if a.get("assume"):
        if rank != 4 or not a.get("why") or not a.get("bears"):
            fails.append(f"{i}: an assume anchor is rank 4 with `why` and `bears`")
        elif any(c.gate(b) is None for b in a["bears"]):
            fails.append(f"{i}: bears on a gate RATIFY.md does not have")
        return 4, sha(json.dumps(a, sort_keys=True)), fails, notes
    if a.get("drafted"):
        if rank != 4 or not (a.get("quote") or a.get("path")):
            fails.append(f"{i}: a drafted anchor is rank 4 with its `quote`")
        return 4, sha(a.get("quote", "")), fails, notes
    if rank == 3:
        if not (a.get("quote") and a.get("said")):
            return 3, "", [f"{i}: a rank-3 anchor is the user's words: `quote` and `said` (file:line), or a “ ” span"], []
        f, _, line = a["said"].rpartition(":") if not a.get("mandatory") else (a["said"], "", "")
        p = (c.pkg / f).resolve()
        if not p.is_file():
            return 3, "", [f"{i}: said {a['said']}: no such file"], []
        text = p.read_text()
        # a mandatory span comes from ilk's parse of spec.ilk, which joins wrapped lines: compare it by words
        if a["quote"] not in text and not (a.get("mandatory") and norm(a["quote"]) in norm(text)):
            fails.append(f"{i}: the quote does not occur verbatim in {f}")
        if not a.get("mandatory"):
            lines = text.splitlines()
            first = a["quote"].splitlines()[0] if a["quote"].strip() else ""
            if not line.isdigit() or not (0 < int(line) <= len(lines)) or first not in lines[int(line) - 1]:
                fails.append(f"{i}: said {a['said']}: the quote's first line is not on that line")
            elif not (DATE.search(f) or DATE.search(lines[int(line) - 1])):
                fails.append(f"{i}: said {a['said']}: neither the file name nor the line is dated (YYYY-MM-DD)")
            if not git_clean(p):
                fails.append(f"{i}: said {f}: not committed, or changed since the last commit")
        return 3, sha(p.read_bytes()), fails, notes
    if a.get("std"):
        lists = checklists()
        if a["std"] not in lists:
            return 4, "", [f"{i}: no checklist ilk/lean/anchors/{a['std']}.toml"], []
        f, d = lists[a["std"]]
        h = file_sha(f)
        if a.get("sha256") and a["sha256"] != h:
            fails.append(f"{i}: sha256 of checklist {a['std']} differs from anchors.toml")
        au, rv = d.get("author", {}), d.get("review", {})
        if not (rv.get("model") and rv.get("family")):
            fails.append(f"{i}: checklist {a['std']} has no [review] (model, family): not reviewed")
        elif family_of(c.settings, rv["model"]) != rv["family"]:
            fails.append(f"{i}: checklist {a['std']} review family does not match its model (or the model is unlisted)")
        elif rv["family"] == au.get("family"):
            notes.append(f"same-family: checklist {a['std']} was reviewed by its author's family {rv['family']}")
        return 1, h, fails, notes
    if a.get("path"):
        p = (c.pkg / a["path"]).resolve()
        if c.pkg / "laws" in p.parents:
            return rank, "", [f"{i}: an anchor may not point into laws/"], []
        if not p.is_file():
            if rank == 1:
                notes.append(f"{i}: {a['path']} cannot be read on this host: rank 4 here")
                return 4, a.get("sha256", ""), fails, notes
            return rank, "", [f"{i}: {a['path']} does not exist"], []
        h = file_sha(p)
        if a.get("sha256") != h:
            fails.append(f"{i}: sha256 of {a['path']} is {h[:16]}..., anchors.toml says {str(a.get('sha256'))[:16]}...")
        return rank, h, fails, notes
    if a.get("url"):
        if not a.get("mandatory") and not (a.get("rev") and a.get("sha256")):
            fails.append(f"{i}: a url anchor needs rev and sha256")
        notes.append(f"{i}: {a['url']} is not read by this host (url anchors are never fetched): rank 4 here")
        return 4, a.get("sha256", ""), fails, notes
    if a.get("section") and a.get("quote") and a.get("mandatory"):
        return rank, sha(a["quote"]), fails, notes
    return rank, "", [f"{i}: no locator (path, std, url+rev+sha256; rank 3 quote+said; rank 4 drafted or assume)"], []


def procedure_hashes(log, version):
    """{file name: sha256} the last RATIFY-LOG entry of `version` gives (`## vN ...` header, `[NAME](...) sha256:`hex``)."""
    if not log.is_file():
        return {}
    entries = re.findall(r"^## v(\d+)\b[^\n]*\n(.*?)(?=^## v|\Z)", log.read_text(), flags=re.M | re.S)
    body = next((b for v, b in reversed(entries) if int(v) == version), "")
    return dict(re.findall(r"\[([\w.\-]+)\]\([^)]*\)\s*sha256:`([0-9a-f]{64})`", body))


def assumption_only(c):
    """{clause: reason} of the assumption-only clauses (see the module docstring)."""
    law, cites = c.parsed(), c.cites()
    out = {}
    for cl in law["clauses"]:
        got = cites.get(cl, [])
        if got and all(c.rank(x) == 4 for x in got):
            out[cl] = "cites only rank-4 anchors"
    if c.have("reach.toml"):
        for s in c.toml("reach.toml").get("survivor", []):
            if s.get("clause"):
                out.setdefault(s["clause"], "reference-only (G3c survivor " + str(s.get("id")) + ")")
    for cl in only_in_a(c):
        out.setdefault(cl, "a pre conjunct draft B does not have")
    return out


def norm(t):
    return " ".join(t.split())


def only_in_a(c):
    """The `pre` conjuncts of A whose normalized text draft B's `pre`/`pre_<T>` does not have (empty without B)."""
    if not c.have("draft-b.ilk.lean"):
        return []
    a, b = c.parsed()["conj"], parse_law(c.body("draft-b.ilk.lean"))["conj"]
    out = []
    for pred, parts in a.items():
        theirs = {norm(x) for x in b.get(pred, [])}
        out += [f"{pred}.{i + 1}" for i, x in enumerate(parts) if norm(x) not in theirs]
    return out


# ------------------------------------------------------------------------------------------------- manifest

def anchor_hashes(c):
    """{id: sha256} as G1 verifies them: a file's bytes, else the declared hash. Used by the manifest and by prove."""
    return {i: v[1] for i, v in c.checked().items() if i}


def unread_anchors(lines):
    """The anchors of manifest_lines with no hash: files the host that wrote the lines could not read."""
    return sorted(k for k, ln in lines.items() if k.startswith("anchor:") and ln == f"  {k}")


def as_read_by(lines, unread):
    """`lines` as the host that could not read the anchors `unread` would have written them."""
    return {k: (f"  {k}" if k in unread else ln) for k, ln in lines.items()}


def manifest_lines(c):
    """The MANIFEST of the law and its artifacts, as {path: line}, in the `sha256sum` format (package-relative paths;
    anchors as `anchor:<id>`, the procedure files as `procedure:<name>`)."""
    pkg = c.pkg
    rows = {}
    for f, _t in c.law_files():
        rows[str(f.relative_to(pkg))] = sha(law_body(f.read_bytes()))
    for f in sorted((pkg / "laws").glob("_*" + EXT)):
        rows[str(f.relative_to(pkg))] = sha(f.read_bytes())
    if c.dir.is_dir():
        for f in sorted(c.dir.rglob("*")):
            if f.is_file() and f.name != "MANIFEST" and "__pycache__" not in f.parts and f.suffix != ".pyc":
                rows[str(f.relative_to(pkg))] = sha(f.read_bytes())
    for i, h in anchor_hashes(c).items():
        rows[f"anchor:{i}"] = h
    for f in (c.procedure, c.settings_path):
        rows[f"procedure:{f.name}"] = sha(f.read_bytes())
    return {k: f"{rows[k]}  {k}" for k in sorted(rows)}


def manifest_text(c, unread=()):
    return "\n".join(as_read_by(manifest_lines(c), unread).values()) + "\n"


def evidence(c):
    return sha(manifest_text(c))


def ledger_key(c):
    return f"{c.name}:{c.col}/law@ratify"


def read_ledger(pkg):
    f = Path(pkg).parent / "ledger.json"
    return json.loads(f.read_text()) if f.is_file() else {"cells": {}, "history": []}


import labels  # noqa: E402
LADDER = labels.law_ladder()   # ilk/labels.toml: the one source of the rungs


def law_label(pkg, col, settings=None, gates=None, procedure=None, settings_path=None):
    """(label, note) for the law of `col`: the highest label its evidence earns now, and what is missing.
      ratified vN   the status line, MANIFEST, current inputs and a passing ledger record agree (an older N, or
                    procedure files changed since, also says `(current vM)`)
      cross-checked a ledger record for exactly the current inputs shows G1 and G3 passed (provenance holds and
                    the Lean reference agrees with rank 2); the note lists the gates not yet passed
      draft         anything else (no run yet, or inputs changed since the last run: the note says which)"""
    settings = settings or load_settings()
    pkg = Path(pkg)
    c = Ctx(pkg, col, settings, gates or gate_table(procedure), None, procedure, settings_path)
    ids = [g["id"] for g in c.gates]
    rec = read_ledger(pkg).get("cells", {}).get(ledger_key(c))
    first = c.law.read_text().partition("\n")[0]
    cur = manifest_lines(c)
    why = ""
    m = STATUS_RE.match(first)
    if m:
        mf = c.file("MANIFEST")
        stored = mf.read_text() if mf.is_file() else None
        old = {ln.split("  ", 1)[1]: ln for ln in stored.splitlines() if "  " in ln} if stored else None
        cur = as_read_by(cur, unread_anchors(old or {}))
        changed = sorted({k for k in set(old or {}) | set(cur) if (old or {}).get(k) != cur.get(k)})
        proc = [k for k in changed if k.startswith("procedure:")]
        changed = [k for k in changed if not k.startswith("procedure:")]
        if old is None:
            why = "MANIFEST missing"
        elif changed:
            why = "changed since ratification: " + ", ".join(changed[:4]) + (" ..." if len(changed) > 4 else "")
        elif sha(stored)[:16] != m.group(3):
            why = "status line evidence does not match the MANIFEST"
        elif not rec or rec.get("status") != "pass" or not str(rec.get("evidence", "")).startswith(m.group(3)):
            why = "no passing ledger record with this evidence"
        else:
            now = settings["version"]
            ver = int(m.group(1))
            return f"ratified v{ver}", ("" if ver == now and not proc else f"(current v{now})")
    elif first.startswith("-- status: RATIFIED"):
        why = "old status form: run ilk ratify"
    if rec and rec.get("inputs") == sha(manifest_text(c, rec.get("unread", ()))):
        gates = rec.get("gates", {})
        done = {g for g, v in gates.items() if v.get("status") == "pass"}
        missing = [g + ("" if gates.get(g, {}).get("status", "missing") == "missing" else f" ({gates[g]['status']})")
                   for g in ids if g not in done]
        label = "cross-checked" if {"G1", "G3"} <= done else "draft"
        return label, why or ("missing " + ", ".join(missing) if missing else "")
    return "draft", why or ("inputs changed since the last ilk ratify run" if rec else "ilk ratify has not run")


# ------------------------------------------------------------------------------------------------- generated inputs

def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n\s*\n|\n(?=\S+:)", text or "") if s.strip()]


def sentences(c):
    """[(id, kind, anchor, text)]: the rank-3 quotes, the drafted prose and the cited standards' checklist items, one
    numbered sentence each, marked with their kind (intent, drafted, standard) for G6's judge."""
    out = []
    lists = checklists()

    def add(kind, aid, text):
        out.append((f"s{len(out) + 1}", kind, aid, text))
    for a in c.anchor_list():
        r = c.rank(a.get("id"))
        if a.get("rank") == 3 and r == 3:
            for s in split_sentences(a.get("quote", "")):
                add("intent", a["id"], s)
        elif a.get("drafted"):
            for s in split_sentences(a.get("quote", "")):
                add("drafted", a["id"], s)
        elif a.get("std") in lists:
            for it in lists[a["std"]][1].get("item", []):
                add("standard", f"{a['id']}#{it.get('n')}", it.get("text", ""))
    return out


def signature_skeleton(c):
    """Names and argument types of the column, and the tiers whose machine models the law names."""
    prog, col, err = c.spec()
    if err:
        return f"({err}: no signature)"
    parts = [f"{p.kind} {p.name}" + (f": {p.dtype}" if p.kind not in ("int", "ptr") else "")
             + ("[" + ", ".join(p.dims) + "]" if p.dims else "") for p in col.sig]
    lines = [f"column {col.name}({'; '.join(parts)})" + (f" -> {col.ret}" if col.ret else "")]
    tl = c.tier_laws()
    if tl:
        import a64cell
        lines.append("machine models (law_<T> binds the arguments to a run of the cell): " + ", ".join(
            f"{t}: IlkLean.A64.Cell.{a64cell.cell_name(c.pkg, c.col, t)}" for t in tl))
    return "\n".join(lines)


def make_brief(c):
    """brief.md: the rank 1-3 anchors (locator, covers, quote), the drafted prose marked as drafted, and the signature
    with the machine models' names. No assumption list, no helper names, nothing from laws/ (G1 refuses an anchor
    there), so no draft reaches it."""
    out = [f"# Brief for {c.name}:{c.col}", "", "Write the formal law from this alone.", "", "## Anchors (rank 1-3)"]
    for a in c.anchor_list():
        r = c.rank(a.get("id"))
        if r not in (1, 2, 3):
            continue
        loc = a.get("path") or a.get("std") or a.get("section") or a.get("said") or ""
        out.append(f"- {a['id']} (rank {r}): {loc}" + (f" @ {a['rev']}" if a.get("rev") else "")
                   + (f" -- covers: {a['covers']}" if a.get("covers") else ""))
        if a.get("quote"):
            out.append("  > " + a["quote"].rstrip().replace("\n", "\n  > "))
    drafted = [a for a in c.anchor_list() if a.get("drafted")]
    if drafted:
        out += ["", "## Drafted prose (rank 4: agent-written; it explains and never settles)"]
        for a in drafted:
            out.append(f"- {a['id']}:")
            out.append("  > " + a.get("quote", "").rstrip().replace("\n", "\n  > "))
    out += ["", "## Interface", "", signature_skeleton(c)]
    return "\n".join(out) + "\n"


def stripped_law(c):
    return "".join(f"-- {f.name}\n" + strip_comments(law_body(t)) for f, t in c.law_files())


def attacks_md(c):
    b = c.settings["budgets"]
    out = [f"# Red team of {c.name}:{c.col}", "",
           f"Budget: {b['redteam_minutes']} minutes; at least {b['redteam_attacks_min']} replayable attacks.",
           "Record one attack per class (or `na` with the reason):", ""]
    out += [f"- `{k}`: {v}" for k, v in c.settings.get("attacks", {}).items()]
    return "\n".join(out) + "\n"


def generate(c):
    """brief.md and each agent role's input folder (inputs/<role>/)."""
    c.dir.mkdir(parents=True, exist_ok=True)
    brief = make_brief(c)
    sent = "".join(f"{i}. [{k} {a}] {s}\n" for i, k, a, s in sentences(c))
    files = {"brief.md": brief, "inputs/G2/brief.md": brief, "inputs/G6-back/law.ilk.lean": stripped_law(c),
             "inputs/G6-judge/sentences.md": sent, "inputs/G7/brief.md": brief,
             "inputs/G7/law.ilk.lean": "".join(f"-- {f.name}\n" + law_body(t) for f, t in c.law_files()),
             "inputs/G7/attacks.md": attacks_md(c)}
    if c.have("back.md"):
        files["inputs/G6-judge/back.md"] = c.body("back.md")
    for name, text in files.items():
        p = c.file(name)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)


# ------------------------------------------------------------------------------------------------- the gates

ROLES = {"draft-b.ilk.lean": "draft B", "back.md": "back-translator", "judge.toml": "judge",
         "judge-2.toml": "second judge", "redteam.toml": "red team"}
ROLE_GATE = {"draft B": "G2", "back-translator": "G6", "judge": "G6", "second judge": "G6", "red team": "G7"}


def missing_artifacts(c, gid):
    """The artifact names (or globs) of gate `gid` with no file here; judge-2.toml joins G6 when there is no rank 1-2."""
    g = c.gate(gid)
    want = list(g["artifacts"]) if g else []
    if gid == "G6" and not c.has_exec_anchor():
        want.append("judge-2.toml")
    return [a for a in want if not any(p.is_file() for p in c.dir.glob(a))]


def check_artifacts(c):
    """-> {gate id: Verdict} for the gates whose artifacts are all present: front matter on each top-level file of an
    (A) gate, and the separation of roles (each family differs from A, the judge's from the back-translator's, the second
    judge's from both and from the first: otherwise `same-family`; sessions all differ: otherwise refused). A gate
    whose artifacts are missing gets no entry here. The drafter's own record is checked under G1."""
    out = {g["id"]: Verdict(True) for g in c.gates if not missing_artifacts(c, g["id"])}
    brief = sha(c.file("brief.md").read_bytes()) if c.have("brief.md") else ""
    fronts = {}
    for g in c.gates:
        if g["id"] not in out or g["kind"] != "A":
            continue
        v = out[g["id"]]
        names = list(g["artifacts"]) + (["judge-2.toml"] if g["id"] == "G6" and not c.has_exec_anchor() else [])
        for a in names:
            for p in sorted(c.dir.glob(a)):
                if not p.is_file() or p.parent != c.dir:
                    continue
                fm = split_front(p.read_text())[0]
                if fm is None:
                    v.fail(f"{p.name} has no front matter (+++ TOML +++)")
                    continue
                miss = [k for k in FRONT_KEYS if not str(fm.get(k, "")).strip()]
                if miss:
                    v.fail(f"{p.name} front matter lacks {', '.join(miss)}")
                    continue
                fam = family_of(c.settings, fm["model"])
                if fam is None:
                    v.fail(f"{p.name}: model {fm['model']} is not listed in ratify.toml [families]")
                elif fam != fm["family"]:
                    v.fail(f"{p.name} says family {fm['family']} but model {fm['model']} is {fam}")
                if fm["brief"] != brief:
                    v.fail(f"{p.name} was written from another brief (hash differs)")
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
                    v = out.get(ROLE_GATE.get(r, ""))
                    if v is not None:
                        v.fail(f"{r1} and {r2} share session {sess[r1]}")
    return out


def g1(c):
    """Provenance."""
    v = Verdict(True)
    if not c.have("anchors.toml"):
        return Verdict(False, ["anchors.toml missing"])
    a = c.drafter()
    if not (a.get("family") and a.get("session") and a.get("model")):
        v.fail("anchors.toml [drafter] needs model, family and session")
    elif family_of(c.settings, a["model"]) is None:
        v.fail(f"drafter A: model {a['model']} is not listed in ratify.toml [families]")
    elif family_of(c.settings, a["model"]) != a["family"]:
        v.fail(f"drafter A says family {a['family']} but model {a['model']} is {family_of(c.settings, a['model'])}")
    # the procedure itself
    want = procedure_hashes(c.procedure.parent / "RATIFY-LOG.md", c.settings["version"])
    for f in (c.procedure, c.settings_path):
        if want.get(f.name) != sha(f.read_bytes()):
            v.fail(f"{f.name} does not match the hash RATIFY-LOG.md gives for v{c.settings['version']} "
                   f"({'none given' if f.name not in want else want[f.name][:16] + '...'}): every change needs an entry")
    # anchors
    mand, probs = mandatory_anchors(c)
    for p in probs:
        v.fail(p)
    if c.spec()[2] == "no spec.ilk":
        v.notes.append("no spec.ilk: no mandatory anchors (no contract to cite)")
    ids = {}
    mids = {m["id"] for m in mand}
    for an in c.own_anchors():
        i = an.get("id")
        if not i or i in ids:
            v.fail(f"anchor id missing or repeated: {i!r}")
        elif i in mids or str(i).startswith("m:"):
            v.fail(f"anchor {i}: ids starting m: are the tool's mandatory anchors")
        ids[i] = an
    for an in mand:
        ids[an["id"]] = an
    same = []
    for i, (r, h, fails, notes) in c.checked().items():
        for f in fails:
            v.fail(f)
        for n in notes:
            (same if n.startswith("same-family") else v.notes).append(n)
    # clauses and citations
    law, cites = c.parsed(), c.cites()
    for name in cites:
        if name not in law["clauses"]:
            v.fail(f"--@ line names {name}, which is not a clause of the law")
    for cl in law["clauses"]:
        got = cites.get(cl)
        if not got:
            v.fail(f"clause {cl} has no `--@ {cl}: <anchor>` line")
            continue
        unknown = [x for x in got if x not in ids]
        if unknown:
            v.fail(f"clause {cl} cites unknown anchors {', '.join(unknown)}")
        for x in got:
            t = ids.get(x, {}).get("tier")
            if t and not (cl.startswith(f"pre_{t}.") or cl == f"law_{t}"):
                v.fail(f"clause {cl} cites tier anchor {x}, allowed only in pre_{t} and law_{t}")
    for cl, why in assumption_only(c).items():
        if cl not in law["clauses"]:
            v.fail(f"{cl} ({why}) is not a clause of the law")
            continue
        bears = {b for x in cites.get(cl, []) if x in ids for b in ids[x].get("bears", [])} - {"G1"}
        for gid in sorted(bears):
            if missing_artifacts(c, gid):
                v.notes.append(f"assumption-only clause {cl} bears on {gid}, whose artifacts are not here yet")
                continue
            texts = [p.read_text() for p in c.artifact_files(gid) if p.suffix in (".toml", ".md", ".lean")]
            if not any(re.search(rf"(?<![\w.]){re.escape(cl)}(?![\w])", t) for t in texts):
                v.fail(f"assumption-only clause {cl} is not in the artifacts of {gid}")
    if not c.has_exec_anchor():                    # no rank 1 or 2: closed example laws
        exs = [d["name"] for d in law["defs"] if re.fullmatch(r"ex_\d+", d["name"])]
        if not exs:
            v.fail("no rank 1 or 2 anchor and no ex_<n> closed laws from the rank-3 and drafted examples")
        for e in exs:
            if not any(c.rank(x) == 3 or ids.get(x, {}).get("drafted") for x in cites.get(e, [])):
                v.fail(f"{e} does not cite a rank-3 quote or drafted prose")
        if exs and v.ok:
            res, err = c.decide(exs)
            if err:
                v.fail("evaluating the ex_ laws failed: " + err)
            for e, r in zip(exs, res):
                if not r:
                    v.fail(f"{e} evaluates false")
    if v.ok and same:
        v.notes += same
        v.status = "same-family"
    return v


def scope_sets(c):
    """(sets, domain, exempt) of the joined scope files (a set of one name is the union of its values)."""
    sets, dom, exempt = {}, {}, {}
    for f in c.scopes():
        t = read_toml(f)
        for k, x in t.get("sets", {}).items():
            sets.setdefault(k, set()).update(x)
        dom.update(t.get("domain", {}))
        exempt.update(t.get("exempt", {}))
    return sets, dom, exempt


def pre_points(c, sc_sets):
    """The scope points for `pre`: [args text], the cross product of the sets its binders map to, or an error."""
    law = c.parsed()
    d = next((x for x in law["defs"] if x["name"] == "pre" and x["tier"] is None), None)
    if d is None:
        return None, "the law defines no `pre`"
    names = binder_names(d["binders"])
    pmap = {}
    for f in c.scopes():
        pmap.update(read_toml(f).get("pre", {}))
    vals = []
    for n in names:
        s = sc_sets.get(pmap.get(n, n))
        if not s:
            return None, f"no scope set for pre's argument {n} ([pre] {n} = \"<set>\", or a set named {n})"
        vals.append(sorted(s))
    total = 1
    for x in vals:
        total *= len(x)
    if total > 20000:
        return None, f"pre's scope has {total} points (more than 20000): split the sets"
    import itertools
    return [" ".join(str(x) for x in p) for p in itertools.product(*vals)], ""


def binder_names(binders):
    out = []
    for m in re.finditer(r"[({\[]\s*([^:(){}\[\]]+?)\s*:", binders):
        out += m.group(1).split()
    return out


def g2(c):
    """Independent draft: B's definitions against rank 2 over both scopes, and B's `pre` against A's."""
    v = Verdict(True)
    blocked = history_block(c, "G2")
    if blocked:
        return Verdict(False, [blocked])
    b_text = c.body("draft-b.ilk.lean")
    if law_body(b_text).strip() == law_body(c.text).strip():
        v.fail("draft B is a copy of draft A")
    law_a, law_b = parse_law(law_body(c.text)), parse_law(b_text)
    names_b = {d["name"] for d in law_b["defs"]}
    equiv = {d.get("name"): d for d in c.toml("equiv.toml").get("def", [])}
    for d in law_a["defs"]:
        if d["type"] == "Prop" or re.fullmatch(r"pre(_\w+)?", d["name"]):
            continue
        e = equiv.get(d["name"])
        if not e:
            v.fail(f"equiv.toml has no entry for executable definition {d['name']}")
            continue
        if d["name"] not in names_b:
            v.fail(f"draft B does not define {d['name']}")
        if e.get("method") == "proof":
            v.fail(f"{d['name']}: method proof is not admitted (no tactics in subset.toml); use scope")
        elif e.get("method") != "scope":
            v.fail(f"{d['name']}: method must be scope")
        if e.get("distinguishing") and not e.get("settled_by"):
            v.fail(f"{d['name']}: distinguishing inputs without the anchor that settled them")
        if e.get("settled_by") and c.rank(e["settled_by"]) > 2:
            v.fail(f"{d['name']}: settled_by must be a rank 1-2 anchor")
    if "pre" not in names_b:
        v.fail("draft B defines no `pre` (B writes its own precondition)")
    if not v.ok:
        return v
    with tempfile.TemporaryDirectory(prefix="ilk-ratify-b-") as tmp:
        b = Path(tmp) / "draft-b.ilk.lean"
        b.write_text(b_text)
        rc, info, out = c.xcheck(b)
    if rc != 0:
        v.fail(f"draft B disagrees with rank 2 over both scopes (xcheck exit {rc}): {out.splitlines()[-1] if out else ''}",
               blocking=rc == 1)
    else:
        v.notes.append(f"draft B equals rank 2 on both scopes ({info and info.get('cases')} cases)")
    pts, err = pre_points(c, scope_sets(c)[0])
    if err:
        v.fail("pre comparison: " + err)
        return history_write(c, "G2", v)
    ra, ea = c.decide_list([f"pre {p}" for p in pts])
    rb, eb = c.decide_list([f"pre {p}" for p in pts], law_text=b_text)
    if ea or eb:
        v.fail("evaluating pre of A and B failed: " + (ea or eb))
        return history_write(c, "G2", v)
    stricter = [p for p, x, y in zip(pts, ra, rb) if y and not x]   # A refuses what B allows
    weaker = [p for p, x, y in zip(pts, ra, rb) if x and not y]
    if stricter and not only_in_a(c):
        v.fail(f"pre of A refuses {len(stricter)} scope points B allows (e.g. pre {stricter[0]}) though every conjunct "
               f"of A is also B's: the definitions differ", blocking=True)
    elif stricter:
        v.notes.append(f"pre of A refuses {len(stricter)} points B allows (e.g. pre {stricter[0]}); conjuncts only A has "
                       f"are assumption-only: {', '.join(only_in_a(c))}")
    if weaker:
        v.notes.append(f"pre of A allows {len(weaker)} points B refuses (e.g. pre {weaker[0]}): A keeps the weaker pre")
    if not stricter and not weaker:
        v.notes.append(f"pre of A and B agree on {len(pts)} scope points")
    return history_write(c, "G2", v)


def current_record(c, key, rec):
    """(True | False | None, note): is rank 2's ledger record `key` at the current hash of its cell? None when this
    host cannot tell (another platform, a toolchain not pinned in the ledger)."""
    prog, col, err = c.spec()
    sp = labels.split_key(key)
    if err or not sp:
        return None, err or f"{key} is not a cell key"
    if sp[3] != c.ilk.os_arch():
        return None, f"{key} was recorded on another platform"
    target = next((x for x in prog.columns if x.name == sp[1]), None)
    if target is None or sp[2] not in target.impls:
        return False, f"{key}: no such cell in {prog.name}"
    h = labels._current_hash(c.ilk, prog, target, sp[2], rec, read_ledger(c.pkg))
    if h is None:
        return None, f"{key}: its hash cannot be recomputed here"
    if h != rec.get("hash"):
        return False, f"{key}: stale (the files changed)"
    gaps = c.ilk.version_gaps(rec, c.ilk.needed_versions(target))     # a check that was added or changed since (ilk.py, "Checks")
    return not gaps, f"{key}: " + ("at its current hash" if not gaps else "stale (" + ", ".join(f"check {n} {w}" for n, w in gaps.items()) + ")")


def g3(c):
    """Executable agreement: (a) xcheck on the joined scopes with literal margins and size separation, (b) rank 2's
    golden records at their current hash, (c) reach."""
    v = Verdict(True)
    sets, dom, exempt = scope_sets(c)
    m = c.settings["budgets"]["scope_literal_margin"]
    for lit in literals(law_body(c.text)):
        if str(lit) in exempt:
            continue
        for name, s in sets.items():
            lo, hi = dom.get(name, [0, None])
            need = {x for x in range(lit - m, lit + m + 1) if x >= lo and (hi is None or x <= hi)}
            if need and need <= s:
                break
        else:
            v.fail(f"literal {lit}: no scope set holds {lit - m}..{lit + m} inside its domain (or exempt it with a reason)")
    sizes = {}
    for f in c.scopes():
        sizes.update(read_toml(f).get("sizes", {}))
    for n in c.int_args():
        if n not in sizes:
            v.fail(f"scope.toml [sizes] does not name size argument {n}")
    names = sorted(sizes)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            sa, sb = sets.get(sizes[a], set()), sets.get(sizes[b], set())
            if f"{a}={b}" in exempt or f"{b}={a}" in exempt:
                continue
            if not any(x != y for x in sa for y in sb):
                v.fail(f"sizes {a} and {b} are never set apart in the scope (or exempt \"{a}={b}\" with the reason "
                       f"pre forces it)")
    keys = []
    for f in c.scopes():
        keys += [k for k in read_toml(f).get("rank2", {}).get("ledger", []) or [] if k not in keys]
    if not keys:
        v.fail("scope.toml [rank2] ledger names no golden record")
    verified = 0
    led = read_ledger(c.pkg).get("cells", {})
    for key in keys:
        rec = led.get(key)
        if not rec or rec.get("status") != "pass":
            v.fail(f"rank-2 record {key} is not a passing ledger record")
            continue
        if "golden" not in labels.record_kinds(rec):
            v.fail(f"rank-2 record {key} ran no golden evidence")
            continue
        ok, note = current_record(c, key, rec)
        if ok is False:
            v.fail(f"rank-2 record {note}")
        else:
            verified += bool(ok)
            v.notes.append(note)
    if keys and not verified:
        v.fail("no rank-2 golden record is verified at its current hash on this host")
    rc, info, out = c.xcheck(c.law)
    if rc != 0:
        v.fail(f"xcheck.py: Lean reference and rank 2 disagree or broke (exit {rc}): {out.splitlines()[-1] if out else ''}")
    elif not info or not info.get("cases"):
        v.fail("xcheck.py printed no JSON line with a positive `cases`")
    else:
        v.notes.append(f"xcheck: {info.get('cases')} cases equal to rank 2 on {len(c.scopes())} scope file(s)")
    reach(c, v)
    return v


# -- G3(c) reach: mutants of rank 2's own source

PY_SWAP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq}


BITOPS = (ast.BitAnd, ast.BitOr)


def module_constants(tree):
    """{name: its value node} of the module-level assignments; `A, B = 1, 2` gives each name its own element."""
    out = {}
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
        for t in targets:
            if isinstance(t, ast.Name) and node.value is not None:
                out[t.id] = node.value
            elif isinstance(t, (ast.Tuple, ast.List)):
                each = isinstance(node.value, (ast.Tuple, ast.List)) and len(node.value.elts) == len(t.elts)
                out.update({x.id: node.value.elts[i] if each else node.value for i, x in enumerate(t.elts)
                            if isinstance(x, ast.Name)})
    return out


def py_chosen(tree, functions):
    """(functions not found, names of the module constants read, ids of the nodes to mutate) for [[source]] functions:
    each function of that name at any depth, and the module constants it reads, through other constants too."""
    roots = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name in functions]
    consts, read, todo = module_constants(tree), [], list(roots)
    inside = set()
    while todo:
        for n in ast.walk(todo.pop()):
            inside.add(id(n))
            if isinstance(n, ast.Name) and n.id in consts and n.id not in read:
                read.append(n.id)
                todo.append(consts[n.id])
    return sorted(set(functions) - {n.name for n in roots}), sorted(read), inside


def py_sites(tree, functions=None):
    """[(node index in ast.walk order, kind, lineno, col)] of the mutation sites, only those `functions` chooses
    (py_chosen) when given."""
    inside = py_chosen(tree, functions)[2] if functions else None
    out = []
    for k, n in enumerate(ast.walk(tree)):
        if inside is not None and id(n) not in inside:
            continue
        pos = (getattr(n, "lineno", 0), getattr(n, "col_offset", 0))
        if isinstance(n, ast.Compare):
            out += [(k, f"cmp{j}", *pos) for j, op in enumerate(n.ops) if type(op) in PY_SWAP]
        elif isinstance(n, ast.BoolOp):
            out.append((k, "andor", *pos))
            out += [(k, f"drop{j}", *pos) for j in range(len(n.values))]
        elif isinstance(n, ast.BinOp) and isinstance(n.op, BITOPS):       # a | b | c nests: drop one operand, not a chain
            out.append((k, "bitandor", *pos))
            out += [(k, f"bitdrop{j}", *pos) for j, x in enumerate((n.left, n.right))
                    if not (isinstance(x, ast.BinOp) and type(x.op) is type(n.op))]
        elif isinstance(n, ast.Constant) and type(n.value) is int:
            out += [(k, "inc", *pos), (k, "dec", *pos)]
        elif isinstance(n, ast.IfExp) or (isinstance(n, ast.If) and n.orelse):
            out.append((k, "swap", *pos))
    return out


def py_mutant(src, k, kind):
    tree = ast.parse(src)
    n = list(ast.walk(tree))[k]
    if kind.startswith("cmp"):
        j = int(kind[3:])
        n.ops[j] = PY_SWAP[type(n.ops[j])]()
    elif kind == "andor":
        n.op = ast.Or() if isinstance(n.op, ast.And) else ast.And()
    elif kind == "bitandor":
        n.op = ast.BitOr() if isinstance(n.op, ast.BitAnd) else ast.BitAnd()
    elif kind.startswith("bitdrop"):
        n.left = n.right = n.right if kind == "bitdrop0" else n.left      # x | x is x: the other operand is dropped
    elif kind.startswith("drop"):
        j = int(kind[4:])
        rest = n.values[:j] + n.values[j + 1:]
        n.values = rest * 2 if len(rest) == 1 else rest     # `x and x` is x: the operand is dropped
    elif kind == "inc":
        n.value += 1
    elif kind == "dec":
        n.value -= 1
    elif kind == "swap":
        n.body, n.orelse = n.orelse, n.body
    return ast.unparse(ast.fix_missing_locations(tree)) + "\n"


def reach_ids(aid, sites):
    """[(mutant id, node index, kind)]: the id is `<anchor>:<line>:<col>:<kind>`. Nested operators start at one column
    (`a & b & c`), so a repeated id gets `~2`, `~3`... outermost first: one entry of reach.toml names one mutant."""
    seen, out = {}, []
    for k, kind, line, col in sites:
        mid = f"{aid}:{line}:{col}:{kind}"
        seen[mid] = seen.get(mid, 0) + 1
        out.append((mid + (f"~{seen[mid]}" if seen[mid] > 1 else ""), k, kind))
    return out


def reach(c, v):
    """G3(c): every mutant of rank 2's own source runs rank 2's golden check; survivors name their clause."""
    rt = c.toml("reach.toml")
    cmd = rt.get("command")
    if not cmd:
        v.fail("reach.toml has no `command` (rank 2's golden check)")
        return
    chosen = {s.get("anchor"): s.get("functions") for s in rt.get("source", [])}
    srcs = []
    for a in c.anchor_list():
        if c.rank(a.get("id")) != 2 or not str(a.get("path", "")).endswith(".py"):
            continue
        if a["id"] not in chosen if chosen else Path(a["path"]).name == "hooks.py":
            continue
        srcs.append((a["id"], (c.pkg / a["path"]).resolve(), chosen.get(a["id"])))
    said, wrong = [], []
    for aid, path, funcs in srcs:
        lost, consts, _ = py_chosen(ast.parse(path.read_text()), funcs or [])
        if lost:
            wrong.append(f"reach: {aid} has no function {', '.join(lost)} (reach.toml [[source]] functions)")
        said.append(f"{aid} {', '.join(funcs or ['(all)'])}" + (f" with {', '.join(consts)}" if consts else ""))
    for k in sorted(set(map(str, chosen)) - {a for a, *_x in srcs}):
        wrong.append(f"reach: reach.toml [[source]] anchor {k} is not a rank-2 .py anchor")
    for w in wrong:
        v.fail(w)
    if wrong:
        return
    if chosen:
        v.notes.append("reach mutates only what reach.toml [[source]] chose: " + "; ".join(said))
    if not srcs:
        v.fail("reach: no rank-2 .py source to mutate (anchor the reference's sources)")
        return
    t0 = time.monotonic()
    base = c.run_cmd(cmd)
    if base.returncode != 0:
        v.fail(f"reach: rank 2's golden check fails on the unmutated sources (exit {base.returncode})")
        return
    jobs = []
    for aid, path, funcs in srcs:
        src = path.read_text()
        for mid, k, kind in reach_ids(aid, py_sites(ast.parse(src), funcs)):
            jobs.append((mid, aid, path, src, k, kind))

    def one(job):
        mid, aid, path, src, k, kind = job
        try:
            text = py_mutant(src, k, kind)
        except Exception:   # noqa: BLE001 - a mutant that cannot be written is not run
            return mid, None
        with tempfile.TemporaryDirectory(prefix="ilk-reach-") as tmp:
            f = Path(tmp) / path.name
            f.write_text(text)
            r = c.run_cmd(cmd, extra={"ILK_REACH_SOURCE": str(f), "ILK_REACH_ANCHOR": str(path)})
        return mid, r.returncode

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(one, jobs))
    killed = sum(1 for _, rc in res if rc == 1)
    broken = sum(1 for _, rc in res if rc not in (0, 1))
    surv = [mid for mid, rc in res if rc == 0]
    listed = {s.get("id"): s for s in rt.get("survivor", [])}
    law, cites = c.parsed(), c.cites()
    for mid in surv:
        s = listed.get(mid)
        if not s or not s.get("clause"):
            v.fail(f"reach: mutant {mid} survives rank 2's golden check; reach.toml must name the clause that states it "
                   f"(it becomes reference-only)")
            continue
        cl = s["clause"]
        if cl not in law["clauses"]:
            v.fail(f"reach: survivor {mid} names {cl}, which is not a clause")
        elif not any(c.checked().get(x) and next((a for a in c.anchor_list() if a.get("id") == x), {}).get("assume")
                     for x in cites.get(cl, [])):
            v.fail(f"reach: {cl} is reference-only (survivor {mid}) and must also cite an assume anchor")
    stale = sorted(set(listed) - set(surv))
    if stale:
        v.notes.append(f"reach: reach.toml lists {len(stale)} survivor(s) that no longer survive: {', '.join(stale[:3])}")
    v.notes.append(f"reach: {len(jobs)} rank-2 mutants, {killed} killed by the golden check, {len(surv)} survived, "
                   f"{broken} broke the check; {time.monotonic() - t0:.0f}s, 4 at a time")


def g4(c):
    """Preconditions are real: witnesses, every real call (both ends of each size), necessity of each
    assumption-only conjunct."""
    v = Verdict(True)
    pre = c.toml("pre.toml")
    law = c.parsed()
    preds = {d["name"]: d for d in law["defs"] if re.fullmatch(r"pre(_\w+)?", d["name"])}
    if "pre" not in preds:
        return Verdict(False, ["the law defines no `pre`"])
    tiers = any(d["tier"] for d in preds.values())
    wit = pre.get("witness", [])
    for p in preds:
        if not any(w.get("pred", "pre") == p for w in wit):
            v.fail(f"no witness for {p}")
    res, err = c.decide([f"{w.get('pred', 'pre')} {w['args']}" for w in wit], tiers=tiers)
    if err:
        v.fail("evaluating the witnesses failed: " + err)
    for w, r in zip(wit, res):
        if not r:
            v.fail(f"witness {w.get('pred', 'pre')} {w['args'][:60]} does not satisfy the precondition")
    cap = pre.get("capture", {})
    if not cap.get("command"):
        v.fail("pre.toml [capture] command is missing (real calls)")
    else:
        ends = cap.get("ends", {})
        for n in c.int_args():
            if n not in ends:
                v.fail(f"pre.toml [capture] ends has no [lo, hi] for size {n}")
        r = c.run_cmd(cap["command"])
        calls = []
        for ln in r.stdout.splitlines():
            try:
                o = json.loads(ln)
                calls.append((o.get("pred", "pre"), o["args"], o.get("sizes", {})))
            except (ValueError, KeyError, AttributeError):
                pass
        if r.returncode or not calls:
            v.fail(f"capture command gave exit {r.returncode} and {len(calls)} calls")
        else:
            for n, (lo, hi) in ends.items():
                for end in (lo, hi):
                    if not any(sz.get(n) == end for _p, _a, sz in calls):
                        v.fail(f"no real call captured with {n} = {end} (each end of every size the driver accepts)")
            res, err = c.decide([f"{p} {a}" for p, a, _s in calls], tiers=tiers)
            if err:
                v.fail("evaluating the real calls failed: " + err)
            bad = [calls[i] for i, ok in enumerate(res) if not ok]
            if bad:
                v.fail(f"{len(bad)} of {len(calls)} real calls violate {bad[0][0]}: {bad[0][1][:80]}")
            elif not err:
                v.notes.append(f"{len(calls)} real calls satisfy their preconditions")
    entries = {e.get("id"): e for e in pre.get("conjunct", [])}
    col_tiers = c.col_tiers()
    for cl, why in assumption_only(c).items():
        pred, _, k = cl.partition(".")
        if pred not in preds or not k.isdigit():
            continue
        e = entries.get(cl)
        if not e:
            v.fail(f"assumption-only conjunct {cl} ({why}) has neither a necessity witness nor a reason: drop it")
            continue
        if e.get("reason"):
            v.notes.append(f"{cl}: the law means nothing there ({e['reason'][:80]})")
            continue
        if not e.get("violates") or not (e.get("breaks") or e.get("tiers")):
            v.fail(f"{cl}: give `reason`, or `violates` and `breaks` (the reference) or [conjunct.tiers]")
            continue
        d, parts = preds[pred], law["conj"][pred]
        defs = [f"abbrev __c{i + 1} {d['binders']} : Prop := {t}" for i, t in enumerate(parts)]
        rc, out, errt = c.lean(defs + [f"#eval decide (__c{i + 1} {e['violates']})" for i in range(len(parts))],
                               tiers=tiers)
        out = bools(out)
        if rc or len(out) != len(parts):
            v.fail(f"{cl}: evaluating the necessity witness failed: {first_error(errt)}")
            continue
        truth = [o == "true" for o in out]
        if truth != [j != int(k) - 1 for j in range(len(parts))]:
            v.fail(f"{cl}: `violates` must break conjunct {k} and no other (got {truth})")
            continue
        if e.get("breaks"):
            if c.run_cmd(e["breaks"]).returncode != 0:
                v.fail(f"{cl}: the reference does not break the law on the violating input")
            continue
        broke = sorted(t for t, cmd in e["tiers"].items() if c.run_cmd(cmd).returncode == 0)
        own = pred.removeprefix("pre_") if pred != "pre" else None
        if own:
            if own not in broke:
                v.fail(f"{cl}: tier {own}'s guarded cell does not break the law on the violating input")
        elif col_tiers is None:
            v.fail(f"{cl}: the column's tiers are unknown (spec.ilk), so `every tier breaks` cannot be checked")
        elif broke != col_tiers:
            v.fail(f"{cl}: only {', '.join(broke) or 'no tier'} of {', '.join(col_tiers)} break(s) the law there: the "
                   f"conjunct is " + (f"that cell's limit: move it to pre_{broke[0]}" if len(broke) == 1 else
                                      "not necessary for every tier: move it to each pre_<T> it limits"))
    return v


MUTATIONS = [("<", "≤"), ("≤", "<"), (">", "≥"), ("≥", ">"), ("∧", "∨"), ("∨", "∧"), ("≠", "="), ("=", "≠")]


def chain_parts(body, ops=("∧", "&&")):
    """[(lo, hi)] spans of the operands of each top-level-of-a-bracket `∧`/`&&` chain with at least two operands."""
    groups = {}
    stack = [(0, -1)]
    i = 0
    seps = {}
    while i < len(body):
        ch = body[i]
        if ch in "([{⟨":
            stack.append((i + 1, i))
        elif ch in ")]}⟩" and len(stack) > 1:
            start, _ = stack.pop()
            groups[start] = i
        else:
            for op in ops:
                if body.startswith(op, i):
                    seps.setdefault(stack[-1][0], []).append((i, i + len(op)))
                    i += len(op) - 1
                    break
        i += 1
    groups[0] = len(body.rstrip())
    out = []
    for start, cuts in seps.items():
        end = groups.get(start, len(body))
        edges = [start] + [x for cut in cuts for x in cut] + [end]
        spans = [(edges[j], edges[j + 1]) for j in range(0, len(edges), 2)]
        out.append(spans)
    return out


def branch_swaps(body):
    """[(then_lo, then_hi, else_lo, else_hi)] of each `if c then a else b` whose branches can be swapped textually."""
    out = []
    toks = [(m.start(), m.group(0)) for m in re.finditer(r"\bif\b|\bthen\b|\belse\b|[()\[\]{}⟨⟩]", body)]
    for j, (pos, t) in enumerate(toks):
        if t != "if":
            continue
        depth, nest, then_at, else_at, end = 0, 0, None, None, len(body)
        for p2, t2 in toks[j + 1:]:
            if t2 in "([{⟨":
                depth += 1
            elif t2 in ")]}⟩":
                depth -= 1
                if depth < 0:
                    end = p2
                    break
            elif depth == 0:
                if t2 == "if":
                    nest += 1
                elif t2 == "then" and nest == 0 and then_at is None:
                    then_at = p2
                elif t2 == "else":
                    if nest:
                        nest -= 1
                    elif else_at is None:
                        else_at = p2
        if then_at is not None and else_at is not None:
            end = len(body[:end].rstrip())           # comments are blanked: no trailing `--@` line joins the branch
            out.append((then_at + 4, else_at, else_at + 4, end))
    return out


def mutants(text, defs):
    """Deterministic list of (id, mutated text) over the named definitions' bodies: operators swapped, literals ±1,
    if/else branches swapped, a conjunct of a `∧`/`&&` chain dropped."""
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
        for m in re.finditer(r"&&|\|\|", body):
            at, new = lo + m.start(), "||" if m.group(0) == "&&" else "&&"
            out.append((f"{name}@{at}:{m.group(0)}>{new}", text[:at] + new + text[at + 2:]))
        for m in re.finditer(r"(?<![\w#.'])\d+(?![\w.'])", body):
            at, n = lo + m.start(), int(m.group(0))
            for d in (+1, -1):
                if n + d >= 0:
                    out.append((f"{name}@{at}:{n}>{n + d}", text[:at] + str(n + d) + text[at + len(m.group(0)):]))
        for tl, th, el, eh in branch_swaps(body):
            a, b = text[lo + tl:lo + th], text[lo + el:lo + eh]
            new = text[:lo + tl] + " " + b.strip() + " " + text[lo + th:lo + el] + " " + a.strip() + text[lo + eh:]
            out.append((f"{name}@{lo + tl}:swap", new))
        for parts in chain_parts(body):
            for j, (pl, ph) in enumerate(parts):
                keep = [body[x:y].strip() for k, (x, y) in enumerate(parts) if k != j]
                op = "∧" if "∧" in body[parts[0][0]:parts[-1][1]] else "&&"
                new = text[:lo + parts[0][0]] + " " + f" {op} ".join(keep) + " " + text[lo + parts[-1][1]:]
                out.append((f"{name}@{lo + pl}:drop", new))
    return out


def g5(c):
    """Strength: single-bit flips break the law, a kernel-checked rejection witness per conjunct, every mutant of the
    reference disagrees with rank 2 or is proved equivalent."""
    v = Verdict(True)
    mt = c.toml("mutants.toml")
    if "seed" in mt:
        v.notes.append("mutants.toml `seed` is ignored: every mutant runs")
    s = mt.get("supersede")
    if s and s.get("flip"):
        v.fail("mutants.toml [supersede] `flip` is the tool's: give `bits` (the element width), not a flip")
    elif not s or not all(s.get(k) for k in ("law", "word", "cells", "bits")):
        v.fail("mutants.toml [supersede] needs law (with {W}), word, cells and bits")
    else:
        w = f"({s['word']})"
        flips = [(a, b) for a in s["cells"] for b in range(int(s["bits"]))]
        props = [s["law"].replace("{W}", w)] + [
            s["law"].replace("{W}", f"((fun (w : Nat → Nat) (x : Nat) => if x = {a} then Nat.xor (w x) {1 << b} else w x) {w})")
            for a, b in flips]
        res, err = c.decide_list(props)
        if err:
            v.fail("evaluating the single-bit flips failed: " + err)
        elif not res[0]:
            v.fail("the law does not hold of the reference output")
        elif any(res[1:]):
            held = [flips[i] for i, r in enumerate(res[1:]) if r]
            v.fail(f"{len(held)} single-bit changes still satisfy the law (e.g. cell {held[0][0]} bit {held[0][1]})")
        else:
            v.notes.append(f"each of {len(flips)} single-bit changes ({len(s['cells'])} cells x {s['bits']} bits) "
                           f"breaks the law")
    reject(c, v)
    low = c.settings["budgets"]["mutants_min"]
    law = parse_law(law_body(c.text))
    execs = [d["name"] for d in law["defs"] if d["type"] != "Prop" and not re.fullmatch(r"pre(_\w+)?", d["name"])]
    if mt.get("reference"):
        v.notes.append("mutants.toml `reference` is ignored: every executable definition is mutated")
    pool = mutants(law_body(c.text), set(execs))
    surv = {x.get("id"): x for x in mt.get("survivor", [])}

    def one(item):
        with tempfile.TemporaryDirectory(prefix="ilk-mutant-") as tmp:
            f = Path(tmp) / "mutant.ilk.lean"
            f.write_text(item[1])
            return item[0], item[1], c.xcheck(f)[0]

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(one, pool))
    killed = sum(1 for _i, _t, rc in res if rc == 1)
    skipped = sum(1 for _i, _t, rc in res if rc not in (0, 1))
    survived = [(i, t) for i, t, rc in res if rc == 0]
    for mid, text in survived:
        e = surv.get(mid)
        if not e or not e.get("proof"):
            v.fail(f"mutant {mid} survives and mutants.toml gives no proof file: widen the scope or fix the law")
            continue
        err = survivor_proof(c, text, e["proof"], execs)
        if err:
            v.fail(f"mutant {mid}: the equivalence proof {e['proof']} does not check: {err}")
    if len(pool) < low:
        v.fail(f"only {len(pool)} mechanical mutants of the reference, fewer than mutants_min = {low}: a finding")
    v.notes.append(f"{len(pool)} mutants: {killed} killed, {len(survived)} survived, {skipped} did not compile")
    return v


def lean_checked(c, tail, names, tiers=False, ns=None, law_text=None):
    """Lean, then the axiom audit of `names`. -> error text or ''."""
    rc, out, err = c.lean(list(tail) + [subset_gate.audit_text(names)], law_text=law_text, tiers=tiers, ns=ns)
    text = "\n".join(out) + "\n" + err
    if rc or "sorry" in text:
        return first_error(err or text)
    bad = subset_gate.audit_axioms("\n".join(out), names, subset_gate.load_subset())
    return "; ".join(f"{n}: {why}" for n, why in bad)


def survivor_proof(c, mutant_text, proof_name, execs):
    """Check `theorem equivalent` of the proof file against the generated statement that the mutant equals A."""
    f = c.file(proof_name)
    if not f.is_file():
        return f"no file {proof_name}"
    bad = subset_gate.check_source(f.read_text(), "pkg", subset_gate.load_subset(), proof_name)
    if bad:
        return f"outside the Lean subset: {bad[0]}"
    law = parse_law(law_body(c.text))
    stmts = []
    for d in law["defs"]:
        if d["name"] not in execs:
            continue
        xs = binder_names(d["binders"])
        lhs = f"{c.ns}.{d['name']}" + "".join(f" {x}" for x in xs)
        rhs = f"{c.ns}.mutant.{d['name']}" + "".join(f" {x}" for x in xs)
        stmts.append((f"∀ {d['binders']}, " if xs else "") + f"{lhs} = {rhs}")
    stmt = " ∧ ".join(f"({x})" for x in stmts)
    tail = [f"namespace {c.ns}.mutant", law_body(mutant_text), f"end {c.ns}.mutant", f.read_text(),
            f"example : {stmt} := equivalent"]
    return lean_checked(c, tail, ["equivalent"])


def reject(c, v):
    """G5(a) rejection witnesses: reject.ilk.lean proves, for each conjunct of each law Prop with arguments, that some
    arguments make it false. Law Props without arguments are reported, not checked (see the module docstring)."""
    f = c.file("reject.ilk.lean")
    src = c.body("reject.ilk.lean")
    bad = subset_gate.check_source(src, "pkg", subset_gate.load_subset(), "reject.ilk.lean")
    if bad:
        v.fail(f"reject.ilk.lean is outside the Lean subset: {bad[0]}")
        return
    law = c.parsed()
    defs, checks, names, unchecked = [], [], [], []
    for d in law["defs"]:
        if d["type"] != "Prop" or re.fullmatch(r"pre(_\w+)?|ex_\d+", d["name"]):
            continue
        xs = binder_names(d["binders"])
        if not xs:
            unchecked.append(d["name"])
            continue
        for i, part in enumerate(top_split(d["body"]), 1):
            cn, tn = f"{d['name']}__c{i}", f"reject_{d['name']}_{i}"
            defs.append(f"abbrev {cn} {d['binders']} : Prop := {part}")
            checks.append(f"example : ∃ {d['binders']}, ¬ {cn}" + "".join(f" {x}" for x in xs) + f" := {tn}")
            names.append(tn)
    if unchecked:
        v.notes.append(f"rejection witnesses of {', '.join(unchecked)} (no arguments) are not stated by the tool: "
                       f"unchecked (ilk ratify v{IMPLEMENTS})")
    if not names:
        v.notes.append("no law Prop with arguments: no rejection witness to check")
        return
    if not f.is_file():
        v.fail("reject.ilk.lean missing")
        return
    tail = [f"namespace {c.ns}"] + defs + [f"end {c.ns}", src] + checks
    err = lean_checked(c, tail, names, tiers=bool(c.tier_laws()))
    if err:
        v.fail(f"reject.ilk.lean: {err}")
    else:
        v.notes.append(f"{len(names)} rejection witnesses checked by the kernel")


SENT_VERDICTS = ("covered", "contradicted", "missing", "out-of-scope")
CLAUSE_VERDICTS = ("intended", "assumed", "unexplained")


def g6(c):
    """Back-translation and its judges."""
    v = Verdict(True)
    blocked = history_block(c, "G6")
    if blocked:
        return Verdict(False, [blocked])
    fb = c.front("back.md")
    if fb.get("input") != sha(c.file("inputs/G6-back/law.ilk.lean").read_bytes()):
        v.fail("back.md front matter `input` is not the hash of inputs/G6-back/law.ilk.lean (not translated from the "
               "stripped law)")
    if len(c.body("back.md").strip()) < 20:
        v.fail("back.md has no translation")
    sents = {i: (k, a) for i, k, a, _s in sentences(c)}
    law = c.parsed()
    ao = assumption_only(c)
    cites = c.cites()
    judges = ["judge.toml"] + ([] if c.has_exec_anchor() else ["judge-2.toml"])
    for jf in judges:
        if not c.have(jf):
            v.fail(f"missing {jf}")
            continue
        j = c.toml(jf)
        if j.get("back") != sha(c.file("back.md").read_bytes()):
            v.fail(f"{jf}: judged another back.md")
        if j.get("sentences") != sha(c.file("inputs/G6-judge/sentences.md").read_bytes()):
            v.fail(f"{jf}: judged other sentences")
        by_s = {x.get("id"): x for x in j.get("sentence", [])}
        for sid, (kind, aid) in sents.items():
            x = by_s.get(sid)
            if not x or x.get("verdict") not in SENT_VERDICTS:
                v.fail(f"{jf}: sentence {sid} has no valid verdict ({', '.join(SENT_VERDICTS)})")
            elif x["verdict"] == "contradicted":
                if kind == "drafted" and x.get("overruled_by") and c.rank(x["overruled_by"]) in (1, 2):
                    v.notes.append(f"{jf}: drafted sentence {sid} contradicted, overruled by rank 1-2 {x['overruled_by']}")
                else:
                    v.fail(f"{jf}: {kind} sentence {sid} is contradicted: {x.get('reason', '')}", blocking=True)
            elif x["verdict"] == "missing" and not x.get("law"):
                v.fail(f"{jf}: {kind} sentence {sid} is missing from the law and no other law covers it", blocking=True)
            elif x["verdict"] == "out-of-scope" and not x.get("reason"):
                v.fail(f"{jf}: sentence {sid} is out-of-scope without a reason")
        by_c = {x.get("name"): x for x in j.get("clause", [])}
        for cl in law["clauses"]:
            x = by_c.get(cl)
            if not x or x.get("verdict") not in CLAUSE_VERDICTS:
                v.fail(f"{jf}: clause {cl} has no valid verdict ({', '.join(CLAUSE_VERDICTS)})")
            elif x["verdict"] == "unexplained":
                v.fail(f"{jf}: clause {cl} is unexplained", blocking=True)
            elif x["verdict"] == "assumed":
                if cl not in ao:
                    v.fail(f"{jf}: clause {cl} is `assumed` but is not assumption-only")
                elif x.get("anchor") not in cites.get(cl, []):
                    v.fail(f"{jf}: clause {cl} is `assumed` and must name the anchor it cites (`anchor`)")
    return history_write(c, "G6", v)


def g7(c):
    """Red team: one attack per class, replayed."""
    v = Verdict(True)
    blocked = history_block(c, "G7")
    if blocked:
        return Verdict(False, [blocked])
    fm, rt = c.front("redteam.toml"), c.toml("redteam.toml")
    b = c.settings["budgets"]
    if not isinstance(fm.get("minutes"), (int, float)) or fm["minutes"] < b["redteam_minutes"]:
        v.fail(f"red team recorded {fm.get('minutes')} minutes, need at least {b['redteam_minutes']}")
    attacks = rt.get("attack", [])
    classes = c.settings.get("attacks", {})
    for a in attacks:
        if a.get("class") not in classes:
            v.fail(f"attack {a.get('id')}: class {a.get('class')!r} is not in ratify.toml [attacks]")
    for k in classes:
        mine = [a for a in attacks if a.get("class") == k]
        if not mine:
            v.fail(f"no attack of class {k} (or `na` with the reason it does not apply)")
        elif all(a.get("na") is not None for a in mine) and not all(str(a["na"]).strip() for a in mine):
            v.fail(f"class {k}: `na` without a reason")
    replayable = [a for a in attacks if a.get("command")]
    if len(replayable) < b["redteam_attacks_min"]:
        v.fail(f"{len(replayable)} replayable attacks, need at least {b['redteam_attacks_min']}")
    cmds = " ".join(a.get("command", "") for a in attacks)
    for p in sorted((c.dir / "redteam").glob("*.py")) if (c.dir / "redteam").is_dir() else []:
        if p.name not in cmds:
            v.fail(f"redteam/{p.name} is not used by any attack")
    reject_src = c.body("reject.ilk.lean") if c.have("reject.ilk.lean") else ""
    for a in attacks:
        if not a.get("id"):
            v.fail("an attack needs an id")
            continue
        if a.get("command"):
            r = c.run_cmd(a["command"])
            if r.returncode == 1:
                v.fail(f"attack {a['id']} succeeded: the law is too weak ({(r.stdout + r.stderr).strip()[-200:]})",
                       blocking=True)
            elif r.returncode != 0:
                v.fail(f"attack {a['id']} did not run (exit {r.returncode}): {(r.stderr or r.stdout).strip()[-200:]}")
        elif a.get("claimed"):
            ref = a.get("refuted_by")
            if not ref or not re.search(rf"^theorem\s+{re.escape(ref)}\b", reject_src, re.M):
                v.fail(f"attack {a['id']} claims a success it cannot replay, and no rejection witness of "
                       f"reject.ilk.lean (`refuted_by`) refutes it: it stands", blocking=True)
            else:
                v.notes.append(f"attack {a['id']}: claimed, refuted by {ref} (checked under G5)")
        elif a.get("na") is None:
            v.fail(f"attack {a['id']}: give `command`, `claimed` + `refuted_by`, or `na`")
    if v.ok:
        v.notes.append(f"{len(replayable)} attacks replayed; the law held")
    return history_write(c, "G7", v)


# -- history/: blocking verdicts of the agent gates

def gate_inputs(c, gid):
    """sha256 of what the agent of gate `gid` saw (module docstring, `history/`)."""
    law = "".join(law_body(t) for _f, t in c.law_files())
    if gid == "G2":
        return sha(c.file("brief.md").read_bytes())
    if gid == "G6":
        return sha(c.file("inputs/G6-back/law.ilk.lean").read_bytes() + c.file("inputs/G6-judge/sentences.md").read_bytes())
    return sha(c.file("brief.md").read_bytes() + law.encode())


def history_block(c, gid):
    """The refusal text when a blocking verdict is kept for the gate's current inputs, else ''."""
    f = c.dir / "history" / f"{gid}-{gate_inputs(c, gid)[:16]}.toml"
    if not f.is_file():
        return ""
    t = tomllib.loads(f.read_text())
    return (f"a blocking verdict of {t.get('date', '?')} stands for these inputs (history/{f.name}): "
            f"{'; '.join(t.get('blocking', []))[:200]}. Change the law or its inputs; a new artifact cannot replace it")


def history_write(c, gid, v):
    if v.blocking:
        d = c.dir / "history"
        d.mkdir(exist_ok=True)
        arts = {p.name: sha(p.read_bytes()) for p in c.artifact_files(gid)}
        lines = [f'gate = "{gid}"', f'date = "{datetime.date.today().isoformat()}"',
                 f'inputs = "{gate_inputs(c, gid)}"', "blocking = " + json.dumps(v.blocking, ensure_ascii=False), "",
                 "[artifacts]"] + [f'"{k}" = "{h}"' for k, h in sorted(arts.items())]
        (d / f"{gid}-{gate_inputs(c, gid)[:16]}.toml").write_text("\n".join(lines) + "\n")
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
        glue = [n for n in NEEDS.get(gid, ()) if not c.have(n)]
        if glue:
            verdicts[gid] = Verdict(False, [f"not run: needs G3's {', '.join(glue)}"], "not-run")
            continue
        art = present[gid]
        if not art.ok:
            verdicts[gid] = art
            continue
        fn = GATES.get(gid)
        try:
            v = fn(c) if fn else Verdict(False, [f"{gid} is in RATIFY.md but ratify.py has no such gate"])
        except RuntimeError as e:             # no Lean here, or IlkLean does not build: this gate cannot run
            v = Verdict(False, [f"not run: {str(e).splitlines()[0]}"], "not-run")
        v.notes = art.notes + v.notes
        if v.ok and art.status:
            v.status = art.status
        verdicts[gid] = v
    if c.settings["version"] != IMPLEMENTS:
        verdicts["procedure"] = Verdict(False, [
            f"ilk ratify implements procedure v{IMPLEMENTS} and the procedure is v{c.settings['version']}: no law is "
            f"ratified until ratify.py implements every check of v{c.settings['version']} (see its docstring, "
            f"'Not implemented')"], "not-run")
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
        "inputs": sha(manifest_text(c)), "unread": unread_anchors(manifest_lines(c)), "evidence": ev,
        "checked": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "gates": {k: {"status": v.state, "notes": v.notes} for k, v in verdicts.items()}}
    c.ilk.save_ledger(prog, led)


def quotes_used(c):
    """[(anchor id, quote, said)] of the rank-3 anchors the law's clauses cite."""
    cited = {x for xs in c.cites().values() for x in xs}
    return [(a["id"], a.get("quote", ""), a.get("said", "")) for a in c.anchor_list()
            if a.get("id") in cited and c.rank(a["id"]) == 3]


def run(pkg, cols, ilkmod, settings_path=None, gates_path=None):
    """`settings_path`, `gates_path`: other ratify.toml / RATIFY.md, for tests only (there is deliberately no CLI flag).
    The RATIFY-LOG.md that G1 checks them against is the one beside `gates_path`."""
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
        c = Ctx(pkgp, col, settings, gates, ilkmod, gates_path, settings_path)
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
        used = quotes_used(c)
        if used:
            print(f"ratify: {label} rests on these words of the user (rank 3, never edited to fit):")
            for i, q, said in used:
                print(f"        {i} ({said}): “{q}”")
        elif not any(c.rank(x) in (1, 2, 3) for xs in c.cites().values() for x in xs):
            print(f"ratify: {label} cites no rank 1-3 anchor: the law is the agents' own")
        lab, note = law_label(c.pkg, col, settings, c.gates, c.procedure, c.settings_path)
        missing = [r for r in LADDER if LADDER.index(r) > LADDER.index(lab.split()[0])]
        print(f"ratify: {label} highest label earned: {lab}" + (f" ({note})" if note else "")
              + (f" · missing: {', '.join(missing)}" if missing else ""))
    return rc
