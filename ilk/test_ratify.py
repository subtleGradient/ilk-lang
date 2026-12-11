"""Tests of `ilk ratify` (procedure v2) on a small synthetic package built here (nothing of Mayaz). Stdlib only.
The fixture runs against the live RATIFY.md, copied beside a ratify.toml with small budgets and a RATIFY-LOG.md that
gives both files' hashes (so G1's procedure check passes on the copy). Checks that need no Lean run everywhere; the
rest skip where Lean is absent (run them on tosh). Run with the rest: python3 ilk/test_ilk.py"""
from __future__ import annotations

import ast
import contextlib
import importlib.util
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ilk  # noqa: E402
import prove  # noqa: E402
import ratify  # noqa: E402

LIVE_PROCEDURE, LIVE_SETTINGS = ratify.PROCEDURE, ratify.SETTINGS


def fake_current(c, key, rec):
    """The fixture's rank-2 record is not a real cell build: "current" stands for a record at the cell's hash."""
    return rec.get("hash") == "current", f"{key}: " + ("at its current hash" if rec.get("hash") == "current" else "stale")


REAL_CURRENT = ratify.current_record
ratify.current_record = fake_current

SPEC = """@intent      “a counter that steps” for the fixture
@source      up.txt (fixture upstream) · missing.bin

== sentence fx
-- col f: int n · int m
\\in     “Steps climb by one below nine.” They fall by three from nine on.
\\law    out = n
\\cap    n ≤ 20
"""
LAW = """-- status: UNRATIFIED
/-! # Fixture law: a counter that climbs by one below `lim` and falls by three after it. -/

--@ lim: m:in.1 said-nine
def lim : Nat := 9

--@ step: m:ref:ref.py m:in.1 m:drafted assume-fall
def step (x : Nat) : Nat := if x < lim then x + 1 else x - 3

--@ pre.1: m:spec
--@ pre.2: assume-bound
def pre (n : Nat) (m : Nat) : Prop :=
  n ≤ 20 ∧ m < 3

--@ law: m:in.1 m:source.1
def law : Prop := ∀ x, x ≤ 20 → step x ≤ 21

--@ climbs: m:in.1
def climbs (f : Nat → Nat) : Prop := f 0 = 1 ∧ f 8 = 9
"""
DRAFT_B = """def lim : Nat := 9
def step (x : Nat) : Nat := if x ≥ lim then x - 3 else x + 1
def pre (n : Nat) (m : Nat) : Prop := n ≤ 20 ∧ m < 3
def law : Prop := ∀ x, x ≤ 20 → step x ≤ 21
"""
REF = "def ref(x):\n    return x + 1 if x < 9 else x - 3\n"
USER = "# Notes 2026-12-09\n\nNine is the turning point.\n"
GOLDEN = '''import importlib.util, os, sys
src = os.environ.get("ILK_REACH_SOURCE") or os.environ["ILK_PKG"] + "/ref.py"
spec = importlib.util.spec_from_file_location("ref_under_test", src)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
sys.exit(0 if all(m.ref(x) == x + 1 for x in range(9)) else 1)     # rank 1 only sees x < 9
'''
XCHECK = '''import json, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, "%(ilk)s")
import prove
law = Path(sys.argv[1]).read_text()
drv = "\\n".join([prove.PRELUDE.strip(), "namespace fx.f", law, "end fx.f", "open fx.f",
                 "#eval IO.println ((List.range 31).map step)"]) + "\\n"
lake = prove.find_tool("lake")
with tempfile.TemporaryDirectory() as t:
    f = Path(t) / "x.lean"; f.write_text(drv)
    r = subprocess.run([lake, "env", "lean", str(f)], cwd=prove.LEAN_DIR, capture_output=True, text=True)
if r.returncode:
    print(r.stdout + r.stderr); sys.exit(2)
got = json.loads(r.stdout.strip().splitlines()[-1])
want = [x + 1 if x < 9 else x - 3 for x in range(31)]
print(json.dumps({"cases": 31, "scopes": len(sys.argv) - 2}) if got == want else "DIFF"); sys.exit(0 if got == want else 1)
'''
CAPTURE = '''import json
for n, m in ((3, 1), (0, 0), (20, 2)):
    print(json.dumps({"pred": "pre", "args": f"{n} {m}", "sizes": {"n": n, "m": m}}))
'''
REJECT = """theorem reject_climbs_1 : ∃ (f : Nat → Nat), ¬ climbs__c1 f := ⟨fun _ => 0, fun h => Nat.succ_ne_zero 0 (Eq.symm h)⟩
theorem reject_climbs_2 : ∃ (f : Nat → Nat), ¬ climbs__c2 f := ⟨fun _ => 0, fun h => Nat.succ_ne_zero 8 (Eq.symm h)⟩
"""
MODELS = {"a": ("claude-fx", "anthropic"), "b": ("gpt-fx", "openai"), "back": ("gemini-fx", "google"),
          "judge": ("deepseek-fx", "deepseek"), "red": ("mistral-fx", "mistral")}
GIT = ["git", "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid"]


def front(role, session, brief, **extra):
    model, fam = MODELS[role]
    kv = {"model": model, "family": fam, "session": session, "date": "2026-12-09", "brief": brief, **extra}
    return "+++\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in kv.items()) + "+++\n"


