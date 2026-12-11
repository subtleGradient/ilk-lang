"""Tests of ledgermerge.py: `ilk merge` and ledger.json's git merge driver choose per record (the rule is in its
docstring). Stdlib only; each test builds a small package in a temporary folder.

    python3 ilk/test_ledgermerge.py"""
from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ilk  # noqa: E402
import ledgermerge as lm  # noqa: E402

SPEC = """\
@generator   test

== s
-- col leaf : out y[n] · in x[n] · int n
\\in     a cell
\\law    y[:n] = x[:n]
\\ev     rand 1: n ∈ {1} · tol abs 0, rel 0
\\cap    leaf
"""


class Pkg:
    """t.ilk: one column, one c99 cell, in a temporary root."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.path = self.root / "t.ilk"
        (self.path / "impl" / "c99").mkdir(parents=True)
        (self.path / "spec.ilk").write_text(SPEC)
        (self.path / "impl" / "c99" / "leaf.c").write_text("void ilk_leaf__c99(void) {}\n")

    def prog(self):
        return ilk.parse(self.path)

PIN = {"gcc": "gcc (test) 1", "as": "GNU as (test) 1", "glslc": None, "python": "3"}
K = "t:leaf/c99@linux-x86_64"          # a cell record of another platform than most hosts': judged all the same


class Fixture(unittest.TestCase):
    def setUp(self):
        self.pkg = Pkg()
        self.addCleanup(self.pkg.tmp.cleanup)
        self.prog = self.pkg.prog()
        self.judge = lm.Judge(HERE, self.pkg.root, {"p": PIN})

    def good(self, key=K, checked="2026-12-11 01:00", **extra):
        """A record valid for the current files: the hash for its platform and today's check versions."""
        h, why = self.judge.cell_hash(key, {"toolchain": "p"})
        self.assertIsNotNone(h, why)
        c = self.prog.col(key.split(":")[1].split("/")[0])
        return {"status": "pass", "hash": h, "toolchain": "p", "checks": ilk.needed_versions(c), "checked": checked,
                "evidence": ["rand 1"], **extra}

    def stale(self, checked="2026-12-11 02:00", **extra):
        return {"status": "pass", "hash": "0000000000000000", "toolchain": "p", "checks": {"rand": "x"},
                "checked": checked, **extra}

    def led(self, cells, **more):
        return {"cells": cells, "history": [], "toolchains": {"p": PIN}, "packages": {}, **more}


