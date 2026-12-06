"""Development acceptance only. Never load or score sealed inputs or the catalogue."""
import json
import subprocess
import sys
import unittest

import fixtures as f
import oracle
import score


class Development(unittest.TestCase):
    def test_fixtures(self):
        centers = {}
        for regime, row, label in f.development():
            with self.subTest(label=label, regime=regime):
                batch = f.payload([row])
                raw = json.dumps(batch, allow_nan=False).encode()
                cmd = [sys.executable, "-I", str(f.ROOT/"score.py"), "--regime", regime]
                answer = subprocess.run(cmd, input=raw, capture_output=True, check=True)
                meter = subprocess.run(cmd + ["--meter"], input=raw, capture_output=True, check=True)
                self.assertEqual(answer.stdout, meter.stdout)
                self.assertGreater(json.loads(meter.stderr)["weighted_kernel_gas"], 0)
                rec, = json.loads(answer.stdout)
                if label == "invalid":
                    self.assertEqual(rec["status"], "unsupported")
                    continue
                if label == "diagnostic_overflow":
                    self.assertIn(rec["candidates"]["alpha"]["standardized"],
                                  ("negative_overflow", "positive_overflow"))
                    continue
                oracle.compare([rec], oracle.reference(json.loads(raw), regime))
                nominal = rec["nominal"]
                if label == "robust":
                    self.assertTrue(rec["robust_identification"])
                    self.assertEqual(nominal["set"], ["alpha"])
                elif label in ("zero", "translated"):
                    centers[label] = (rec["center"], nominal)
                elif label == "empty":
                    self.assertEqual(nominal["status"], "absent_within_roster")
                elif label == "boundaries":
                    beta = rec["candidates"]["beta"]
                    self.assertEqual(beta["decision"], "pass")
                    self.assertAlmostEqual(beta["remaining_standardized"], 65., places=8)
                    cells = rec["sweep"]
                    self.assertEqual([c["decisions"]["beta"] for c in cells],
                                     ["exclude", "exclude", "unresolved", "unresolved",
                                      "pass", "pass", "pass"])
                    self.assertAlmostEqual(cells[2]["at"], -.037, places=9)
                    self.assertAlmostEqual(cells[4]["at"], -.013, places=9)
                elif label.startswith("constants_"):
                    self.assertEqual(nominal["decisions"]["alpha"],
                                     "pass" if regime == f.SHARED else "unresolved")
                elif label == "dev_ambiguous":
                    self.assertEqual(nominal["status"], "ambiguous")
                    self.assertEqual(nominal["set"], ["gamma", "delta"])
        self.assertAlmostEqual(centers["zero"][0], centers["translated"][0], places=9)
        self.assertEqual(centers["zero"][1], centers["translated"][1])

    def test_invalid_and_equality(self):
        k = score.Kernel(False)
        self.assertEqual(score.classify(k, .0625, .0625, .125), "pass")
        self.assertEqual(score.classify(k, .1875, .0625, .125), "unresolved")
        with self.assertRaises(ValueError):
            score.run(f.payload([]), None)
        failed = subprocess.run([sys.executable, "-I", str(f.ROOT/"score.py")],
                                input=b"", capture_output=True)
        self.assertNotEqual(failed.returncode, 0)
        for bad in (float("nan"), float("inf"), None, True):
            rec, _ = score.run(f.payload([f.row(550., s=bad)]), f.SHARED)
            self.assertEqual(rec[0]["status"], "unsupported")
        self.assertEqual(f.canonical(f.SHARED, f.row(550., b=-0.)),
                         f.canonical(f.SHARED, f.row(550, b=0)))


if __name__ == "__main__":
    unittest.main()