def procedure_copy(root, budgets=(("mutants_min", 4), ("redteam_attacks_min", 3), ("redteam_minutes", 1))):
    """root/RATIFY.md (live), root/ratify.toml (small budgets), root/RATIFY-LOG.md with both hashes for the version."""
    proc, sett = root / "RATIFY.md", root / "ratify.toml"
    shutil.copy(LIVE_PROCEDURE, proc)
    text = LIVE_SETTINGS.read_text()
    for k, v in budgets:
        text = re.sub(rf"^{k} = \d+", f"{k} = {v}", text, flags=re.M)
    sett.write_text(text)
    log_entry(root)
    return proc, sett


def log_entry(root):
    ver = ratify.load_settings(root / "ratify.toml")["version"]
    (root / "RATIFY-LOG.md").write_text(
        f"# log\n\n## v{ver} 2026-12-10\n\n- **Hashes:** [RATIFY.md](RATIFY.md) sha256:`{ratify.sha((root / 'RATIFY.md').read_bytes())}`"
        f" · [ratify.toml](ratify.toml) sha256:`{ratify.sha((root / 'ratify.toml').read_bytes())}`\n")


def survivors_of(src):
    """The reach mutants of REF that GOLDEN does not kill, computed the way the fixture's author would."""
    out = []
    for k, kind, line, col in ratify.py_sites(ast.parse(src)):
        ns = {}
        exec(ratify.py_mutant(src, k, kind), ns)    # noqa: S102 - our own fixture source
        try:
            ok = all(ns["ref"](x) == x + 1 for x in range(9))
        except Exception:   # noqa: BLE001
            ok = False
        if ok:
            out.append(f"m:ref:ref.py:{line}:{col}:{kind}")
    return out