class Rules(Fixture):
    def test_one_side_only_is_kept(self):
        out, rep, ok = lm.merge(self.led({"t:a/c99@x": {"checked": "1"}}), self.led({"t:b/c99@x": {"checked": "2"}}))
        self.assertTrue(ok)
        self.assertEqual(set(out["cells"]), {"t:a/c99@x", "t:b/c99@x"})
        self.assertIn(("t:b/c99@x", "theirs", "only theirs has it"), rep)

    def test_base_deletion_only_when_the_other_side_left_it(self):
        base = self.led({"t:a/c99@x": {"checked": "1"}, "t:b/c99@x": {"checked": "1"}})
        ours = self.led({"t:b/c99@x": {"checked": "1"}})                       # ours deleted a
        theirs = self.led({"t:a/c99@x": {"checked": "1"}, "t:b/c99@x": {"checked": "2"}})   # theirs changed b
        out, _, ok = lm.merge(ours, theirs, base)
        self.assertTrue(ok)
        self.assertEqual(list(out["cells"]), ["t:b/c99@x"])
        theirs_del = self.led({"t:a/c99@x": {"checked": "1"}})                  # theirs deleted b, which ours left
        out, _, _ = lm.merge(self.led(base["cells"]), theirs_del, base)
        self.assertEqual(list(out["cells"]), ["t:a/c99@x"])
        changed = self.led({"t:a/c99@x": {"checked": "1"}, "t:b/c99@x": {"checked": "3"}})
        out, _, _ = lm.merge(changed, theirs_del, base)
        self.assertIn("t:b/c99@x", out["cells"], "a record ours changed is never deleted by theirs")

    def test_equal_records_are_kept(self):
        r = self.good()
        out, rep, ok = lm.merge(self.led({K: r}), self.led({K: dict(r)}))
        self.assertEqual((out["cells"][K], rep, ok), (r, [], True))

    def test_same_identity_needs_no_files(self):
        a = {"hash": "h1", "checks": {"rand": "v"}, "checked": "2026-12-11 01:00"}
        t = dict(a, checked="2026-12-11 02:00", bounded={"status": "pass", "hash": "h1", "checked": "x"})
        out, rep, ok = lm.merge(self.led({K: a}), self.led({K: t}), judge=None)
        self.assertTrue(ok)
        self.assertEqual(out["cells"][K], t)
        self.assertIn("same cell and checks, theirs newer", rep[0][2])
        p = "t:leaf/aarch64@proof"
        out, _, ok = lm.merge(self.led({p: {"inputs": {"text": "1"}, "checked": "2"}}),
                              self.led({p: {"inputs": {"text": "1"}, "checked": "1"}}))
        self.assertEqual((out["cells"][p]["checked"], ok), ("2", True))

    def test_valid_beats_a_newer_stale_record(self):
        good, stale = self.good(checked="2026-12-01 00:00"), self.stale(checked="2026-12-11 09:00")
        for ours, theirs in ((good, stale), (stale, good)):
            out, rep, ok = lm.merge(self.led({K: ours}), self.led({K: theirs}), judge=self.judge)
            self.assertTrue(ok)
            self.assertEqual(out["cells"][K], good)
            self.assertTrue(rep and "for other files than these" in rep[0][2], rep)

    def test_between_valid_records_the_newer(self):
        old, new = self.good(checked="2026-12-10 00:00", evidence=["old"]), self.good(checked="2026-12-11 00:00", evidence=["new"])
        out, _, _ = lm.merge(self.led({K: old}), self.led({K: new}), judge=self.judge)
        self.assertEqual(out["cells"][K]["evidence"], ["new"])
        out, _, _ = lm.merge(self.led({K: new}), self.led({K: old}), judge=self.judge)
        self.assertEqual(out["cells"][K]["evidence"], ["new"])

    def test_a_changed_check_ranks_below_current(self):
        cur = self.good(checked="2026-12-01 00:00")
        older_check = self.good(checked="2026-12-11 00:00")
        older_check["checks"] = {n: "000000000000" for n in older_check["checks"]}
        out, rep, _ = lm.merge(self.led({K: older_check}), self.led({K: cur}), judge=self.judge)
        self.assertEqual(out["cells"][K], cur)
        self.assertIn("checks not current", rep[0][2])

    def test_a_cell_that_is_gone_is_stale(self):
        key = "t:gone/c99@linux-x86_64"
        a, t = self.stale(checked="1"), self.stale(checked="2")
        t["hash"] = "1111111111111111"
        out, rep, ok = lm.merge(self.led({key: a}), self.led({key: t}), judge=self.judge)
        self.assertTrue(ok)
        self.assertEqual(out["cells"][key], t)
        self.assertIn("no cell gone/c99", rep[0][2])

    def test_the_records_platform_decides_the_hash(self):
        """The hash is recomputed as the record's platform built it: here, with this host's pin, it is ilk.cell_hash;
        the same files on another os or arch give another hash."""
        here = f"t:leaf/c99@{ilk.os_arch()}"
        j = lm.Judge(HERE, self.pkg.root, {"real": ilk.toolchain()})
        self.assertEqual(j.cell_hash(here, {"toolchain": "real"})[0], ilk.cell_hash(self.prog, self.prog.col("leaf"), "c99"))
        hs = {p: self.judge.cell_hash(f"t:leaf/c99@{p}", {"toolchain": "p"})[0]
              for p in ("linux-x86_64", "linux-aarch64", "darwin-arm64")}
        self.assertEqual(len(set(hs.values())), 3, hs)
        self.assertIsNot(ilk._ONCE.get("tools"), PIN, "the pin is put back")

    def test_bounded_and_speed_carried_when_they_hold(self):
        words = ilk.cell_words(self.prog.col("leaf").impl("c99"))
        b = {"status": "pass", "hash": None, "check": ilk.bounded_identity(self.prog.col("leaf")), "checked": "2026-12-11 01:00"}
        older = self.good(checked="2026-12-10 00:00", speed={"words": words, "verdict": "faster", "at": "2026-12-10"})
        older["bounded"] = dict(b, hash=older["hash"])
        newer = self.good(checked="2026-12-11 00:00", evidence=["newer"])
        out, rep, _ = lm.merge(self.led({K: older}), self.led({K: newer}), judge=self.judge)
        got = out["cells"][K]
        self.assertEqual(got["evidence"], ["newer"])
        self.assertEqual(got["bounded"], older["bounded"])
        self.assertEqual(got["speed"], older["speed"])
        self.assertIn("bounded and speed carried from ours", rep[0][2])
        older["bounded"]["hash"] = "another"                                 # for another cell: not carried
        older["speed"]["words"] = "otherwords"                               # for other words: not carried
        out, _, _ = lm.merge(self.led({K: older}), self.led({K: newer}), judge=self.judge)
        self.assertNotIn("bounded", out["cells"][K])
        self.assertNotIn("speed", out["cells"][K])

    def test_unjudged_keeps_ours_and_fails(self):
        a, t = self.good(checked="1"), self.good(checked="2")
        t["toolchain"] = "missing"
        t["hash"] = "2222222222222222"
        out, rep, ok = lm.merge(self.led({K: a}), self.led({K: t}), judge=self.judge)
        self.assertFalse(ok)
        self.assertEqual(out["cells"][K], a)
        self.assertEqual(rep[0][1], "unjudged")
        self.assertIn("no toolchain pin missing", rep[0][2])
        odd = "t:leaf/c99@x@y words=abcd"                                     # a key form this code doesn't know
        out, rep, ok = lm.merge(self.led({odd: {"checked": "1"}}), self.led({odd: {"checked": "2"}}), judge=self.judge)
        self.assertFalse(ok)
        self.assertEqual(out["cells"][odd], {"checked": "1"})

    def test_without_files_the_base_decides_or_it_conflicts(self):
        b, a = self.stale(checked="1"), self.stale(checked="2", hash="a")
        t = self.stale(checked="3", hash="t")
        out, _, ok = lm.merge(self.led({K: b}), self.led({K: t}), self.led({K: b}), judge=None)
        self.assertEqual((out["cells"][K], ok), (t, True))
        out, _, ok = lm.merge(self.led({K: a}), self.led({K: b}), self.led({K: b}), judge=None)
        self.assertEqual((out["cells"][K], ok), (a, True))
        out, rep, ok = lm.merge(self.led({K: a}), self.led({K: t}), self.led({K: b}), judge=None)
        self.assertEqual((out["cells"][K], ok), (a, False))
        self.assertIn("both changed it", rep[0][2])

    def test_other_sections(self):
        ours = self.led({}, bud={"m w": {"at": "2"}, "m v": {"at": "1"}}, history=[{"at": "2"}])
        theirs = self.led({}, bud={"m w": {"at": "1"}, "m v": {"at": "3"}}, history=[{"at": "1"}, {"at": "2"}],
                          toolchains={"q": {"gcc": "x"}}, packages={"t": {"package": "t.ilk"}})
        out, _, _ = lm.merge(ours, theirs)
        self.assertEqual(out["bud"], {"m w": {"at": "2"}, "m v": {"at": "3"}})
        self.assertEqual(out["history"], [{"at": "1"}, {"at": "2"}])
        self.assertEqual(set(out["toolchains"]), {"p", "q"})
        self.assertEqual(out["packages"], {"t": {"package": "t.ilk"}})


