"""Manufactured controls for the 3D front driver. No particle evidence."""
from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

from front3 import Setup, acceleration, frames, record, rotation


class FrontCheck(unittest.TestCase):
    def setUp(self):
        self.s = Setup(n=13, steps=23, drive_steps=6, stride=5, offset=2.)

    def test_mixed_derivatives(self):
        s = replace(self.s, dx=.5)
        x, y, z = np.indices((s.n,)*3)*s.dx
        # div(x²+yz, xy+z², yz+xz) = 4x+y. Laplacian = (2,2,0).
        u = np.stack((x*x+y*z, x*y+z*z, y*z+x*z), axis=-1)
        expected = np.array([4 + 10/(3*137.036), 1 + 7/(3*137.036), 0.])
        np.testing.assert_allclose(acceleration(u, s), np.broadcast_to(expected, (11,11,11,3)),
                                   rtol=1e-15, atol=0)

    def test_curl_cancellation(self):
        x, _, z = np.indices((7,)*3, dtype=float)
        v = np.stack((z, 0*x, x), axis=-1)
        self.assertEqual(rotation(v, 1.)["curl_y"], 0.)
        v[..., 2] *= -1
        self.assertEqual(rotation(v, 1.)["curl_y"], 2.)

    def test_rest_and_rejection(self):
        for _, u, v in frames(replace(self.s, sides="none")):
            self.assertFalse(u.any() or v.any())
        for bad in (dict(dt=1.), dict(dx=0.), dict(dt=np.nan), dict(offset=20.)):
            with self.assertRaises(ValueError):
                next(frames(replace(self.s, **bad)))

    def test_release_and_replay(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"replay.npz"
            record(self.s, path)
            with np.load(path, allow_pickle=False) as data:
                self.assertEqual(data["steps"].tolist(), [0,5,6,10,15,20,23])
                v = data["velocity"]
                self.assertFalse(v[0].any())
                self.assertTrue(v[1, 0].any())
                self.assertFalse(v[2:, [0,-1]].any())
                self.assertTrue(v[-1, 1:-1].any())
                setup = Setup(**json.loads(data["metadata"].item())["setup"])
                for i, (_, u, replay) in enumerate(frames(setup)):
                    np.testing.assert_array_equal(v[i], replay)
                    if i >= 2:
                        self.assertFalse(u[[0,-1]].any())

    def test_mirror_and_superposition(self):
        s = self.s
        cases = [s, replace(s, offset=-s.offset), replace(s, sides="left"), replace(s, sides="right")]
        for both, mirror, left, right in zip(*(frames(case) for case in cases)):
            for i in (1, 2):
                np.testing.assert_allclose(both[i], left[i]+right[i], atol=1e-15, rtol=0)
                reflected = mirror[i][:,:,::-1]*[1,1,-1]
                np.testing.assert_allclose(both[i], reflected, atol=1e-15, rtol=0)

    def test_cli_report(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)/"small.npz"
            report = subprocess.check_output([
                sys.executable, Path(__file__).with_name("front3.py"), out,
                "--n", "9", "--steps", "7", "--drive-steps", "5", "--stride", "3"])
            rows = [json.loads(line) for line in report.splitlines()]
            with np.load(out, allow_pickle=False) as data:
                self.assertEqual([row["step"] for row in rows], data["steps"].tolist())
                self.assertEqual([row["driving"] for row in rows], [False, True, False, False, False])


if __name__ == "__main__":
    unittest.main(verbosity=2)