class Fixture:
    """tmp/fx.ilk with a v2 law and a complete, passing set of artifacts; tmp/ledger.json; the procedure copy."""

    def __init__(self, law=LAW, budgets=None):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.proc, self.settings = procedure_copy(self.root, *(() if budgets is None else (budgets,)))
        self.pkg = self.root / "fx.ilk"
        self.d = self.pkg / "laws" / "f.ratify"
        (self.d / "redteam").mkdir(parents=True)
        for rel, text in (("spec.ilk", SPEC), ("impl/c99/f.c", "long ilk_f__c99(long n, long m) { return n; }\n"),
                          ("impl/aarch64/f.s", ".text\n"), ("hooks.py", "from pathlib import Path\n\n\ndef law_sources():\n"
                          "    return [Path(__file__).parent / 'ref.py']\n"), ("ref.py", REF), ("up.txt", "upstream\n"),
                          ("notes/2026-12-09-user.md", USER), ("laws/f.ilk.lean", law)):
            (self.pkg / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.pkg / rel).write_text(text)
        subprocess.run(GIT + ["init", "-q", str(self.root)], check=True)
        subprocess.run(GIT + ["-C", str(self.root), "add", "fx.ilk/notes"], check=True)
        subprocess.run(GIT + ["-C", str(self.root), "commit", "-qm", "user notes"], check=True)
        (self.d / "anchors.toml").write_text('''[drafter]
model = "claude-fx"
family = "anthropic"
session = "s-a"
date = "2026-12-09"

[[anchor]]
id = "said-nine"
rank = 3
quote = "Nine is the turning point."
said = "notes/2026-12-09-user.md:3"

[[anchor]]
id = "assume-bound"
rank = 4
assume = true
why = "keeps the second argument small"
bears = ["G4"]

[[anchor]]
id = "assume-fall"
rank = 4
assume = true
why = "the fall by three from nine on is in ref.py only: rank 1 never sees x >= 9"
bears = ["G7"]
''')
        ledger = {"cells": {"fx:f/c99@linux-x": {"status": "pass", "hash": "current", "evidence": ["golden 1 item"]}},
                  "history": []}
        (self.root / "ledger.json").write_text(json.dumps(ledger))
        self.rest()

    def ctx(self):
        return ratify.Ctx(self.pkg, "f", ratify.load_settings(self.settings), ratify.gate_table(self.proc), ilk,
                          self.proc, self.settings)

    def rest(self):
        c = self.ctx()
        ratify.generate(c)
        brief = ratify.sha(c.file("brief.md").read_bytes())
        d = self.d
        (d / "scope.toml").write_text(
            "[sets]\nall = " + json.dumps(list(range(40))) + "\nn = " + json.dumps(list(range(22))) + "\nm = [0, 1, 2, 3, 4]\n"
            '[domain]\nall = [0, 100]\n[sizes]\nn = "n"\nm = "m"\n[rank2]\nledger = ["fx:f/c99@linux-x"]\n')
        (d / "xcheck.py").write_text(XCHECK % {"ilk": str(HERE)})
        (d / "golden.py").write_text(GOLDEN)
        (d / "capture.py").write_text(CAPTURE)
        (d / "reach.toml").write_text('command = "python3 {dir}/golden.py"\n' + "".join(
            f'\n[[survivor]]\nid = "{s}"\nclause = "step"\n' for s in survivors_of(REF)))
        (d / "pre.toml").write_text('''[capture]
command = "python3 {dir}/capture.py"
ends = { n = [0, 20], m = [0, 2] }

[[witness]]
pred = "pre"
args = "3 1"

[[conjunct]]
id = "pre.2"
violates = "3 5"
breaks = "true"
''')
        (d / "mutants.toml").write_text('''[supersede]
law = "∀ x : Nat, x < 5 → {W} x = x + 1"
word = "fun (x : Nat) => x + 1"
cells = [0, 1, 2, 3, 4]
bits = 4
''')
        (d / "reject.ilk.lean").write_text(REJECT)
        (d / "draft-b.ilk.lean").write_text(front("b", "s-b", brief) + DRAFT_B)
        (d / "scope-b.toml").write_text(front("b", "s-b", brief) + "[sets]\nall = [9, 10, 30]\n")
        (d / "equiv.toml").write_text(front("b", "s-b", brief) + '''[[def]]
name = "lim"
method = "scope"

[[def]]
name = "step"
method = "scope"
distinguishing = [7]
settled_by = "m:ref:ref.py"
''')
        stripped = ratify.sha(c.file("inputs/G6-back/law.ilk.lean").read_bytes())
        (d / "back.md").write_text(front("back", "s-c", brief, input=stripped)
                                   + "The counter goes up by one until it reaches nine, then drops by three.\n")
        ratify.generate(c)
        back, sents = ratify.sha((d / "back.md").read_bytes()), ratify.sha((d / "inputs/G6-judge/sentences.md").read_bytes())
        j = f'back = "{back}"\nsentences = "{sents}"\n'
        j += "".join(f'[[sentence]]\nid = "{i}"\nverdict = "covered"\n' for i, *_x in ratify.sentences(c))
        j += "".join(f'[[clause]]\nname = "{n}"\nverdict = "intended"\n' for n in c.parsed()["clauses"])
        (d / "judge.toml").write_text(front("judge", "s-d", brief) + j)
        (d / "redteam" / "a1.py").write_text("import sys\nsys.exit(0)\n")
        classes = ratify.load_settings(self.settings)["attacks"]
        (d / "redteam.toml").write_text(front("red", "s-e", brief, minutes=5)
                                        + "# step: the fall by three past nine was attacked under `unwitnessed`\n" + "".join(
            f'[[attack]]\nid = "a-{k}"\nclass = "{k}"\ncommand = "python3 {{dir}}/redteam/a1.py"\n' for k in classes))

    def edit(self, rel, fn):
        f = self.pkg / rel
        f.write_text(fn(f.read_text()))

    def run(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = ratify.run(self.pkg, ["f"], ilk, self.settings, self.proc)
        return rc, out.getvalue()

    def gate(self, gid):
        """One gate on a fresh context (after generate), as ratify() would run it."""
        c = self.ctx()
        ratify.generate(c)
        return ratify.GATES[gid](c)

    def record(self):
        return json.loads((self.root / "ledger.json").read_text())["cells"].get("fx:f/law@ratify")

    def status(self):
        return ratify.law_label(self.pkg, "f", ratify.load_settings(self.settings), ratify.gate_table(self.proc),
                                self.proc, self.settings)


def lean_here():
    return bool(prove.find_tool("lake"))


class Base(unittest.TestCase):
    def fresh(self, **kw):
        fx = Fixture(**kw)
        self.addCleanup(fx.tmp.cleanup)
        return fx

    def refuses(self, v, needle):
        self.assertFalse(v.ok, v.notes)
        self.assertTrue(any(needle in n for n in v.notes), f"{needle!r} not in {v.notes}")


class WithoutLean(Base):
    """The ladder, artifacts, roles and G1: none of it runs Lean (G1's ex_ laws aside)."""

    def test_g1_passes_on_the_fixture(self):
        fx = self.fresh()
        v = fx.gate("G1")
        self.assertEqual(v.state, "pass", v.notes)
        self.assertTrue(any("m:source.2" in n and "rank 4 here" in n for n in v.notes), v.notes)

    def test_mandatory_anchors_are_added_by_the_tool(self):
        fx = self.fresh()
        c = fx.ctx()
        ids = {a["id"]: a for a in ratify.mandatory_anchors(c)[0]}
        self.assertEqual(set(ids), {"m:spec", "m:ref:hooks.py", "m:ref:ref.py", "m:intent.1", "m:in.1", "m:drafted",
                                    "m:source.1", "m:source.2"})
        self.assertEqual(ids["m:in.1"]["quote"], "Steps climb by one below nine.")
        self.assertIn("They fall by three", ids["m:drafted"]["quote"])
        self.assertEqual((c.rank("m:source.1"), c.rank("m:source.2")), (1, 4))

    def test_a_mandatory_span_may_wrap_over_lines(self):
        fx = self.fresh()
        fx.edit("spec.ilk", lambda t: t.replace("“a counter that steps”", "“a counter\n             that steps”"))
        c = fx.ctx()
        self.assertEqual(c.checked()["m:intent.1"][2], [])
        self.assertEqual(fx.gate("G1").state, "pass")

    def test_no_spec_no_mandatory_anchors(self):
        fx = self.fresh()
        (fx.pkg / "spec.ilk").write_text(SPEC.replace("-- col f:", "-- col g:"))
        self.refuses(fx.gate("G1"), "the mandatory anchors cannot be added: spec.ilk has no column f")
        (fx.pkg / "spec.ilk").unlink()                  # hello-style: no contract; the clauses citing m: now fail
        v = fx.gate("G1")
        self.assertIn("no spec.ilk: no mandatory anchors (no contract to cite)", v.notes)
        self.refuses(v, "cites unknown anchors m:")

    def test_drafter_may_not_define_a_mandatory_id(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace('id = "said-nine"', 'id = "m:spec"'))
        self.refuses(fx.gate("G1"), "ids starting m: are the tool's")

    def test_unlisted_model_is_refused(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace('"claude-fx"', '"mystery-1"'))
        self.refuses(fx.gate("G1"), "model mystery-1 is not listed")
        fx2 = self.fresh()
        fx2.edit("laws/f.ratify/judge.toml", lambda t: t.replace('"deepseek-fx"', '"mystery-1"', 1))
        v = ratify.check_artifacts(fx2.ctx())["G6"]
        self.refuses(v, "model mystery-1 is not listed")

    def test_procedure_hash_must_match_the_log(self):
        fx = self.fresh()
        fx.settings.write_text(fx.settings.read_text() + "# touched\n")
        self.refuses(fx.gate("G1"), "ratify.toml does not match the hash RATIFY-LOG.md gives")
        log_entry(fx.root)
        self.assertEqual(fx.gate("G1").state, "pass")

    def test_rank3_quote_must_be_committed_dated_and_on_its_line(self):
        fx = self.fresh()
        fx.edit("notes/2026-12-09-user.md", lambda t: t + "more\n")
        self.refuses(fx.gate("G1"), "not committed, or changed since the last commit")
        fx = self.fresh()
        fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace("user.md:3", "user.md:1"))
        self.refuses(fx.gate("G1"), "the quote's first line is not on that line")
        fx = self.fresh()
        fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace("Nine is the turning point.", "Nine turns."))
        self.refuses(fx.gate("G1"), "does not occur verbatim")
        fx = self.fresh()
        (fx.pkg / "notes/undated.md").write_text(USER.replace("2026-12-09", "someday"))
        subprocess.run(GIT + ["-C", str(fx.root), "add", "fx.ilk/notes"], check=True)
        subprocess.run(GIT + ["-C", str(fx.root), "commit", "-qm", "more"], check=True)
        fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace("notes/2026-12-09-user.md:3", "notes/undated.md:3"))
        self.refuses(fx.gate("G1"), "neither the file name nor the line is dated")

    def test_rank3_needs_the_users_words(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace('said = "notes/2026-12-09-user.md:3"\n', ""))
        self.refuses(fx.gate("G1"), "a rank-3 anchor is the user's words")

    def test_unreadable_rank1_is_rank4_here(self):
        fx = self.fresh()
        fx.edit("laws/f.ilk.lean", lambda t: t.replace("--@ law: m:in.1 m:source.1", "--@ law: m:source.2"))
        self.assertEqual(ratify.assumption_only(fx.ctx()).get("law"), "cites only rank-4 anchors")

    def test_tier_anchor_only_in_its_tier_clauses(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace('bears = ["G4"]', 'bears = ["G4"]\ntier = "c99"'))
        self.refuses(fx.gate("G1"), "cites tier anchor assume-bound, allowed only in pre_c99 and law_c99")

    def test_a_tier_law_needs_an_abi_checklist(self):
        fx = self.fresh()
        (fx.pkg / "laws" / "f.c99.ilk.lean").write_text("--@ law_c99: m:spec\ndef law_c99 : Prop := True\n")
        self.refuses(fx.gate("G1"), "no ABI checklist lists tier c99")
        self.assertIn("law_c99", fx.ctx().parsed()["clauses"])

    def test_assumption_only_clause_must_be_in_its_gate_artifact(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/pre.toml", lambda t: t.replace("pre.2", "pre.9"))
        self.refuses(fx.gate("G1"), "assumption-only clause pre.2 is not in the artifacts of G4")
        fx = self.fresh()                               # a reference-only clause (reach survivor) too: step bears G7
        fx.edit("laws/f.ratify/redteam.toml", lambda t: t.replace("# step:", "# the counter:"))
        self.refuses(fx.gate("G1"), "assumption-only clause step is not in the artifacts of G7")

    def test_brief_has_no_assumptions_and_marks_drafted_prose(self):
        fx = self.fresh()
        brief = (fx.d / "brief.md").read_text()
        self.assertNotIn("assume-bound", brief)
        self.assertNotRegex(brief, r"\bstep\b")                    # no helper names
        self.assertIn("## Drafted prose (rank 4", brief)
        self.assertIn("Nine is the turning point.", brief)
        self.assertIn("column f(int n; int m)", brief)
        for p in ("inputs/G2/brief.md", "inputs/G6-back/law.ilk.lean", "inputs/G6-judge/sentences.md",
                  "inputs/G6-judge/back.md", "inputs/G7/attacks.md"):
            self.assertTrue((fx.d / p).is_file(), p)
        self.assertNotIn("--@", (fx.d / "inputs/G6-back/law.ilk.lean").read_text())
        sents = (fx.d / "inputs/G6-judge/sentences.md").read_text()
        self.assertIn("[intent m:in.1] Steps climb by one below nine.", sents)
        self.assertIn("[drafted m:drafted]", sents)

    def test_same_family_is_recorded_not_passed(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/draft-b.ilk.lean", lambda t: t.replace('"gpt-fx"', '"claude-fx"').replace('"openai"', '"anthropic"'))
        v = ratify.check_artifacts(fx.ctx())["G2"]
        self.assertEqual(v.state, "same-family")
        fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('"deepseek-fx"', '"gemini-fx"').replace('"deepseek"', '"google"'))
        self.assertEqual(ratify.check_artifacts(fx.ctx())["G6"].state, "same-family")

    def test_a_record_made_where_an_anchor_was_unreadable_holds_where_it_is_readable(self):
        fx = self.fresh()                                # missing.bin (m:source.2) is absent where the gates ran
        c = fx.ctx()
        ok = {g["id"]: ratify.Verdict(g["id"] in ("G1", "G3"), [], "" if g["id"] in ("G1", "G3") else "missing") for g in c.gates}
        ratify.record(c, False, ok, "")
        self.assertEqual(fx.record()["unread"], ["anchor:m:source.2"])
        self.assertEqual(fx.status()[0], "cross-checked")
        (fx.pkg / "missing.bin").write_text("here it is\n")
        self.assertEqual(fx.status()[0], "cross-checked")
        (fx.pkg / "up.txt").write_text("changed\n")      # an anchor the run did read
        self.assertEqual(fx.status()[0], "draft")

    def test_reach_source_must_name_a_rank2_file_and_its_functions(self):
        for src, needle in (('anchor = "m:ref:ref.py"\nfunctions = ["gone"]', "m:ref:ref.py has no function gone"),
                            ('anchor = "m:spec"', "anchor m:spec is not a rank-2 .py anchor")):
            fx = self.fresh()
            fx.edit("laws/f.ratify/reach.toml", lambda t, s=src: t + f"\n[[source]]\n{s}\n")
            v = ratify.Verdict(True)
            ratify.reach(fx.ctx(), v)
            self.refuses(v, needle)

    def test_sessions_must_differ(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/redteam.toml", lambda t: t.replace("s-e", "s-a"))
        self.refuses(ratify.check_artifacts(fx.ctx())["G7"], "drafter A and red team share session s-a")

    def test_each_missing_artifact_is_listed_not_fatal(self):
        for n in ("draft-b.ilk.lean", "scope-b.toml", "reach.toml", "pre.toml", "reject.ilk.lean", "judge.toml",
                  "redteam/a1.py"):
            with self.subTest(n):
                fx = self.fresh()
                (fx.d / n).unlink()
                c = fx.ctx()
                ratify.generate(c)
                gate = next(g["id"] for g in c.gates if n.replace("a1.py", "*.py") in g["artifacts"])
                self.assertEqual(ratify.missing_artifacts(c, gate), [n.replace("a1.py", "*.py")])
                self.assertNotIn(gate, ratify.check_artifacts(c))

    def test_g7_needs_every_attack_class(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/redteam.toml", lambda t: re.sub(r'\[\[attack\]\]\nid = "a-stride"\n.*?\n.*?\n', "", t))
        c = fx.ctx()
        ratify.generate(c)
        self.refuses(ratify.g7(c), "no attack of class stride")
        fx.edit("laws/f.ratify/redteam.toml", lambda t: t + '[[attack]]\nid = "x"\nclass = "made-up"\nna = "?"\n')
        self.refuses(fx.gate("G7"), "class 'made-up' is not in ratify.toml [attacks]")

    def test_g7_an_unreplayed_claim_stands_until_refuted(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/redteam.toml", lambda t: t + '[[attack]]\nid = "c1"\nclass = "extreme"\nclaimed = "n = 0 breaks it"\n')
        v = fx.gate("G7")
        self.refuses(v, "attack c1 claims a success it cannot replay")
        self.assertTrue(v.blocking)
        self.assertTrue(list((fx.d / "history").glob("G7-*.toml")))
        fx.edit("laws/f.ratify/redteam.toml", lambda t: t + 'refuted_by = "reject_climbs_1"\n')
        self.refuses(fx.gate("G7"), "a blocking verdict of")      # history/: same inputs, new artifact: still refused

    def test_g6_verdict_rules(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('verdict = "covered"', 'verdict = "missing"', 1))
        v = fx.gate("G6")
        self.refuses(v, "is missing from the law and no other law covers it")
        self.assertTrue(v.blocking)
        fx = self.fresh()
        fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('verdict = "covered"', 'verdict = "missing"\nlaw = "elsewhere"', 1))
        self.assertTrue(fx.gate("G6").ok)
        fx = self.fresh()
        fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('name = "lim"\nverdict = "intended"', 'name = "lim"\nverdict = "assumed"'))
        self.refuses(fx.gate("G6"), "clause lim is `assumed` but is not assumption-only")
        fx = self.fresh()
        fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('name = "pre.2"\nverdict = "intended"',
                                                                'name = "pre.2"\nverdict = "assumed"\nanchor = "assume-bound"'))
        self.assertTrue(fx.gate("G6").ok)
        fx = self.fresh()
        c = fx.ctx()
        drafted = next(i for i, k, *_x in ratify.sentences(c) if k == "drafted")
        fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace(f'id = "{drafted}"\nverdict = "covered"',
                                                                f'id = "{drafted}"\nverdict = "contradicted"\noverruled_by = "m:ref:ref.py"'))
        self.assertTrue(fx.gate("G6").ok)

    def test_ladder_without_lean_runs(self):
        fx = self.fresh()
        for n in ("scope.toml", "xcheck.py"):
            (fx.d / n).unlink()
        if lean_here():
            self.skipTest("the run would reach the gates that need Lean")
        rc, out = fx.run()
        self.assertIn("G3: missing", out)
        self.assertIn("G2: not-run", out)


