"""Tests of `ilk ratify` on a small synthetic package (fixture built here: nothing of Mayaz). Stdlib only.
The refusals for missing or ill-formed artifacts and for G1 need no Lean; the full run and what depends on it skip where
Lean is absent (run on tosh). Run with the rest: python3 ilk/test_ilk.py"""
from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ilk  # noqa: E402
import prove  # noqa: E402
import ratify  # noqa: E402

# ratify.py implements procedure v1 (ratify.IMPLEMENTS). These tests exercise that mechanism against v1's own files,
# frozen in ilk/fixtures/ratify-v1/, so a later RATIFY.md does not change what they test. LiveProcedure, at the end,
# checks what holds of the live files. The swap is for the whole test process (test_ilk imports these classes).
LIVE_PROCEDURE, LIVE_SETTINGS = ratify.PROCEDURE, ratify.SETTINGS
ratify.PROCEDURE, ratify.SETTINGS = (HERE / "fixtures" / "ratify-v1" / n for n in ("RATIFY.md", "ratify.toml"))

LAW = """-- status: UNRATIFIED
/-! # Fixture law: a counter that climbs by one below `lim` and falls by three after it. -/

--@ lim: a-intent
def lim : Nat := 9

--@ step: a-ref a-intent
def step (x : Nat) : Nat := if x < lim then x + 1 else x - 3

--@ pre.1: a-intent
--@ pre.2: assume-bound
def pre (n : Nat) (m : Nat) : Prop :=
  n ≤ 20 ∧ m < 3

--@ law: a-intent up
def law : Prop := ∀ x, x ≤ 20 → step x ≤ 21
"""
DRAFT_B = """def lim : Nat := 9
def step (x : Nat) : Nat := if x ≥ lim then x - 3 else x + 1
def pre (n : Nat) (m : Nat) : Prop := n ≤ 20 ∧ m < 3
def law : Prop := ∀ x, x ≤ 20 → step x ≤ 21
"""
INTENT = "Steps climb by one below nine. They fall by three from nine on.\n"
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
print(json.dumps({"cases": 31}) if got == want else "DIFF"); sys.exit(0 if got == want else 1)
'''
MODELS = {"a": ("claude-fx", "anthropic"), "b": ("gpt-fx", "openai"), "back": ("gemini-fx", "google"),
          "judge": ("deepseek-fx", "deepseek"), "red": ("mistral-fx", "mistral")}


def front(role, session, brief, **extra):
    model, fam = MODELS[role]
    kv = {"model": model, "family": fam, "session": session, "date": "2026-12-09", "brief": brief, **extra}
    return "+++\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in kv.items()) + "+++\n"


def settings_file(dst):
    text = (ratify.SETTINGS).read_text()
    for k, v in (("mutants_min", 4), ("redteam_attacks_min", 3), ("redteam_minutes", 1)):
        text = re.sub(rf"^{k} = \d+", f"{k} = {v}", text, flags=re.M)
    dst.write_text(text)
    return dst


class Fixture:
    """tmp/fx.ilk with a law and a complete, passing set of artifacts, tmp/ledger.json, tmp/ratify.toml."""

    def __init__(self, law=LAW, scope_extra=(), dead=False):
        self.dead = dead
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.pkg = self.root / "fx.ilk"
        self.d = self.pkg / "laws" / "f.ratify"
        (self.d / "redteam").mkdir(parents=True)
        self.settings = settings_file(self.root / "ratify.toml")
        (self.pkg / "laws" / "f.ilk.lean").write_text(law)
        (self.pkg / "intent.md").write_text(INTENT)
        (self.pkg / "up.txt").write_text("upstream\n")
        (self.pkg / "ref.py").write_text("def ref(x): return x + 1 if x < 9 else x - 3\n")
        sha = ratify.sha
        (self.d / "anchors.toml").write_text(f"""[drafter]
model = "claude-fx"
family = "anthropic"
session = "s-a"
date = "2026-12-09"

[[anchor]]
id = "up"
rank = 1
path = "up.txt"
sha256 = "{sha((self.pkg / 'up.txt').read_bytes())}"
covers = "the whole thing"

[[anchor]]
id = "a-ref"
rank = 2
path = "ref.py"
sha256 = "{sha((self.pkg / 'ref.py').read_bytes())}"

[[anchor]]
id = "a-intent"
rank = 3
file = "intent.md"
quote = "Steps climb by one below nine."
sha256 = "{sha(INTENT.encode())}"

[[anchor]]
id = "assume-bound"
rank = 4
assume = true
why = "keeps the second argument small"
bears = ["G4"]
""")
        ledger = {"cells": {"fx:f/c99@linux-x": {"status": "pass"}}, "history": []}
        (self.root / "ledger.json").write_text(json.dumps(ledger))
        self.rest(scope_extra)

    def ctx(self):
        return ratify.Ctx(self.pkg, "f", ratify.load_settings(self.settings), ratify.gate_table(), ilk)

    def rest(self, scope_extra=()):
        c = self.ctx()
        ratify.generate(c)
        brief = ratify.sha(c.file("brief.md").read_bytes())
        d = self.d
        (d / "scope.toml").write_text('[sets]\nall = ' + json.dumps(list(range(0, 40)) + list(scope_extra))
                                      + '\n[domain]\nall = [0, 100]\n[rank2]\nledger = ["fx:f/c99@linux-x"]\n')
        (d / "xcheck.py").write_text(XCHECK % {"ilk": str(HERE)})
        (d / "pre.toml").write_text('''[capture]