class Command(Fixture):
    def run_merge(self, ours, theirs):
        (self.pkg.root / "ledger.json").write_text(json.dumps(self.led(ours)))
        f = self.pkg.root / "other.json"
        f.write_text(json.dumps(self.led(theirs)))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = ilk.cmd_merge(str(self.pkg.path), str(f))
        return rc, json.loads((self.pkg.root / "ledger.json").read_text()), out.getvalue()

    def test_ilk_merge_says_what_it_took_and_why(self):
        good, stale = self.good(checked="2026-12-01 00:00"), self.stale(checked="2026-12-11 09:00")
        rc, led, out = self.run_merge({K: stale}, {K: good})
        self.assertEqual(rc, 0)
        self.assertEqual(led["cells"][K], good)
        self.assertIn("took theirs (theirs current, ours for other files than these): 1", out)
        rc, led, out = self.run_merge({K: good}, {K: stale})
        self.assertEqual(led["cells"][K], good)
        self.assertIn("kept ours (ours current, theirs for other files than these): 1", out)

    def test_unjudged_exits_1(self):
        t = self.good(checked="2026-12-11 09:00", hash="3333333333333333", toolchain="nope")
        rc, led, out = self.run_merge({K: self.good()}, {K: t})
        self.assertEqual(rc, 1)
        self.assertIn("NOT TAKEN", out)


