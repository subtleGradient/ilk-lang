"""Tests for the honest-label ladder (labels.toml, labels.py): stdlib only, no Lean, no native build.

    python3 ilk/test_labels.py"""
from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ilk  # noqa: E402
import labels  # noqa: E402
import prove  # noqa: E402
import ratify  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
PLACEHOLDER_LAW = "-- status: UNRATIFIED\ndef worked_example : Prop := (1 + 1 = 2)\n"
CELL_LAW = ("-- status: UNRATIFIED\ndef functional : Prop := True\ndef footprint : Prop := True\n")
REAL_LAW = ("-- status: UNRATIFIED\n/- the proof mentions words in a comment only -/\n"
            "def functional : Prop := Ilk.Holds words 0\ndef footprint : Prop := Ilk.Holds words 1\n")


def package(law_text, proof_text="theorem worked_example_proof : worked_example := rfl\n", col="f"):
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    pkg = root / "fx.ilk"
    (pkg / "laws").mkdir(parents=True)
    (pkg / "impl" / "aarch64").mkdir(parents=True)
    (pkg / "laws" / f"{col}.ilk.lean").write_text(law_text)
    (pkg / "impl" / "aarch64" / f"{col}.ilk.lean").write_text(proof_text)
    return tmp, root, pkg


class Ladder(unittest.TestCase):
    def test_one_source(self):
        self.assertEqual(ratify.LADDER, labels.law_ladder())
        self.assertEqual(labels.law_ladder(), ["draft", "cross-checked", "ratified"])
        self.assertEqual(labels.cell_ladder(), ["built", "sampled", "swept", "golden", "bounded", "footprint-proved", "proved"])
        for rung in labels.load()["cell"] + labels.load()["law"]:
            self.assertTrue(rung["standard"] and rung["evidence"])

    def test_agents_md_points_at_the_file_and_names_every_rung(self):
        text = (REPO / "AGENTS.md").read_text()
        self.assertIn("ilk/labels.toml", text)
        for lab in labels.cell_ladder() + labels.law_ladder():
            self.assertIn(f"`{lab}", text, lab)   # `ratified vN` is written with its version


class Earning(unittest.TestCase):
    NOW = {"rand": "r1", "empty": "e1"}                     # the checks the cell needs, at their versions now
    REC = {"status": "pass", "hash": "h1", "checks": NOW, "evidence": ["rand 16: L ∈ {1}  [6 cases]"]}
    B = {"version": "b1", "harness": "x"}

    def test_highest_and_missing(self):
        top, missing, note = labels.earn_cell(self.REC, "h1", checks=self.NOW)
        self.assertEqual((top, note), ("sampled", ""))
        self.assertEqual(missing, ["swept", "golden", "bounded", "footprint-proved", "proved"])

    def test_nothing_run_is_built(self):
        self.assertEqual(labels.earn_cell(None, None)[0], "built")

    def test_stale_record_earns_nothing(self):
        top, _m, note = labels.earn_cell(self.REC, "other", checks=self.NOW)
        self.assertEqual(top, "built")
        self.assertIn("older files", note)

    def test_failed_record_earns_nothing(self):
        self.assertEqual(labels.earn_cell({**self.REC, "status": "fail"}, "h1", checks=self.NOW)[0], "built")

    def test_bounded_needs_the_current_hash(self):
        entry = {"status": "pass", "hash": "h1", "check": self.B, "count": 5, "domain": "d"}

        def top(**kw):
            return labels.earn_cell({**self.REC, "bounded": {**entry, **kw}}, "h1", checks=self.NOW, bounded=self.B)[0]
        self.assertEqual(top(), "bounded")
        self.assertEqual(top(hash="old"), "sampled")
        self.assertEqual(top(check={**self.B, "version": "b0"}), "sampled", "the shared harness changed")
        self.assertEqual(top(check={**self.B, "harness": "y"}), "sampled", "the column's harness changed")
        self.assertEqual(top(check=None), "sampled")

    def test_a_record_naming_no_checks_earns_nothing(self):
        for rec in ({k: v for k, v in self.REC.items() if k != "checks"}, {**self.REC, "checks": {}}):
            for verified in (True, False):
                top, _m, note = labels.earn_cell(rec, "h1", checks=self.NOW, verified=verified)
                self.assertEqual(top, "built")
                self.assertIn("names no checks", note)
        self.assertEqual(labels.earn_cell(self.REC, "h1")[0], "built", "a caller that can't say what is current")

    def test_a_new_check_is_missing_and_voids_nothing(self):
        was = labels.earn_cell(self.REC, "h1", checks=self.NOW)
        now = labels.earn_cell(self.REC, "h1", checks={**self.NOW, "dummy": "d1"})
        self.assertEqual((now[0], now[2]), (was[0], was[2]))
        self.assertEqual(now[1], was[1] + ["check dummy (not run)"])

    def test_a_changed_check_voids_what_rested_on_it(self):
        rec = {**self.REC, "checks": {**self.NOW, "exh": "x1"}, "evidence": [*self.REC["evidence"], "exh f32 finite: all"]}
        now = {**self.NOW, "exh": "x1"}
        self.assertEqual(labels.earn_cell(rec, "h1", checks=now)[0], "swept")
        for verified in (True, False):                          # versions are the same on every host
            top, missing, _ = labels.earn_cell(rec, "h1", checks={**now, "exh": "x2"}, verified=verified)
            self.assertEqual(top, "sampled")
            self.assertIn("swept", missing)
            self.assertIn("check exh (changed since its run)", missing)
        top, missing, _ = labels.earn_cell(rec, "h1", checks={**now, "rand": "r2"})
        self.assertEqual(top, "swept")                          # the sweep still stands; the drawn cases don't
        self.assertIn("sampled", missing)

    def test_proved_against_an_unratified_law_says_so(self):
        top = labels.earn_cell(self.REC, "h1", {"proof-footprint", "proof-functional"}, "draft", checks=self.NOW)[0]
        self.assertEqual(top, "proved (draft law)")
        self.assertEqual(labels.earn_cell(self.REC, "h1", {"proof-functional"}, "ratified v1".split()[0])[0], "proved")
        self.assertEqual(labels.earn_cell(self.REC, "h1", {"proof-functional"}, "ratified v2")[0], "proved")
        self.assertEqual(labels.earn_cell(self.REC, "h1", {"proof-footprint"})[0], "footprint-proved")

    def test_other_platform_is_marked_unverified(self):
        top, _m, note = labels.earn_cell(self.REC, None, verified=False, checks=self.NOW)
        self.assertEqual(top, "sampled")
        self.assertIn("unverified", note)


