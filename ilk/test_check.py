"""Regression tests for `ilk check`'s exhaustive sweep (run_exh): the reference shared across tiers, the memo of
judged outputs and what invalidates it, and that a violation at a single float is caught by the check path and
recorded in the ledger. Needs NumPy and gcc (skipped without them):

    proto/.venv-ref/bin/python ilk/test_check.py        # from the repository root (or: nix develop -c python ...)

Each test builds a small package (one column, a 1/1000-wide float domain, two CPU tiers) in a temporary folder
and runs the real cmd_check on it; its ledger and memo stay in that folder."""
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
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ilk  # noqa: E402

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

SPEC = """\
@generator   test

== s
-- col f : out y[n] · in x[n] · int n
\\in     double it
\\law    y[:n] = 2 * x[:n]
\\ev     exh f32 [1, 1.001]: every float32 in the range · tol abs 0, rel 1e-7
\\cap    leaf
"""
CELL = "void ilk_f__{t}(float *y, const float *x, long n) {{ for (long i = 0; i < n; i++) y[i] = 2.0f * x[i]{extra}; }}\n"
FLOATS = 8390                                 # float32s in [1, 1.001]


@unittest.skipUnless(np is not None and shutil.which("gcc"), "needs numpy and gcc")
class ExhaustiveCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = self.root / "t.ilk"
        (self.path / "impl").mkdir(parents=True)
        (self.path / "spec.ilk").write_text(SPEC)
        self.cell("c99")
        self.cell("zz")                       # a second CPU tier, chosen with --target
        self.builds = 0
        for p in (mock.patch.object(ilk, "TARGET", ["zz"]), mock.patch.object(ilk, "device_tiers", return_value=[]),
                  mock.patch.object(ilk, "scratch", side_effect=self.scratch)):
            p.start()
            self.addCleanup(p.stop)

    def scratch(self, prog):
        """A new build folder per check: dlopen hands back an already loaded library for the same path, and a
        real `ilk check` is a new process."""
        self.builds += 1
        return prog.root / "build" / f"scratch{self.builds}"

    def cell(self, tier, extra=""):
        f = self.path / "impl" / tier / "f.c"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(CELL.format(t=tier, extra=extra))

    def spec(self, old, new):
        s = self.path / "spec.ilk"
        s.write_text(s.read_text().replace(old, new))

    def check(self, fresh=False):
        prog = ilk.parse(self.path)
        self.assertEqual(ilk.align(prog), [])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = ilk.cmd_check(prog, ["f"], fresh=fresh)
        text = out.getvalue()
        m = re.search(r"(\d+) reference chunks · (\d+) outputs judged, (\d+) reused", text)
        self.assertIsNotNone(m, text)
        led = ilk.load_ledger(prog)
        return rc, dict(zip(("references", "judged", "reused"), map(int, m.groups()))), led, text

    def rec(self, led, tier):
        return led["cells"][ilk.lkey(ilk.parse(self.path).col("f"), tier)]

    def test_shared_reference_and_figures(self):
        rc, n, led, _ = self.check()
        self.assertEqual(rc, 0)
        chunks = n["references"]
        self.assertGreaterEqual(chunks, 1)
        self.assertEqual(n, {"references": chunks, "judged": chunks, "reused": chunks},
                         "one reference per chunk; zz's identical output reuses c99's verdict in the same sweep")
        for t in ("zz", "c99"):
            r = self.rec(led, t)
            self.assertEqual((r["status"], r["cases"]), ("pass", FLOATS))
            self.assertIn(f"[{FLOATS} floats; max abs 0, max rel 0 at x=None, max 0.0 ulp, 0 NaN]", r["evidence"][0])

    def test_unchanged_rerun_reuses_every_verdict(self):
        self.check()
        rc, n, led, _ = self.check()
        self.assertEqual(rc, 0)
        self.assertEqual((n["references"], n["judged"]), (0, 0), "nothing new to judge, no reference computed")
        self.assertEqual(self.rec(led, "c99")["cases"], FLOATS)
        rc, n, _, _ = self.check(fresh=True)
        self.assertEqual((rc, n["judged"] > 0), (0, True), "--fresh ignores the memo")

    def test_single_float_violation_is_caught(self):
        self.check()                           # a warm memo of the correct outputs
        self.cell("c99", extra=" + (x[i] == 1.0005f ? 1e-3f : 0.0f)")
        rc, n, led, _ = self.check()
        self.assertEqual(rc, 1)
        r = self.rec(led, "c99")
        self.assertEqual(r["status"], "fail")
        self.assertTrue(any(f.startswith("x=1.000499963760376: got") for f in r["fails"]), r["fails"])
        self.assertEqual(self.rec(led, "zz")["status"], "pass")
        self.assertEqual(n["judged"], 1, "only the chunk whose output bits changed is judged again")
        rc, n, led, _ = self.check()           # a remembered verdict keeps its failure
        self.assertEqual((rc, n["judged"], self.rec(led, "c99")["status"]), (1, 0, "fail"))

    def test_relevant_changes_invalidate_the_memo(self):
        self.check()
        cases = [("tolerance", lambda: self.spec("rel 1e-7", "rel 2e-7")),
                 ("domain", lambda: self.spec("[1, 1.001]", "[1, 1.0010001]")),
                 ("law", lambda: self.spec("y[:n] = 2 * x[:n]", "y[:n] = x[:n] * 2"))]
        for what, edit in cases:
            with self.subTest(what=what):
                edit()
                rc, n, _, _ = self.check()
                self.assertEqual(rc, 0)
                self.assertEqual(n["reused"], n["judged"], f"after a {what} change only zz's twin output is reused")
                self.assertGreater(n["judged"], 0, f"a {what} change must re-judge")

    def test_memo_key_covers_reference_libraries_and_checker(self):
        prog = ilk.parse(self.path)
        c = prog.col("f")
        ev = ilk.parse_ev(c.cell("ev"))[0]
        k0 = ilk.exh_memo_key(c, ev)
        self.assertEqual(ilk.exh_memo_key(c, ev), k0)
        with mock.patch.object(np, "__version__", "0.0.0"):
            self.assertNotEqual(ilk.exh_memo_key(c, ev), k0, "a numpy upgrade")
        with mock.patch.object(sys, "version", "9.9.9 (test)"):
            self.assertNotEqual(ilk.exh_memo_key(c, ev), k0, "another interpreter")
        with mock.patch.dict(ilk._ONCE, {"checker": ilk.checker_identity() + b"# edited"}):
            self.assertNotEqual(ilk.exh_memo_key(c, ev), k0, "an edit to the checker")

    def test_checker_identity_is_the_checker(self):
        src = ilk.checker_identity().decode()
        for name in ("def run_exh(", "def exh_judge(", "def run_cell(", "def law_namespace("):
            self.assertIn(name, src)
        self.assertNotIn("def cmd_check(", src)

    def test_quick_partial_stays_out_of_the_ledger(self):
        import lawfast
        self.check()
        before = (self.root / "ledger.json").read_bytes()
        self.cell("c99", extra=" + (x[i] == 1.0005f ? 1e-3f : 0.0f)")
        prog = ilk.parse(self.path)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            rc = lawfast.cmd_quick(prog, ["f"], None)
        self.assertIn("PARTIAL", out.getvalue())
        self.assertEqual((self.root / "ledger.json").read_bytes(), before, "partial results never reach the ledger")
        self.assertTrue((self.root / "build" / "lawfast" / "partial.json").exists())
        self.assertIn(rc, (0, 1))
        self.assertFalse(ilk.passed(prog, ilk.load_ledger(prog), prog.col("f"), "c99"), "the edited cell is not evidence")


if __name__ == "__main__":
    unittest.main()
