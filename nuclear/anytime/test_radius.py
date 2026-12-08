"""Synthetic regression checks: no experimental dataset required."""

import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

from nuclear.anytime import radius


class RadiusTests(unittest.TestCase):
    def test_baseline_broadcast(self):
        grid = radius.baseline([[20], [21]], [26, 28])
        self.assertEqual(grid.shape, (2, 2))
        self.assertEqual(grid[1, 0], radius.baseline(21, 26))
        with self.assertRaises(ValueError):
            radius.baseline(np.nan, 20)

    def test_reserved_rows_and_failed_refinement(self):
        with tempfile.TemporaryDirectory() as directory:
            dev, chart, output = (Path(directory) / name for name in ("dev", "chart", "out"))
            chart.write_text("Z,N\n20,28\n100,0\n")
            data = "Z,N,r_fm,fold\n" + "".join(
                f"20,{n},{radius.baseline(20, n) + 0.2},{i % 2}\n"
                for i, n in enumerate([24, 26, 30, 32])
            )
            cmd = [sys.executable, radius.__file__, "--chart-file", chart,
                   "--output", output, "--dev", dev]
            dev.write_text(data + "ignored,ignored,unreadable,-1\n")
            subprocess.run(cmd, check=True)
            snapshot = output.read_text()
            near, far = csv.DictReader(snapshot.splitlines())
            self.assertGreater(float(near["r_fm"]), radius.baseline(20, 28))
            self.assertIn("outside-dev-support", far["domain"])
            self.assertAlmostEqual(float(far["r_fm"]), radius.baseline(100, 0))
            dev.write_text(data)
            subprocess.run(cmd, check=True)
            self.assertEqual(snapshot, output.read_text())
            dev.write_text("invalid\n")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            rows = list(csv.DictReader(output.read_text().splitlines()))
            self.assertEqual([r["stage"] for r in rows], ["baseline", "baseline"])


if __name__ == "__main__":
    unittest.main()