command = "printf '%s\\\\n' '{\\"pred\\":\\"pre\\",\\"args\\":\\"3 1\\"}'"

[[witness]]
pred = "pre"
args = "3 1"

[[conjunct]]
id = "pre.2"
violates = "3 5"
breaks = "true"
''')
        (d / "mutants.toml").write_text('''seed = 1
reference = [%s]

[supersede]
law = "∀ x : Nat, x < 5 → {W} x = x + 1"
word = "fun (x : Nat) => x + 1"
flip = "fun (w : Nat → Nat) (a x : Nat) => if x = a then w x + 1 else w x"
cells = [0, 1, 2, 3, 4]
''' % ('"dead"' if self.dead else '"lim", "step"'))
        (d / "draft-b.ilk.lean").write_text(front("b", "s-b", brief) + DRAFT_B + ("def dead : Nat := 7\n" if self.dead else ""))
        (d / "equiv.toml").write_text(front("b", "s-b", brief) + '''[[def]]
name = "lim"
method = "scope"

[[def]]
name = "step"
method = "scope"
distinguishing = [7]
settled_by = "a-ref"
''' + ('[[def]]\nname = "dead"\nmethod = "scope"\n' if self.dead else ""))
        stripped = ratify.sha(c.file("g6-law-stripped.ilk.lean").read_bytes())
        (d / "back.md").write_text(front("back", "s-c", brief, input=stripped)
                                   + "The counter goes up by one until it reaches nine, then drops by three.\n")
        back, sents = ratify.sha((d / "back.md").read_bytes()), ratify.sha((d / "g6-sentences.md").read_bytes())
        j = f'back = "{back}"\nsentences = "{sents}"\n'
        j += "".join(f'[[sentence]]\nid = "{i}"\nverdict = "covered"\n' for i, _ in ratify.sentences(c))
        j += "".join(f'[[clause]]\nname = "{n}"\nverdict = "intended"\n' for n in ratify.parse_law(c.text)["clauses"])
        (d / "judge.toml").write_text(front("judge", "s-d", brief) + j)
        (d / "redteam" / "a1.py").write_text("import sys\nsys.exit(0)\n")
        (d / "redteam.toml").write_text(front("red", "s-e", brief, minutes=5) + "".join(
            f'[[attack]]\nid = "a{i}"\ncommand = "python3 {{dir}}/redteam/a1.py"\n' for i in range(3)))

    def edit(self, rel, fn, regen=False):
        """Edit a file; `regen`: the anchors changed, so rewrite the agent files for the new brief."""
        f = self.pkg / rel
        f.write_text(fn(f.read_text()))
        if regen:
            self.rest()

    def run(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = ratify.run(self.pkg, ["f"], ilk, self.settings)
        return rc, out.getvalue()

    def record(self):
        return json.loads((self.root / "ledger.json").read_text())["cells"].get("fx:f/law@ratify")

    def status(self):
        return prove.law_status(self.pkg, "f")


def lean_here():
    return bool(prove.find_tool("lake"))


class RefusesWithoutLean(unittest.TestCase):
    """Each missing or ill-formed artifact, and each G1 failure, is refused before anything runs."""

    def setUp(self):
        self.fx = Fixture()
        self.addCleanup(self.fx.tmp.cleanup)

    def refused(self, *needles, rc_want=1):
        rc, out = self.fx.run()
        self.assertEqual(rc, rc_want, out)
        for n in needles:
            self.assertIn(n, out)
        rec = self.fx.record()
        self.assertEqual(rec["status"], "fail" if rc_want == 1 else "incomplete")
        self.assertNotIn("ratified", self.fx.status()[0])
        self.assertFalse((self.fx.d / "MANIFEST").exists())
        self.assertEqual((self.fx.pkg / "laws/f.ilk.lean").read_text().splitlines()[0], "-- status: UNRATIFIED")
        return out

    def test_each_missing_artifact_is_listed_not_fatal(self):
        names = ["anchors.toml", "draft-b.ilk.lean", "equiv.toml", "scope.toml", "xcheck.py", "pre.toml",
                 "mutants.toml", "back.md", "judge.toml", "redteam.toml", "redteam/a1.py"]
        for n in names:
            with self.subTest(n):
                fx = Fixture()
                self.addCleanup(fx.tmp.cleanup)
                self.fx = fx
                (fx.d / n).unlink()
                out = self.refused(f"missing artifact {n.replace('a1.py', '*.py')}", rc_want=3)
                gate = next(g["id"] for g in ratify.gate_table() if n.replace("a1.py", "*.py") in g["artifacts"])
                self.assertEqual(self.fx.record()["gates"][gate]["status"], "missing")
                if gate != "G1":
                    self.assertEqual(self.fx.record()["gates"]["G1"]["status"], "pass", out)

    def test_missing_front_matter(self):
        self.fx.edit("laws/f.ratify/back.md", lambda t: t.partition("+++\n")[2].partition("+++\n")[2])
        self.refused("back.md has no front matter")

    def test_front_matter_lacks_a_key(self):
        self.fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('session = "s-d"\n', ""))
        self.refused("judge.toml front matter lacks session")

    def test_declared_family_must_match_the_model(self):
        self.fx.edit("laws/f.ratify/redteam.toml", lambda t: t.replace('family = "mistral"', 'family = "anthropic"', 1))
        self.refused("redteam.toml says family anthropic but model mistral-fx is mistral")

    def test_stale_brief(self):
        self.fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace("the whole thing", "everything else"))
        self.refused("written from another brief")

    def test_families_must_differ(self):
        self.fx.edit("laws/f.ratify/draft-b.ilk.lean", lambda t: t.replace('"gpt-fx"', '"claude-fx"').replace('"openai"', '"anthropic"'))
        self.refused("same-family: draft B and drafter A are both family anthropic", rc_want=3)
        self.assertEqual(self.fx.record()["gates"]["G2"]["status"], "same-family")
        self.fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('"deepseek-fx"', '"gemini-fx"').replace('"deepseek"', '"google"'))
        self.refused("same-family: judge and back-translator are both family google", rc_want=3)
        self.assertEqual(self.fx.record()["gates"]["G6"]["status"], "same-family")

    def test_sessions_must_differ(self):
        self.fx.edit("laws/f.ratify/redteam.toml", lambda t: t.replace("s-e", "s-a"))
        self.refused("drafter A and red team share session s-a")

    def test_anchor_hash_mismatch_and_missing_quote(self):
        self.fx.edit("ref.py", lambda t: t + "# changed\n")
        self.refused("sha256 of ref.py")
        self.fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace("Steps climb by one below nine.", "Not in the file."), regen=True)
        self.refused("does not occur verbatim")

    def test_clause_without_citation_and_unknown_anchor(self):
        self.fx.edit("laws/f.ilk.lean", lambda t: t.replace("--@ lim: a-intent\n", ""))
        self.refused("clause lim has no `--@ lim: <anchor>` line")
        self.fx.edit("laws/f.ilk.lean", lambda t: t.replace("def lim", "--@ lim: nope\ndef lim"))
        self.refused("cites unknown anchors nope")

    def test_assumption_only_clause_must_be_in_its_gate_artifact(self):
        self.fx.edit("laws/f.ratify/pre.toml", lambda t: t.replace("pre.2", "pre.9"))
        self.refused("assumption-only clause pre.2 is not in the artifacts of G4")

    def test_tier_anchor_only_in_its_tier_precondition(self):
        self.fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace('bears = ["G4"]', 'bears = ["G4"]\ntier = "a64"'), regen=True)
        self.refused("tier anchor assume-bound, allowed only in pre_a64")

    def test_anchor_may_not_point_into_laws(self):
        self.fx.edit("laws/f.ratify/anchors.toml", lambda t: t.replace('path = "ref.py"', 'path = "laws/f.ilk.lean"'), regen=True)
        self.refused("may not point into laws/")

    def test_no_upstream_needs_a_second_judge(self):
        self.fx.edit("laws/f.ratify/anchors.toml", lambda t: re.sub(r'\[\[anchor\]\]\nid = "up".*?\n\n', "", t, flags=re.S), regen=True)
        self.fx.edit("laws/f.ilk.lean", lambda t: t.replace("a-intent up", "a-intent"))
        self.refused("missing artifact judge-2.toml")

    def test_gate_unknown_to_the_tool_is_refused(self):
        gates = self.fx.ctx().gates + [{"id": "G9", "name": "New", "kind": "M", "artifacts": []}]
        c = ratify.Ctx(self.fx.pkg, "f", ratify.load_settings(self.fx.settings), gates, ilk)
        if not lean_here():
            self.skipTest("G9 is only reached after G3-G5 ran (needs Lean)")
        ok, v = ratify.ratify(c)
        self.assertFalse(ok)
        self.assertIn("no such gate", v["G9"].notes[0])


class TableAndMachinery(unittest.TestCase):
    def test_gate_table_and_version_come_from_the_procedure(self):
        gates = ratify.gate_table()
        self.assertEqual([g["id"] for g in gates], [f"G{i}" for i in range(1, 8)])
        self.assertEqual({g["id"] for g in gates if g["kind"] == "A"}, {"G2", "G6", "G7"})
        self.assertEqual(dict((g["id"], g["artifacts"]) for g in gates)["G7"], ["redteam.toml", "redteam/*.py"])
        self.assertEqual(ratify.procedure_version(), ratify.load_settings()["version"])

    def test_clauses_and_conjuncts(self):
        law = ratify.parse_law(LAW)
        self.assertEqual(law["clauses"], ["lim", "step", "pre.1", "pre.2", "law"])
        self.assertEqual(ratify.top_split("a ∧ (b ∧ c) ∧ d"), ["a", "(b ∧ c)", "d"])

    def test_old_status_forms_are_unratified(self):
        fx = Fixture()
        self.addCleanup(fx.tmp.cleanup)
        fx.edit("laws/f.ilk.lean", lambda t: t.replace("UNRATIFIED", "RATIFIED 2026-12-09 sha256:0123456789abcdef", 1))
        self.assertEqual(fx.status(), ("draft", "old status form: run ilk ratify"))

    def test_command_is_dispatched(self):
        fx = Fixture()
        self.addCleanup(fx.tmp.cleanup)
        (fx.d / "pre.toml").unlink()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = ilk.main(["ilk.py", "ratify", str(fx.pkg), "--col", "f"])
        self.assertIn(rc, (1, 3), out.getvalue())          # the real budgets (not the fixture's) refuse G5/G7 with Lean
        self.assertIn("G4: missing", out.getvalue())
        self.assertEqual(ilk.main(["ilk.py", "ratify", str(fx.pkg)]), 2)


class LiveProcedure(unittest.TestCase):
    """The live RATIFY.md and ratify.toml (not the frozen v1 the other tests use)."""

    def test_version_agrees_and_the_log_has_both_hashes(self):
        ver = ratify.procedure_version(LIVE_PROCEDURE)
        self.assertEqual(ver, ratify.load_settings(LIVE_SETTINGS)["version"])
        log = (LIVE_PROCEDURE.parent / "RATIFY-LOG.md").read_text()
        entries = re.findall(r"^## v(\d+)[^\n]*\n(.*?)(?=^## v|\Z)", log, flags=re.M | re.S)
        last_ver, body = entries[-1]                    # RATIFY.md: every byte change needs an entry with both hashes
        self.assertEqual(int(last_ver), ver)
        for f in (LIVE_PROCEDURE, LIVE_SETTINGS):
            self.assertIn(f"sha256:`{ratify.sha(f.read_bytes())}`", body, f"{f.name} changed without a RATIFY-LOG entry")

    def test_a_procedure_ahead_of_the_tool_is_never_stamped(self):
        if ratify.procedure_version(LIVE_PROCEDURE) == ratify.IMPLEMENTS:
            self.skipTest("ratify.py implements the live procedure")
        fx = Fixture()
        self.addCleanup(fx.tmp.cleanup)
        live = fx.root / "live.toml"
        live.write_text(LIVE_SETTINGS.read_text())
        frozen, ratify.PROCEDURE = ratify.PROCEDURE, LIVE_PROCEDURE
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = ratify.run(fx.pkg, ["f"], ilk, live, LIVE_PROCEDURE)
        finally:
            ratify.PROCEDURE = frozen
        self.assertEqual(rc, 1)
        self.assertIn(f"implements procedure v{ratify.IMPLEMENTS}", out.getvalue())
        self.assertTrue((fx.pkg / "laws" / "f.ilk.lean").read_text().startswith(ratify.UNRATIFIED))


@unittest.skipUnless(lean_here(), "Lean (lake) not installed here")
class FullRun(unittest.TestCase):
    """The machine gates and replays, with Lean. One passing run is shared by the voiding tests."""

    @classmethod
    def setUpClass(cls):
        cls.fx = Fixture()
        cls.rc, cls.out = cls.fx.run()

    @classmethod
    def tearDownClass(cls):
        cls.fx.tmp.cleanup()

    def test_ratifies_and_records(self):
        self.assertEqual(self.rc, 0, self.out)
        fx = self.fx
        first = (fx.pkg / "laws/f.ilk.lean").read_text().splitlines()[0]
        m = ratify.STATUS_RE.match(first)
        self.assertTrue(m, first)
        rec = fx.record()
        self.assertEqual(rec["status"], "pass")
        self.assertEqual(rec["evidence"][:16], m.group(3))
        self.assertEqual(rec["procedure"], 1)
        self.assertEqual(set(rec["gates"]), {"G1", "G2", "G3", "G4", "G5", "G6", "G7", "procedure"} - ({"procedure"} if ratify.IMPLEMENTS == rec["procedure"] else set()))
        self.assertEqual(fx.status(), ("ratified v1", ""))
        mf = (fx.d / "MANIFEST").read_text()
        self.assertEqual(ratify.sha(mf)[:16], m.group(3))
        for line in mf.splitlines():              # `sha256sum -c` format, package-relative, sorted
            h, path = line.split("  ", 1)
            if not path.startswith("anchor:") and path != "laws/f.ilk.lean":
                self.assertEqual(ratify.sha((fx.pkg / path).read_bytes()), h, path)
        self.assertIn("anchor:up", mf)
        self.assertEqual(mf.splitlines(), sorted(mf.splitlines(), key=lambda s: s.split("  ", 1)[1]))

    def voided(self, mutate, needle, label="draft"):
        d = Path(tempfile.mkdtemp(prefix="ilk-void-"))
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copytree(self.fx.root, d, dirs_exist_ok=True)
        pkg = d / "fx.ilk"
        self.assertEqual(prove.law_status(pkg, "f")[0], "ratified v1")
        mutate(pkg)
        st, note = prove.law_status(pkg, "f")
        self.assertEqual(st, label)
        self.assertIn(needle, note)

    def test_voided_by_a_change_to_the_law(self):
        self.voided(lambda p: (p / "laws/f.ilk.lean").write_text((p / "laws/f.ilk.lean").read_text().replace("x + 1", "x + 2")),
                    "laws/f.ilk.lean")

    def test_a_comment_change_voids_too(self):
        self.voided(lambda p: (p / "laws/f.ilk.lean").write_text((p / "laws/f.ilk.lean").read_text() + "-- note\n"),
                    "laws/f.ilk.lean")

    def test_voided_by_any_artifact(self):
        for rel in ("laws/f.ratify/judge.toml", "laws/f.ratify/redteam/a1.py", "laws/f.ratify/xcheck.py",
                    "laws/f.ratify/brief.md"):
            with self.subTest(rel):
                self.voided(lambda p, rel=rel: (p / rel).write_text((p / rel).read_text() + "\n"), rel)

    def test_voided_by_an_anchor_file_and_a_new_artifact(self):
        self.voided(lambda p: (p / "ref.py").write_text("changed\n"), "anchor:a-ref")
        self.voided(lambda p: (p / "laws/f.ratify/extra.md").write_text("x\n"), "extra.md")
        self.voided(lambda p: (p / "laws/f.ratify/MANIFEST").unlink(), "MANIFEST missing", "cross-checked")

    def test_voided_by_a_failing_or_missing_ledger_record(self):
        def drop(p):
            f = p.parent / "ledger.json"
            led = json.loads(f.read_text())
            led["cells"]["fx:f/law@ratify"]["status"] = "fail"
            f.write_text(json.dumps(led))
        self.voided(drop, "no passing ledger record", "cross-checked")
        self.voided(lambda p: (p.parent / "ledger.json").write_text('{"cells": {}, "history": []}'), "no passing ledger record")

    def test_an_older_procedure_shows_its_version(self):
        d = Path(tempfile.mkdtemp(prefix="ilk-ver-"))
        self.addCleanup(shutil.rmtree, d, True)
        shutil.copytree(self.fx.root, d, dirs_exist_ok=True)
        st = ratify.law_label(d / "fx.ilk", "f", {**ratify.load_settings(), "version": 2})
        self.assertEqual(st, ("ratified v1", "(current v2)"))

    def fresh(self, **kw):
        fx = Fixture(**kw)
        self.addCleanup(fx.tmp.cleanup)
        return fx

    def test_cross_checked_from_g1_and_g3_alone(self):
        fx = self.fresh()
        keep = {"anchors.toml", "scope.toml", "xcheck.py", "brief.md", "g6-law-stripped.ilk.lean", "g6-sentences.md"}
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

    def test_a_failing_attack_means_the_law_is_too_weak(self):
        fx = self.fresh()
        (fx.d / "redteam" / "a1.py").write_text("import sys\nprint('found one')\nsys.exit(1)\n")
        rc, out = fx.run()
        self.assertEqual(rc, 1)
        self.assertIn("attack a0 succeeded: the law is too weak", out)
        self.assertEqual(fx.status()[0], "cross-checked")     # G3 passed; the red team refused
        self.assertIn("missing", fx.status()[1])

    def test_a_survivor_not_proved_equivalent_is_a_finding(self):
        law = LAW.replace("--@ law:", "--@ dead: a-intent\ndef dead : Nat := 7\n\n--@ law:")
        fx = self.fresh(law=law, dead=True)
        rc, out = fx.run()
        self.assertEqual(rc, 1, out)
        self.assertIn("survives and mutants.toml does not prove it equivalent", out)

    def test_a_contradicted_sentence_blocks(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/judge.toml", lambda t: t.replace('verdict = "covered"', 'verdict = "contradicted"', 1))
        rc, out = fx.run()
        self.assertEqual(rc, 1)
        self.assertIn("is contradicted", out)

    def test_a_scope_that_misses_a_literal_boundary_is_refused(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/scope.toml", lambda t: re.sub(r"all = \[.*\]", "all = [0, 1, 2]", t, count=1))
        rc, out = fx.run()
        self.assertEqual(rc, 1)
        self.assertIn("literal 9: no scope set holds 8..10", out)

    def test_a_precondition_witness_that_fails_is_refused(self):
        fx = self.fresh()
        fx.edit("laws/f.ratify/pre.toml", lambda t: t.replace('args = "3 1"', 'args = "3 7"'))
        rc, out = fx.run()
        self.assertEqual(rc, 1)
        self.assertIn("does not satisfy the precondition", out)


if __name__ == "__main__":
    unittest.main()
