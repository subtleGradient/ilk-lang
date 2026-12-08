"""No SSH, compiler or solver. Use registered stdout only as transport fixtures."""
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch


HERE = Path(__file__).resolve().parent
loader = importlib.machinery.SourceFileLoader("pool", str(HERE.parents[1] / "tools/nuclear-workers"))
pool = importlib.util.module_from_spec(importlib.util.spec_from_loader("pool", loader))
loader.exec_module(pool)


class Batch(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.hosts = pool.inventory(HERE / "inventory.json")
        self.request = pool.load(HERE / "starter.json")
        self.ref = pool.reference()
        self.calls = []
        self.broken = None
        self.rc = 0
        self.identify = self.enter_mock("identify")
        self.enter_mock("dispatch").side_effect = self.fetch

    def enter_mock(self, name):
        mock = patch.object(pool, name)
        self.addCleanup(mock.stop)
        return mock.start()

    def fetch(self, dest, host, job, method):
        self.calls.append((host["node"], job))
        dest.mkdir()
        report = dict(attempt=dest.name, node=host["node"], job=job, method=method,
                      freeze=pool.payload.FREEZE, payload=pool.payload.digest(pool.PAYLOAD),
                      platform="synthetic", python="test", machine="test", commands={}, hashes={})
        for name in pool.FILES:
            (dest / name).write_bytes(pool.payload.SOURCE.read_bytes() if name == "hpilot.c" else b"fixture")
            report["hashes"][name] = pool.payload.digest(dest / name)
        for key, argv in pool.payload.commands(method).items():
            kind = {"cold":"cold", "warm":"warm", "counted":"meter"}.get(key)
            stdout = self.ref[method][kind]["stdout"] if kind else "synthetic"
            report["commands"][key] = dict(argv=argv, rc=0, elapsed_ns=1, stdout=stdout, stderr="")
        if job == "qualify" and self.broken:
            self.broken(report)
        pool.save(dest / "report.json", report)
        return self.rc

    def run_batch(self, offline=()):
        return pool.batch(self.base, self.hosts, self.request, offline)

    def test_offline_resume_and_corrupt_fetch(self):
        first = self.run_batch(["cake"])
        self.assertEqual(first["missing"], ["cake/qualify", "cake/C", "cake/F", "cake/U"])
        self.assertEqual(self.calls, [("tosh", job) for job in ("qualify", "C", "F", "U")])
        self.calls.clear()
        second = self.run_batch()
        self.assertEqual(first["hosts"]["tosh"], second["hosts"]["tosh"])
        self.assertEqual(self.calls, [("cake", job) for job in ("qualify", "C", "F", "U")])
        self.assertFalse(second["missing"])
        self.calls.clear()
        self.identify.reset_mock()
        self.assertEqual(self.run_batch(), second)
        self.identify.assert_not_called()
        dest = self.base / "cake/F" / second["hosts"]["cake"]["F"]["attempt"]
        (dest / "meter").write_text("truncated")
        third = self.run_batch()
        self.assertFalse(third["missing"])
        self.assertEqual(self.calls, [("cake", "F")])
        self.assertEqual((dest / "meter").read_text(), "truncated")

    def test_failed_science_status_and_transport(self):
        self.hosts = self.hosts[:1]
        self.broken = lambda r: r["commands"]["counted"].update(stdout="{}")
        self.assertEqual(len(self.run_batch()["missing"]), 4)
        self.broken = lambda r: r["commands"]["cold"].update(rc=1)
        self.assertEqual(len(self.run_batch()["missing"]), 4)
        self.broken = None
        self.rc = 75
        self.assertEqual(len(self.run_batch()["missing"]), 4)
        self.assertEqual(self.calls, [("tosh", "qualify")] * 3)
        self.rc = 0
        self.assertFalse(self.run_batch()["missing"])

    def test_unknown_backend(self):
        self.request["jobs"][0]["requires"] = "gpu"
        self.assertEqual(self.run_batch()["missing"], ["tosh/C", "cake/C"])
        self.assertNotIn(("tosh", "C"), self.calls)

    def test_unreachable_worker_does_not_block_next_host(self):
        self.identify.side_effect = [ValueError("SSH unavailable"), "user@other"]
        self.assertEqual(self.run_batch()["missing"], ["tosh/qualify", "tosh/C", "tosh/F", "tosh/U"])
        self.assertEqual(self.calls, [("cake", job) for job in ("qualify", "C", "F", "U")])

    def test_gold_inventory_and_alias(self):
        path = self.base / "inventory.json"
        for node, ssh in (("gold", "alias"), ("test", "user@GOLD.local"), ("test", "-oProxyCommand")):
            path.write_text(json.dumps([dict(self.hosts[0], node=node, ssh=ssh)]))
            with self.assertRaises(ValueError):
                pool.inventory(path)


class Transport(unittest.TestCase):
    def test_resolved_gold_alias_stops_before_remote_probe(self):
        with patch.object(pool.subprocess, "check_output", return_value="hostname GOLD.local\nuser me"), \
             patch.object(pool.subprocess, "run") as run:
            with self.assertRaisesRegex(ValueError, "gold"):
                pool.identify({"node":"example", "ssh":"my-alias"})
            run.assert_not_called()

    def test_unique_lane_and_matching_fetch(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            payload = root / "nuclear/workers/payload.py"
            host = dict(node="sample", ssh="user@alias", command_seconds=7)
            with patch.object(pool, "ROOT", root), patch.object(pool, "PAYLOAD", payload), \
                 patch.object(pool.subprocess, "run", return_value=Mock(returncode=75)) as remote:
                for uid in ("first", "retry"):
                    dest = root / ".ilk-remote" / uid
                    dest.parent.mkdir(exist_ok=True)
                    self.assertEqual(pool.dispatch(dest, host, "F", "F"), 75)
                    rel = str(dest.relative_to(root))
                    self.assertEqual(remote.call_args.args[0], [
                        str(root / "tools/ilk-remote"), "--no-merge", "--rm", "--lane", "nw-" + uid,
                        "--fetch", rel, "user@alias", "--", "ilk-python", "nuclear/workers/payload.py",
                        rel, "sample", "F", "F", "7"])


if __name__ == "__main__":
    unittest.main()