class PlaceholderProof(unittest.TestCase):
    def test_placeholder_earns_nothing(self):
        tmp, root, pkg = package(PLACEHOLDER_LAW)
        with tmp:
            rec = labels.proof_record(pkg, "f", "aarch64", "draft", lean_ok=True)
            self.assertEqual(rec["status"], "pass")           # Lean accepted it ...
            self.assertEqual(rec["earns"], [])                # ... and it earns nothing
            self.assertFalse(rec["laws"]["worked_example"]["about_cell"])
            kinds, note = labels.proof_earns(pkg, "f", "aarch64", rec)
            self.assertEqual(kinds, set())
            self.assertIn("placeholder", note)
            top = labels.earn_cell({"status": "pass", "hash": "h", "checks": {"rand": "r"}, "evidence": ["rand 1: x"]}, "h", kinds,
                                   checks={"rand": "r"})[0]
            self.assertEqual(top, "sampled")                  # the cell keeps what it had

    def test_a_law_named_functional_that_ignores_the_cell_earns_nothing(self):
        tmp, root, pkg = package(CELL_LAW, "theorem functional_proof : functional := trivial\n"
                                           "theorem footprint_proof : footprint := trivial\n")
        with tmp:
            rec = labels.proof_record(pkg, "f", "aarch64", "draft", lean_ok=True)
            self.assertEqual(rec["earns"], [])

    def test_words_in_the_statement_earn_the_rungs(self):
        tmp, root, pkg = package(REAL_LAW, "theorem functional_proof : functional := sorry_free\n"
                                           "theorem footprint_proof : footprint := sorry_free\n")
        with tmp:
            rec = labels.proof_record(pkg, "f", "aarch64", "draft", lean_ok=True)
            self.assertEqual(sorted(rec["earns"]), ["proof-footprint", "proof-functional"])
            self.assertEqual(labels.proof_earns(pkg, "f", "aarch64", rec)[0], {"proof-footprint", "proof-functional"})
            self.assertEqual(labels.proof_record(pkg, "f", "aarch64", "draft", lean_ok=False)["earns"], [])

    def test_law_tier_earns_the_rungs_of_the_shapes_it_applies_only_if_the_run_returns(self):
        shapes = "-- status: UNRATIFIED\ndef footprint (n : Nat) : Prop := n = n\ndef functional (n : Nat) : Prop := n = n\n"
        returning = ("def law_aarch64 : Prop :=\n  ∀ s₀, ∃ n s₁ log, Returns { code := Cell.FxFAarch64.words } s₀ n s₁ log ∧\n"
                     "    footprint n  -- functional is not claimed\n")
        conditional = ("def law_aarch64 : Prop :=\n  ∀ s₀ n s₁ log, Returns { code := Cell.FxFAarch64.words } s₀ n s₁ log →\n"
                       "    footprint n ∧ functional n\n")
        for tier_law, want in ((returning, ["proof-footprint"]), (conditional, [])):
            tmp, root, pkg = package(shapes, "theorem law_aarch64_proof : law_aarch64 := x\n")
            with tmp:
                (pkg / "laws" / "f.aarch64.ilk.lean").write_text(tier_law)
                rec = labels.proof_record(pkg, "f", "aarch64", "draft", lean_ok=True)
                self.assertTrue(rec["laws"]["law_aarch64"]["about_cell"])
                self.assertEqual(rec["earns"], want)
                self.assertEqual(labels.proof_earns(pkg, "f", "aarch64", rec)[0], set(want))
                self.assertEqual(labels.proof_record(pkg, "f", "aarch64", "draft", lean_ok=False)["earns"], [])

    def test_comment_mentions_do_not_count(self):
        body = labels.law_bodies("/- words Holds -/\ndef a : Prop := True -- words\n")["a"]
        self.assertFalse(labels.about_cell(body, "example : fx.f.a := a_proof", ["words", "Holds"]))

    def test_a_proof_record_for_other_files_earns_nothing(self):
        tmp, root, pkg = package(REAL_LAW, "theorem functional_proof : functional := x\n")
        with tmp:
            rec = labels.proof_record(pkg, "f", "aarch64", "draft", lean_ok=True)
            (pkg / "impl" / "aarch64" / "f.ilk.lean").write_text("theorem functional_proof : functional := y\n")
            kinds, note = labels.proof_earns(pkg, "f", "aarch64", rec)
            self.assertEqual(kinds, set())
            self.assertIn("other files", note)

    def test_prove_report_never_says_proved_for_a_placeholder(self):
        tmp, root, pkg = package(PLACEHOLDER_LAW)
        with tmp:
            (root / "ledger.json").write_text(json.dumps({"cells": {}, "history": []}))
            line = prove.report(pkg, "f", "aarch64", ["worked_example"], "draft", True)
            self.assertIn("earns: nothing", line)
            self.assertNotRegex(line, r"earns: (footprint-)?proved")
            led = json.loads((root / "ledger.json").read_text())
            self.assertEqual(led["cells"]["fx:f/aarch64@proof"]["earns"], [])

    def test_prove_report_writes_no_ledger_unless_one_sits_beside_the_package(self):
        tmp, root, pkg = package(PLACEHOLDER_LAW)
        with tmp:
            prove.report(pkg, "f", "aarch64", ["worked_example"], "draft", True)
            self.assertFalse((root / "ledger.json").exists())