class TableAndMachinery(unittest.TestCase):
    def test_gate_table_and_version_come_from_the_procedure(self):
        gates = ratify.gate_table()
        self.assertEqual([g["id"] for g in gates], [f"G{i}" for i in range(1, 8)])
        self.assertEqual({g["id"] for g in gates if g["kind"] == "A"}, {"G2", "G6", "G7"})
        arts = dict((g["id"], g["artifacts"]) for g in gates)
        self.assertEqual(arts["G7"], ["redteam.toml", "redteam/*.py"])
        self.assertEqual(arts["G3"], ["scope.toml", "xcheck.py", "reach.toml"])
        self.assertEqual(arts["G5"], ["mutants.toml", "reject.ilk.lean"])
        self.assertEqual(ratify.procedure_version(), ratify.load_settings()["version"])

    def test_clauses_and_conjuncts(self):
        law = ratify.parse_law(LAW)
        self.assertEqual(law["clauses"], ["lim", "step", "pre.1", "pre.2", "law", "climbs"])
        self.assertEqual(ratify.top_split("a ∧ (b ∧ c) ∧ d"), ["a", "(b ∧ c)", "d"])

    def test_lean_mutants_include_swaps_and_drops(self):
        text = "def g (x : Nat) : Bool := if x < 3 then x == 1 && x != 2 else true\n"
        ids = [i for i, _t in ratify.mutants(text, {"g"})]
        self.assertTrue(any(i.endswith(":swap") for i in ids), ids)
        self.assertTrue(any(i.endswith(":drop") for i in ids), ids)
        self.assertTrue(any("&&>||" in i for i in ids), ids)
        swapped = dict(ratify.mutants(text, {"g"}))[next(i for i in ids if i.endswith(":swap"))]
        self.assertIn("then true else", " ".join(swapped.split()))
        law = ratify.law_body(LAW)                       # the else branch stops before the next clause's `--@` lines
        swapped = dict(ratify.mutants(law, {"step"}))[next(i for i, _t in ratify.mutants(law, {"step"}) if i.endswith(":swap"))]
        self.assertIn("then x - 3 else x + 1\n", swapped)

    def test_python_mutants(self):
        src = "def f(a, b):\n    return 1 if a < 2 and b else 0\n"
        kinds = [k for _n, k, *_x in ratify.py_sites(ast.parse(src))]
        self.assertTrue({"cmp0", "andor", "drop0", "drop1", "inc", "dec", "swap"} <= set(kinds), kinds)
        for k, kind, *_x in ratify.py_sites(ast.parse(src)):
            compile(ratify.py_mutant(src, k, kind), "m", "exec")

    def test_python_mutants_of_numpy_and_or(self):
        """NumPy writes ∧ ∨ as & |: they are swapped, and each operand of a chain is dropped once."""
        src = "def f(a, b, c):\n    return (a | b | c) & 6\n"
        sites = ratify.py_sites(ast.parse(src))
        got = {}
        for k, kind, *_x in sites:
            ns = {}
            exec(ratify.py_mutant(src, k, kind), ns)    # noqa: S102 - our own source
            got.setdefault(kind.rstrip("01"), set()).add(ns["f"](1, 2, 4))
        self.assertEqual([k for _n, k, *_x in sites].count("bitandor"), 3)
        ns = {}
        exec(src, ns)                                   # noqa: S102
        self.assertEqual(ns["f"](1, 2, 4), 6)
        ids = [i for i, _k, _kind in ratify.reach_ids("x", sites)]
        self.assertEqual(len(ids), len(set(ids)), ids)
        self.assertTrue({"x:2:12:bitandor", "x:2:12:bitandor~2"} <= set(ids), ids)
        self.assertEqual(got["bitdrop"], {6, 2, 4, 7})  # drop 6 -> 7 · drop c -> 2 · drop a -> 6 · drop b -> 4 · drop the chain -> 6

    def test_chosen_functions_bring_nested_ones_and_the_constants_they_read(self):
        src = ("A, WIN, B = 1, 64, 2\nTWICE = WIN * 2\nOTHER = 5\n\n\ndef outer():\n    k = 7\n\n    def inner(x):\n"
               "        return x < TWICE\n    return inner\n")
        tree = ast.parse(src)
        self.assertEqual(ratify.py_chosen(tree, ["inner", "nope"])[:2], (["nope"], ["TWICE", "WIN"]))
        lines = {(line, kind) for _k, kind, line, _c in ratify.py_sites(tree, ["inner"])}
        self.assertEqual(lines, {(1, "inc"), (1, "dec"), (2, "inc"), (2, "dec"), (10, "cmp0")})
        self.assertEqual(len([s for s in ratify.py_sites(tree, ["inner"]) if s[2] == 1]), 2)    # 64, not 1 or 2

    def test_an_anchor_the_recording_host_could_not_read_does_not_stale_its_record(self):
        lines = {"anchor:a": "  anchor:a", "anchor:b": "ff  anchor:b", "laws/f": "ee  laws/f"}
        here = {"anchor:a": "dd  anchor:a", "anchor:b": "ff  anchor:b", "laws/f": "ee  laws/f"}
        self.assertEqual(ratify.unread_anchors(lines), ["anchor:a"])
        self.assertEqual(ratify.as_read_by(here, ["anchor:a"]), lines)
        self.assertNotEqual(ratify.as_read_by({**here, "anchor:b": "00  anchor:b"}, ["anchor:a"]), lines)

    def test_procedure_hashes_from_the_log(self):
        h = ratify.procedure_hashes(LIVE_PROCEDURE.parent / "RATIFY-LOG.md", ratify.load_settings()["version"])
        self.assertEqual(set(h), {"RATIFY.md", "ratify.toml"})

    def test_rank2_record_of_another_platform_is_not_verified_here(self):
        fx = Fixture()
        try:
            c = fx.ctx()
            ok, note = REAL_CURRENT(c, "fx:f/c99@plan9-mips", {"status": "pass"})
            self.assertIsNone(ok)
            self.assertIn("another platform", note)
        finally:
            fx.tmp.cleanup()

    def test_command_is_dispatched(self):
        self.assertEqual(ilk.main(["ilk.py", "ratify", "nowhere.ilk"]), 2)


