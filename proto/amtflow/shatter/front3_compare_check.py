"""Synthetic archive controls only; substitute samples for the time integrator."""
from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

import front3
import front3_compare


class CompareCheck(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.paths = []
        s = front3.Setup(n=5, dx=.5, steps=7, stride=3, drive_steps=4)
        x, _, z = np.indices((5,)*3)*s.dx
        left = np.stack((3*z, x, -x), axis=-1)
        right = np.stack((-z, z, 2*x), axis=-1)
        for side, field in (("both", left+right), ("left", left), ("right", right)):
            path = Path(tmp.name)/f"{side}.npz"
            samples = [(i, None, i*field) for i in (0, 3, 4, 6, 7)]
            with patch.object(front3, "frames", return_value=samples):
                front3.record(replace(s, sides=side), path)
            self.paths.append(path)
        with np.load(self.paths[0], allow_pickle=False) as data:
            self.original = dict(data)

    def rewrite(self, **changes):
        np.savez(self.paths[0], **{**self.original, **changes})

    def test_cli_exact_sum(self):
        report = subprocess.check_output([sys.executable, front3_compare.__file__, *self.paths])
        rows = [json.loads(line) for line in report.splitlines()]
        self.assertEqual([r["step"] for r in rows], [0, 3, 4, 6, 7])
        for row in rows:
            for name in ("velocity", "dz_vx", "dx_vz", "curl_y"):
                self.assertEqual(row[name]["max_abs"], 0.)

    def test_signed_terms_and_cancellation(self):
        v = self.original["velocity"].copy()
        x, _, z = np.indices((5,)*3)*.5
        v[1:3, ..., 0] -= 2*z
        v[1, ..., 2] += x
        v[2, ..., 2] -= 2*x
        v[3, 4, 2, 0, 1] -= 8
        self.rewrite(velocity=v)
        rows = list(front3_compare.compare(*self.paths))
        self.assertEqual(rows[1]["dz_vx"]["signed"], -2.)
        self.assertEqual(rows[1]["dx_vz"]["signed"], 1.)
        self.assertEqual(rows[1]["curl_y"], dict(max_abs=3., signed=-3., site=[1, 1, 1]))
        self.assertEqual(rows[2]["curl_y"]["max_abs"], 0.)
        self.assertEqual(rows[2]["dx_vz"]["signed"], -2.)
        self.assertEqual(rows[3]["velocity"], dict(max_abs=8., signed=-8., site=[4, 2, 0, 1]))

    def test_reject_corruption(self):
        v = self.original["velocity"]
        bad = v.copy()
        bad[-1, 0, 1, 1, 1] = np.inf
        for changes in (dict(velocity=bad), dict(velocity=v[..., :2]), dict(dx=2.),
                        dict(steps=[0, 3, 5, 6, 7]), dict(steps=[0, 3, 3, 6, 7])):
            self.rewrite(**changes)
            with self.subTest(key=next(iter(changes))), self.assertRaises(ValueError):
                next(front3_compare.compare(*self.paths))

    def test_reject_provenance(self):
        for key, value in (("source_sha256", "0"*64), ("axes", "zyx"), ("numpy", "other"),
                           ("physics", {}), ("offset", .5), ("sides", "right")):
            meta = json.loads(self.original["metadata"].item())
            target = meta["setup"] if key in meta["setup"] else meta
            target[key] = value
            self.rewrite(metadata=json.dumps(meta))
            with self.subTest(key=key), self.assertRaises(ValueError):
                next(front3_compare.compare(*self.paths))


if __name__ == "__main__":
    unittest.main(verbosity=2)