class ProofRecords(unittest.TestCase):
    """prove.py, "Proof records": the identity, reuse, the platform rule, and what a proof never replaces."""
    PROOF = "theorem functional_proof : functional := x\n"

    def setUp(self):
        tmp, self.root, self.pkg = package(REAL_LAW, self.PROOF)
        self.addCleanup(tmp.cleanup)
        self.lean = self.root / "lean"                     # a private copy of every Lean-side input
        for f in prove.lib_files() + [prove.LEAN_DIR / n for n in ("lakefile.toml", "lean-toolchain", "subset.toml",
                                                                   "SUBSET.md", "ADMISSIONS.md")]:
            to = self.lean / f.relative_to(prove.LEAN_DIR)
            to.parent.mkdir(parents=True, exist_ok=True)
            to.write_bytes(f.read_bytes())
        self.gate = self.root / "gate"
        self.gate.mkdir()
        for n in ("prove.py", "subset_gate.py", "labels.py"):
            (self.gate / n).write_bytes((labels.HERE / n).read_bytes())
        for obj, attr, val in ((prove, "LEAN_DIR", self.lean), (labels, "HERE", self.gate)):
            p = mock.patch.object(obj, attr, val)
            p.start()
            self.addCleanup(p.stop)
        self.rec = labels.proof_record(self.pkg, "f", "aarch64", "draft", lean_ok=True)
        self.ledger = self.root / "ledger.json"
        self.ledger.write_text(json.dumps({"cells": {"fx:f/aarch64@proof": self.rec}, "history": []}))

    def prove(self, lake=None, **kw):
        """`ilk prove` on a host where Lean is `lake` (None: absent)."""
        out = io.StringIO()
        with mock.patch.object(prove, "find_tool", lambda n: lake), contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            return prove.run(self.pkg, **kw), out.getvalue()

    def test_an_edit_to_any_input_voids_the_record_and_names_it(self):
        edits = {"text": [self.pkg / "laws/f.ilk.lean", self.pkg / "impl/aarch64/f.ilk.lean"],
                 "library": [self.lean / "IlkLean/A64/Sem.lean", self.lean / "IlkLean/A64/Decode.lean", self.lean / "lakefile.toml"],
                 "subset": [self.lean / n for n in ("subset.toml", "SUBSET.md", "ADMISSIONS.md")],
                 "toolchain": [self.lean / "lean-toolchain"],
                 "gate": [self.gate / "prove.py", self.gate / "subset_gate.py", self.gate / "labels.py"]}
        self.assertEqual(set(edits), set(labels.PROOF_PARTS))
        self.assertTrue(prove.reusable(self.pkg, "f", "aarch64"))
        for part, files in edits.items():
            for f in files:
                was = f.read_bytes()
                f.write_bytes(was + b"\n-- edited\ndef extra := 1\n")
                kinds, note = labels.proof_earns(self.pkg, "f", "aarch64", self.rec)
                self.assertEqual(kinds, set(), f)
                self.assertIn(labels.PROOF_PARTS[part], note)
                self.assertEqual(prove.reusable(self.pkg, "f", "aarch64"), "", f)
                f.write_bytes(was)
        self.assertTrue(prove.reusable(self.pkg, "f", "aarch64"))

    def test_another_cells_words_do_not_void_it(self):
        other = self.lean / "IlkLean/A64/Cell/OtherCell.lean"
        other.write_text("namespace IlkLean.A64.Cell.OtherCell\n")
        self.assertTrue(prove.reusable(self.pkg, "f", "aarch64"))

    def test_a_record_in_the_old_form_earns_nothing(self):
        self.assertEqual(labels.proof_earns(self.pkg, "f", "aarch64", {**self.rec, "inputs": "0" * 64})[0], set())

    def test_unchanged_is_reused_without_lean_in_under_0_3_s(self):
        t = time.perf_counter()
        rc, out = self.prove()
        self.assertLess(time.perf_counter() - t, 0.3)
        self.assertEqual(rc, 0, out)
        self.assertIn("earns: proved (draft law)", out)
        self.assertIn("1/1 reused", out)

    def test_changed_fresh_or_failed_needs_lean(self):
        self.assertEqual(self.prove(fresh=True)[0], 2)      # 2: no Lean here, so it tried to run
        self.ledger.write_text(json.dumps({"cells": {"fx:f/aarch64@proof": {**self.rec, "status": "fail"}}}))
        self.assertEqual(self.prove()[0], 2)
        self.ledger.unlink()
        self.assertEqual(self.prove()[0], 2)

    def test_a_proof_never_stands_in_for_the_check(self):
        prog = ilk.parse(str(REPO / "proto" / "mayaz.ilk"))
        bias = next(c for c in prog.columns if c.name == "bias")
        led = {"cells": {"mayaz:bias/aarch64@proof": {**self.rec, "hash": "x"}}}
        self.assertFalse(ilk.passed(prog, led, bias, "aarch64"))     # what `ilk build` binds by

    def test_an_expired_ratification_is_not_shown_from_the_record(self):
        rec = {**self.rec, "law_label": "ratified v9"}
        self.assertTrue(prove.claim(self.pkg, "f", "aarch64", rec, labels.current_law_label(self.pkg, "f")).endswith("(draft law)"))