class LiveProcedure(unittest.TestCase):
    """The live RATIFY.md and ratify.toml."""

    def test_version_agrees_and_the_log_has_both_hashes(self):
        ver = ratify.procedure_version(LIVE_PROCEDURE)
        self.assertEqual(ver, ratify.load_settings(LIVE_SETTINGS)["version"])
        h = ratify.procedure_hashes(LIVE_PROCEDURE.parent / "RATIFY-LOG.md", ver)
        for f in (LIVE_PROCEDURE, LIVE_SETTINGS):
            self.assertEqual(h.get(f.name), ratify.sha(f.read_bytes()), f"{f.name} changed without a RATIFY-LOG entry")


@unittest.skipUnless(lean_here(), "Lean (lake) not installed here")
class FullRun(Base):
    """Every gate with Lean. One full run is shared by the label and voiding tests."""

    @classmethod
    def setUpClass(cls):
        cls.fx = Fixture()
        cls.rc, cls.out = cls.fx.run()

    @classmethod
    def tearDownClass(cls):
        cls.fx.tmp.cleanup()

    def test_every_gate_passes_and_the_tool_says_what_it_lacks(self):
        rec = self.fx.record()
        self.assertEqual({g: v["status"] for g, v in rec["gates"].items() if g.startswith("G")},
                         dict.fromkeys([f"G{i}" for i in range(1, 8)], "pass"), self.out)
        if ratify.IMPLEMENTS < rec["procedure"]:
            self.assertEqual(self.rc, 3, self.out)
            self.assertEqual(rec["gates"]["procedure"]["status"], "not-run")
            self.assertEqual(self.fx.status()[0], "cross-checked")
        self.assertIn("rests on these words of the user", self.out)
        self.assertIn("said-nine (notes/2026-12-09-user.md:3): “Nine is the turning point.”", self.out)
        self.assertIn("reach: 8 rank-2 mutants, 4 killed by the golden check, 4 survived", self.out)
        self.assertIn("8 mutants: 8 killed, 0 survived, 0 did not compile", self.out)
        self.assertIn("pre of A and B agree on 110 scope points", self.out)

    def stamped(self):
        """A copy of the fixture ratified with IMPLEMENTS set to the procedure's version: the mechanism that stamps."""
        d = Path(tempfile.mkdtemp(prefix="ilk-stamp-"))
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copytree(self.fx.root, d, dirs_exist_ok=True)
        fx = Fixture.__new__(Fixture)
        fx.root, fx.pkg, fx.d = d, d / "fx.ilk", d / "fx.ilk/laws/f.ratify"
        fx.proc, fx.settings = d / "RATIFY.md", d / "ratify.toml"
        old, ratify.IMPLEMENTS = ratify.IMPLEMENTS, ratify.load_settings(fx.settings)["version"]
        try:
            rc, out = fx.run()
        finally:
            ratify.IMPLEMENTS = old
        self.assertEqual(rc, 0, out)
        return fx, out

    def test_can_stamp_ratified_v2(self):
        fx, out = self.stamped()
        ver = ratify.load_settings(fx.settings)["version"]
        first = (fx.pkg / "laws/f.ilk.lean").read_text().splitlines()[0]
        m = ratify.STATUS_RE.match(first)
        self.assertTrue(m and int(m.group(1)) == ver, first)
        rec = fx.record()
        self.assertEqual((rec["status"], rec["label"], rec["evidence"][:16]), ("pass", "ratified", m.group(3)))
        self.assertEqual(fx.status(), (f"ratified v{ver}", ""))
        mf = (fx.d / "MANIFEST").read_text()
        self.assertEqual(ratify.sha(mf)[:16], m.group(3))
        for key in ("procedure:RATIFY.md", "procedure:ratify.toml", "anchor:m:spec", "anchor:said-nine"):
            self.assertIn(key, mf)
        for line in mf.splitlines():
            h, path = line.split("  ", 1)
            if ":" not in path and path != "laws/f.ilk.lean":
                self.assertEqual(ratify.sha((fx.pkg / path).read_bytes()), h, path)
        # voiding: a law byte, an artifact, an anchor; a procedure change only says (current vN)
        (fx.pkg / "ref.py").write_text(REF + "# changed\n")
        self.assertEqual(fx.status()[0], "draft")
        (fx.pkg / "ref.py").write_text(REF)
        self.assertEqual(fx.status()[0], f"ratified v{ver}")
        fx.proc.write_text(fx.proc.read_text() + "\n")
        self.assertEqual(fx.status(), (f"ratified v{ver}", f"(current v{ver})"))

    def test_cross_checked_from_g1_and_g3_alone(self):
        fx = self.fresh()
        keep = {"anchors.toml", "scope.toml", "xcheck.py", "reach.toml", "golden.py", "capture.py"}
        for f in sorted(fx.d.rglob("*"), reverse=True):
            if f.is_file() and f.name not in keep:
                f.unlink()
        rc, out = fx.run()
        self.assertEqual(rc, 3, out)
        gates = fx.record()["gates"]
        self.assertEqual((gates["G1"]["status"], gates["G3"]["status"]), ("pass", "pass"), out)
        self.assertEqual({g: gates[g]["status"] for g in ("G2", "G4", "G5", "G6", "G7")},
                         dict.fromkeys(("G2", "G4", "G5", "G6", "G7"), "missing"))
        self.assertEqual(fx.record()["label"], "cross-checked")
        st, note = fx.status()
        self.assertEqual(st, "cross-checked")
        self.assertIn("missing G2, G4, G5, G6, G7", note)
        self.assertIn("highest label earned: cross-checked", out)

    def test_g2_compares_pre_and_refuses_a_disagreeing_b(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/draft-b.ilk.lean", lambda t: t.replace("n ≤ 20 ∧ m < 3", "n ≤ 20"))
        v = fx.gate("G2")
        self.assertTrue(v.ok, v.notes)
        self.assertIn("pre.2", ratify.only_in_a(fx.ctx()))
        self.assertTrue(any("assumption-only: pre.2" in n for n in v.notes), v.notes)
        fx = self.fresh()
        fx.edit("laws/f.ratify/draft-b.ilk.lean", lambda t: t.replace("x - 3", "x - 2"))
        v = fx.gate("G2")
        self.refuses(v, "draft B disagrees with rank 2")
        self.assertTrue(v.blocking)

    def test_g3_size_separation_stale_rank2_and_reach(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/scope.toml", lambda t: t.replace("m = [0, 1, 2, 3, 4]", "m = [0]").replace(
            "n = " + json.dumps(list(range(22))), "n = [0]"))
        self.refuses(fx.gate("G3"), "sizes m and n are never set apart")
        fx = self.fresh()
        fx.edit("../ledger.json", lambda t: t.replace('"current"', '"old"'))
        self.refuses(fx.gate("G3"), "stale")
        fx = self.fresh()
        fx.edit("laws/f.ratify/reach.toml", lambda t: t.split("\n[[survivor]]")[0] + "\n")
        self.refuses(fx.gate("G3"), "survives rank 2's golden check; reach.toml must name the clause")
        fx = self.fresh()
        fx.edit("laws/f.ilk.lean", lambda t: t.replace("m:drafted assume-fall", "m:drafted"))
        self.refuses(fx.gate("G3"), "step is reference-only")

    def test_g4_ends_and_tiers(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/capture.py", lambda t: t.replace("(20, 2)", "(19, 2)"))
        self.refuses(fx.gate("G4"), "no real call captured with n = 20")
        fx = self.fresh()
        fx.edit("laws/f.ratify/pre.toml", lambda t: t.replace('breaks = "true"', '[conjunct.tiers]\nc99 = "true"\naarch64 = "false"'))
        self.refuses(fx.gate("G4"), "only c99 of aarch64, c99 break(s) the law there")
        fx.edit("laws/f.ratify/pre.toml", lambda t: t.replace('aarch64 = "false"', 'aarch64 = "true"'))
        self.assertTrue(fx.gate("G4").ok)

    def test_g5_flips_reject_and_mutant_budget(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/mutants.toml", lambda t: t.replace("bits = 4", 'bits = 4\nflip = "x"'))
        self.refuses(fx.gate("G5"), "`flip` is the tool's")
        fx = self.fresh()
        fx.edit("laws/f.ratify/mutants.toml", lambda t: t.replace("{W} x = x + 1", "{W} x % 2 = (x + 1) % 2"))
        self.refuses(fx.gate("G5"), "single-bit changes still satisfy the law")
        fx = self.fresh()
        fx.edit("laws/f.ratify/reject.ilk.lean", lambda t: t.replace("Nat.succ_ne_zero 8", "Nat.succ_ne_zero 7"))
        self.refuses(fx.gate("G5"), "reject.ilk.lean")
        fx = self.fresh(budgets=(("mutants_min", 100), ("redteam_attacks_min", 3), ("redteam_minutes", 1)))
        self.refuses(fx.gate("G5"), "fewer than mutants_min = 100")

    def test_g5_a_survivor_needs_a_proof(self):
        law = LAW.replace("--@ climbs:", "--@ dead: m:in.1\ndef dead : Nat := 7\n\n--@ climbs:")
        fx = self.fresh(law=law)
        v = fx.gate("G5")
        self.refuses(v, "survives and mutants.toml gives no proof file")

    def test_a_failing_attack_is_kept_in_history(self):
        fx = self.fresh()
        (fx.d / "redteam" / "a1.py").write_text("import sys\nprint('found one')\nsys.exit(1)\n")
        rc, out = fx.run()
        self.assertEqual(rc, 1)
        self.assertIn("succeeded: the law is too weak", out)
        self.assertEqual(fx.status()[0], "cross-checked")
        (fx.d / "redteam" / "a1.py").write_text("import sys\nsys.exit(0)\n")
        rc, out = fx.run()
        self.assertIn("a blocking verdict of", out)


if __name__ == "__main__":
    unittest.main()
