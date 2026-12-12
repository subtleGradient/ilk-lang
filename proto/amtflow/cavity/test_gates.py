"""Read-only checks of the historical cavity boundary. No solver runs or native builds."""
import json
import multiprocessing
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "report"), str(HERE.parent.parent / "amtline")]
import historical, lines, radial, rung0b, schema


class Gates(unittest.TestCase):
    def test_default_cli_refusals(self):
        commands = {"rung0b": ("run", "long", "table"), "attacks": ("twist", "inside", "norelax"),
                    "rung0w": ("run", "strip", "table"), "rung0a": ("",), "smooth_control": ("",),
                    "sheath": ("",), "../fast/rung0b_native": ("",)}
        with patch.object(multiprocessing, "get_context", side_effect=AssertionError("worker dispatch")), \
             patch.object(radial, "Line", side_effect=AssertionError("solver construction")), \
             patch.object(lines, "_load", side_effect=AssertionError("native load")):
            for script, cmds in commands.items():
                path = str(HERE / (script + ".py"))
                for cmd in cmds:
                    with self.subTest(script=script, cmd=cmd), patch.object(sys, "argv", [path] + cmd.split()):
                        with self.assertRaisesRegex(SystemExit, "gated:.*--regularized"):
                            runpy.run_path(path, run_name="__main__")

    def test_no_implicit_replay(self):
        with patch.object(lines, "_load", side_effect=AssertionError("native load")):
            for opts in ({}, {"regularized": False}, {"regularized": 1}):
                self.assertRaises(PermissionError, lines.call, (), 1, 8, 1, 1, (), 1, **opts)
                self.assertRaises(PermissionError, rung0b.work, (), **opts)
                self.assertRaises(PermissionError, rung0b.classify, {}, **opts)

    def test_table_replay_does_not_score_or_overwrite_frozen_rows(self):
        path = str(HERE / "rung0b.py")
        with tempfile.TemporaryDirectory() as tmp, patch.object(historical, "REPLAY", Path(tmp)), \
             patch.object(sys, "argv", [path, "--regularized", "table"]):
            # Only the planted pair may be read. The old label is intentionally
            # reproducible here, but the whole table must say diagnostic.
            rows = [dict(id=f"trial.N{n}", N=n, kind="reading", case="trial", law="K", ext="line", his=False,
                         tau=[0., 1.], G=[1., 1.], radius=[1., 0.009], dead="the cavity closed") for n in (800, 1600)]
            (Path(tmp) / "0b-runs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
            runpy.run_path(path, run_name="__main__")
            table = json.loads((Path(tmp) / "rung0b.json").read_text())
            self.assertEqual(table["scope"], "regularized diagnostic")
            self.assertEqual([r["note"] for r in table["readings"]], ["cavity closes"])

    def test_frozen_ids_excluded_from_campaign(self):
        for name, count in (("0b-runs.jsonl", 668), ("0b-long.jsonl", 62), ("attack3-runs.jsonl", 132)):
            with self.subTest(name=name):
                rows = rung0b.load(name, root=historical.FROZEN)
                self.assertEqual(len(rows), count)
                self.assertFalse(any(schema.parse_run_id(key) for key in rows))
                self.assertFalse(any({"tier", "lib", "evidence"}.intersection(r) for r in rows.values()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
