"""Tests for the honest-label ladder (labels.toml, labels.py): stdlib only, no Lean, no native build.

    python3 ilk/test_labels.py"""
from __future__ import annotations

import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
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
    REC = {"status": "pass", "hash": "h1", "evidence": ["rand 16: L ∈ {1}  [6 cases]"]}

    def test_highest_and_missing(self):
        top, missing, note = labels.earn_cell(self.REC, "h1")
        self.assertEqual((top, note), ("sampled", ""))
        self.assertEqual(missing, ["swept", "golden", "bounded", "footprint-proved", "proved"])

    def test_nothing_run_is_built(self):
        self.assertEqual(labels.earn_cell(None, None)[0], "built")

    def test_stale_record_earns_nothing(self):
        top, _m, note = labels.earn_cell(self.REC, "other")
        self.assertEqual(top, "built")
        self.assertIn("older files", note)

    def test_failed_record_earns_nothing(self):
        self.assertEqual(labels.earn_cell({**self.REC, "status": "fail"}, "h1")[0], "built")

    def test_bounded_needs_the_current_hash(self):
        ok = {**self.REC, "bounded": {"status": "pass", "hash": "h1", "count": 5, "domain": "d"}}
        self.assertEqual(labels.earn_cell(ok, "h1")[0], "bounded")
        stale = {**self.REC, "bounded": {"status": "pass", "hash": "old", "count": 5, "domain": "d"}}
        self.assertEqual(labels.earn_cell(stale, "h1")[0], "sampled")

    def test_proved_against_an_unratified_law_says_so(self):
        top = labels.earn_cell(self.REC, "h1", {"proof-footprint", "proof-functional"}, "draft")[0]
        self.assertEqual(top, "proved (draft law)")
        self.assertEqual(labels.earn_cell(self.REC, "h1", {"proof-functional"}, "ratified v1".split()[0])[0], "proved")
        self.assertEqual(labels.earn_cell(self.REC, "h1", {"proof-footprint"})[0], "footprint-proved")

    def test_other_platform_is_marked_unverified(self):
        top, _m, note = labels.earn_cell(self.REC, None, verified=False)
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
            top = labels.earn_cell({"status": "pass", "hash": "h", "evidence": ["rand 1: x"]}, "h", kinds)[0]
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


class Status(unittest.TestCase):
    def test_reads_only_and_shows_the_real_labels(self):
        def boom(*a, **k):
            raise AssertionError(f"status ran a subprocess: {a}")
        out = io.StringIO()
        with mock.patch.object(subprocess, "run", boom), mock.patch.object(subprocess, "Popen", boom):
            labels.run_status(REPO / "proto" / "mayaz.ilk", out)
        text = out.getvalue()
        self.assertIn("nothing was run", text)
        # the real state since 2026-12-10: bias/aarch64 has a checked footprint proof of law_aarch64 (a draft law),
        # and nothing has a functional proof
        self.assertRegex(text, r"mayaz:bias/aarch64@\S+\s+footprint-proved · missing: .*\bproved\b")
        self.assertRegex(text, r"bias/aarch64\s+lean pass · earns proof-footprint")
        self.assertNotRegex(text, r"(?m)^  \S+\s+proved")    # no cell leads with the functional label
        self.assertNotRegex(text, r"(?m)^  mayaz:(?!bias/aarch64@)\S+\s+footprint-proved")   # and only bias/aarch64 has a proof

    def test_a_bounded_record_shows_as_bounded(self):
        rec = {"status": "pass", "hash": "h", "evidence": ["rand 1: x"],
               "bounded": {"status": "pass", "hash": "h", "count": 1000, "domain": "L<=4"}}
        top, missing, _ = labels.earn_cell(rec, "h")
        self.assertEqual(top, "bounded")
        self.assertEqual(missing[:1], ["swept"])
        self.assertIn("swept", labels.describe(top, missing))


if __name__ == "__main__":
    unittest.main()