@unittest.skipUnless(shutil.which("git") and shutil.which("tar"), "needs git and tar")
class Driver(Fixture):
    """The git driver judges in the merged tree; without one (a rebase) a record both sides changed conflicts."""

    def git(self, *a, ok=True):
        r = subprocess.run(["git", *a], cwd=self.repo, capture_output=True, text=True,
                           env=dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1"))
        if ok and r.returncode:
            self.fail(f"git {' '.join(a)}: {r.stdout}{r.stderr}")
        return r

    def setUp(self):
        super().setUp()
        self.repo = Path(self.pkg.tmp.name) / "repo"
        shutil.copytree(HERE, self.repo / "ilk", ignore=shutil.ignore_patterns("lean", "__pycache__", "fixtures"))
        shutil.copytree(self.pkg.path, self.repo / "proto" / "t.ilk")
        tools = self.repo / "tools"
        tools.mkdir()
        shutil.copy(HERE.parent / "tools" / "ilk-ledger-merge", tools)
        (self.repo / ".gitattributes").write_text("proto/ledger.json merge=ilk-ledger\n")
        self.git("init", "-q", "-b", "main")
        for k, v in (("user.email", "t@t"), ("user.name", "t"), ("core.hooksPath", "/dev/null")):
            self.git("config", k, v)
        subprocess.run([str(tools / "ilk-ledger-merge"), "--install"], cwd=self.repo, check=True)
        self.judge = lm.Judge(HERE, self.repo / "proto", {"p": PIN})
        self.base = self.stale(checked="2026-12-10 00:00")
        self.write({K: self.base}, "base")
        self.git("checkout", "-q", "-b", "lane")

    def write(self, cells, msg):
        (self.repo / "proto" / "ledger.json").write_text(json.dumps(self.led(cells), indent=1) + "\n")
        self.git("add", "-A")
        self.git("commit", "-qm", msg)

    def ledger(self):
        return json.loads((self.repo / "proto" / "ledger.json").read_text())

    def test_merge_judges_in_the_merged_tree(self):
        good = self.good(checked="2026-12-10 01:00")
        self.write({K: good}, "lane: a check")
        self.git("checkout", "-q", "main")
        self.write({K: self.stale(checked="2026-12-11 00:00", hash="4444444444444444")}, "main: stale but newer")
        r = self.git("merge", "--no-edit", "lane", ok=False)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("judged in the merged tree", r.stderr)
        self.assertEqual(self.ledger()["cells"][K], good)

    def test_rebase_without_merged_files_conflicts_but_loses_nothing(self):
        self.write({K: self.stale(checked="2026-12-11 00:00", hash="5555555555555555")}, "lane")
        self.git("checkout", "-q", "main")
        self.write({K: self.stale(checked="2026-12-11 01:00", hash="6666666666666666")}, "main")
        self.git("checkout", "-q", "lane")
        r = self.git("rebase", "main", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("no merged files to judge", r.stdout + r.stderr)
        self.assertNotIn("<<<<<<<", (self.repo / "proto" / "ledger.json").read_text())
        self.assertEqual(self.git("diff", "--name-only", "--diff-filter=U").stdout.split(), ["proto/ledger.json"])
        self.assertEqual(json.loads(self.git("show", ":3:proto/ledger.json").stdout)["cells"][K]["hash"],
                         "5555555555555555", "theirs is still in git's stage 3")
        self.git("rebase", "--abort")


if __name__ == "__main__":
    unittest.main()