class Nonreturning(unittest.TestCase):
    """Offline gate controls. Actual Lean positive and type-negative: tick's loop_mutant.py."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.pkg = root / "tick.ilk"
        self.args = self.pkg, "loop", "aarch64"
        self.profile = labels.program_profile(*self.args)
        src = REPO / "proto/tick.ilk"
        for d in ("laws", "impl/aarch64"):
            for f in (src / d).glob("*.ilk.lean"):
                (self.pkg / d).mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, self.pkg / d / f.name)
        for field in ("executable", "source"):
            path = self.profile[field]
            (self.pkg / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src / path, self.pkg / path)
        self.ledger = root / "ledger.json"
        self.rec = labels.proof_record(*self.args, "draft", True)
        self.save(self.rec)
        self.assertIn("lean pass", prove.reusable(*self.args))

    def save(self, rec):
        self.ledger.write_text(json.dumps({"cells": {labels.proof_key(*self.args): rec}}))

    def rejected(self, rec):
        self.assertFalse(prove.reusable(*self.args))
        self.assertNotIn("lean pass", labels.program_claim(*self.args, rec))
        self.assertEqual(labels.proof_earns(*self.args, rec)[0], set())

    def test_program_cannot_earn_returning_cell_credit(self):
        self.assertEqual(labels.statement_kinds(*self.args, {"functional": True, "footprint": True}), [])
        self.assertFalse(self.rec["earns"])
        self.assertNotIn("earns: proved", prove.reusable(*self.args))

    def test_changed_files_and_check_to_record_race(self):
        for name in (self.profile["executable"], self.profile["source"], "impl/aarch64/loop.ilk.lean"):
            with self.subTest(path=name):
                f = self.pkg / name
                old = f.read_bytes()
                # The assembler strips trailing blank lines from Lean sources.
                f.write_bytes(old + b"\n-- changed after checking\n")
                self.rejected(self.rec)
                with self.assertRaisesRegex(ValueError, "inputs changed"):
                    prove.report(*self.args, [], "draft", True, self.rec["inputs"])
                f.write_bytes(old)

    def test_changed_ledger(self):
        for change in ({"status": "fail"}, {"laws": {}}, {"earns": ["proof-functional"]},
                       {"program": {**self.profile, "assumptions": []}}, {"law_label": "ratified v2"},
                       *({"inputs": {**self.rec["inputs"], k: "0"*64}} for k in self.rec["inputs"])):
            with self.subTest(change=list(change)):
                rec = {**self.rec, **change}
                self.save(rec)
                self.rejected(rec)

    def test_newer_inconsistent_program_cannot_displace_checked_record(self):
        import ledgermerge
        key = labels.proof_key(*self.args)
        judge = ledgermerge.Judge(labels.HERE, self.pkg.parent, {})
        for change in ({"program": {**self.profile, "assumptions": []}}, {"status": "fail"}):
            bad = {**self.rec, "checked": "2099-01-01 00:00", **change}
            for a, b in ((self.rec, bad), (bad, self.rec)):
                kept, _, _, ok = ledgermerge.decide(key, a, b, None, judge, False)
                self.assertTrue(ok)
                self.assertEqual(kept, self.rec)

    def test_executable_words_and_machine_controls(self):
        # Reconstruct all executable/data bytes directly, independently of loop_words.
        f = self.pkg / self.profile["executable"]
        image = f.read_bytes()
        self.assertEqual(struct.unpack_from("<Q", image, 24), (0x4000e8,))
        hook = prove.cell_hook
        cell = hook(*self.args)
        blocks = dict(re.findall(r"def (\w+) : List \(BitVec 32\) := \[([^]]+)\]", cell))
        order = ("entryWords", "words", "failureWords", "parseBody", "renderBody", "slotsBody", "dataWords")
        words = [int(w, 16) for name in order for w in blocks[name].split(",")]
        self.assertEqual(image[232:], struct.pack("<594I", *words))
        for case, site, word in [
            ("unsupported", 137, 0),
            ("branch to exit_group", 137, 0x14000000 | (324-137)),
            ("silent self-branch", 137, 0x14000000),
            ("arena base outside mapping", 0, 0xd2a4001b),
            ("corrupt HTTP", 455, 0x50545449),
        ]:
            with self.subTest(case=case):
                changed = bytearray(image)
                struct.pack_into("<I", changed, 232 + 4*site, word)
                f.write_bytes(changed)
                self.rejected(self.rec)
                # Even replacing the Lean words to agree with the bad image
                # cannot reissue the original contract under its old name.
                block = "entryWords" if site == 0 else "words" if site == 137 else "dataWords"
                body = blocks[block]
                self.assertTrue(body.strip().startswith(f"{words[site]:#010x}"))
                altered = cell.replace(body, body.replace(f"{words[site]:#010x}", f"{word:#010x}", 1))
                with mock.patch.object(prove, "cell_hook", lambda p, c, t: altered if c == "loop" else hook(p, c, t)):
                    with self.assertRaisesRegex(ValueError, "machine words changed"):
                        prove.generate(*self.args, self.pkg / "impl/aarch64/loop.ilk.lean")

    def test_weaker_semantics_cannot_be_reissued_even_with_the_same_law_names(self):
        f = self.pkg / "laws/loop.aarch64.ilk.lean"
        src = f.read_text()
        step = src[src.index("def internalStep "):src.index("def watchAfter ")]
        for case, before, after in [
            ("empty entry", "s.pc = pcAt 0 ∧ 269496320", "False ∧ 269496320"),
            ("empty replies", "kernelStep fds ⟨request s, r⟩ = true", "False"),
            ("stuck", step, "def internalStep (s t : State) : Prop := False\n\n"),
            ("exit", "[22, 21, 242, 63, 206, 57, 113]", "[94, 22, 21, 242, 63, 206, 57, 113]"),
            ("spin", "def internalStep (s t : State) : Prop :=", "def internalStep (s t : State) : Prop := t = s ∨"),
            ("outside arena", "0x10000000 ≤ a ∧ a < 269496320", "a < 269496321"),
            ("wrong payload", "payload s 0x400804 449 = Tick.head", "payload s 0x400804 449 = []"),
            ("vacuous trace", "def postSetupLoop : Prop :=", "def postSetupLoop : Prop := True ∨"),
        ]:
            with self.subTest(case=case):
                self.assertIn(before, src)
                f.write_text(src.replace(before, after))
                self.rejected(self.rec)
                self.assertIsNone(labels.proof_record(*self.args, "draft", True))


class ListingTie(unittest.TestCase):
    def test_lean_words_must_be_the_committed_listings(self):
        src = REPO / "proto" / "mayaz.ilk"
        self.assertEqual(labels.listing_drift(src, "bias", "aarch64"), "")
        with tempfile.TemporaryDirectory() as d:
            pkg = Path(d) / "proto" / "mayaz.ilk"
            f = pkg / "impl" / "aarch64" / "bias.ilk.a64.htm"
            f.parent.mkdir(parents=True)
            viewer = Path(d) / "ilk" / "mc" / "ilk-mc.js"      # the listing's prologue names its repository's viewer
            viewer.parent.mkdir(parents=True)
            viewer.write_text("")
            text = (src / "impl" / "aarch64" / "bias.ilk.a64.htm").read_text()
            f.write_text(text)
            self.assertEqual(labels.listing_drift(pkg, "bias", "aarch64"), "")
            self.assertEqual(text.count("add x6, x6, #15"), 1)
            f.write_text(text.replace("add x6, x6, #15", "add x6, x6, #31"))
            self.assertIn("does not hold the words", labels.listing_drift(pkg, "bias", "aarch64"))


class Status(unittest.TestCase):
    def test_reads_only_and_shows_the_real_labels(self):
        def boom(*a, **k):
            raise AssertionError(f"status ran a subprocess: {a}")
        out = io.StringIO()
        with mock.patch.object(subprocess, "run", boom), mock.patch.object(subprocess, "Popen", boom):
            labels.run_status(REPO / "proto" / "mayaz.ilk", out)
        text = out.getvalue()
        self.assertIn("nothing was run", text)
        # the real state since 2026-12-11: bias/aarch64 has a checked proof of law_aarch64 (footprint and functional;
        # a draft law), and it is the only cell with a proof
        self.assertRegex(text, r"mayaz:bias/aarch64@\S+\s+proved \(draft law\)")
        self.assertRegex(text, r"bias/aarch64\s+lean pass · earns proof-footprint, proof-functional")
        self.assertNotRegex(text, r"(?m)^  \S+\s+proved ·")    # nothing is proved against a ratified law
        self.assertNotRegex(text, r"(?m)^  mayaz:(?!bias/aarch64@)\S+\s+(footprint-)?proved")

    def test_a_bounded_record_shows_as_bounded(self):
        rec = {"status": "pass", "hash": "h", "checks": {"rand": "r"}, "evidence": ["rand 1: x"],
               "bounded": {"status": "pass", "hash": "h", "check": {"version": "b"}, "count": 1000, "domain": "L<=4"}}
        top, missing, _ = labels.earn_cell(rec, "h", checks={"rand": "r"}, bounded={"version": "b"})
        self.assertEqual(top, "bounded")
        self.assertEqual(missing[:1], ["swept"])
        self.assertIn("swept", labels.describe(top, missing))


if __name__ == "__main__":
    unittest.main()
