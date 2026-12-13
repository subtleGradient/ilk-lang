"""Synthetic tensor codec and stencil-halo controls. No physical trajectories."""
from pathlib import Path
import tempfile
import unittest

import numpy as np

import amt_record
import amt_sample


class Recording(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)/"grid.amt"

    def test_full_grid_and_patch(self):
        rng = np.random.default_rng(3)
        samples = rng.uniform(-1e-6, 1e-6, (5, 10, 33, 33, 33))
        samples[:, 0] += .999
        samples[0] = 0.
        samples[0, 0] = 1.
        samples[2, 9, 13, 14, 15] = -1e-25
        amt_record.write(self.path, iter(samples), shape=(5, 33, 33, 33), dct=.125, dx=.5)
        self.assertEqual(self.path.stat().st_size, 40+samples.nbytes)
        stored, spacing = amt_record.read(self.path)
        self.assertEqual(spacing, (.125, .5))
        self.assertFalse(stored.flags.writeable)
        self.assertEqual(samples.tobytes(), stored.tobytes())
        box = np.s_[1:4, :, 11:16, 12:17, 13:18]
        self.assertEqual(samples[box].tobytes(), stored[box].tobytes())
        patch = stored[box].swapaxes(0, 1)
        np.testing.assert_array_equal(amt_sample.static_pressure(patch, .5), samples[box][:, 0]*.5)
        h = (.125, .5, .5, .5)
        full = amt_sample.weak_divergence(samples.swapaxes(0, 1), h)
        np.testing.assert_array_equal(amt_sample.weak_divergence(patch, h),
                                      full[:, 1:2, 11:14, 12:15, 13:16])

    def test_skew_history(self):
        a = np.random.default_rng(41).normal(size=(3, 6, 5, 7, 9))
        opts = dict(shape=(3, 5, 7, 9), dct=.8, dx=1., skew_only=True)
        amt_record.write(self.path, a[..., ::-1], **opts)
        with self.assertRaises(ValueError):
            amt_record.read(self.path)
        stored, spacing = amt_record.read(self.path, skew_only=True)
        self.assertEqual(spacing, (.8, 1.))
        self.assertEqual(stored.tobytes(), a[..., ::-1].tobytes())
        self.path.unlink()
        a[-1, 0, 0, 0, 0] = np.nan
        with self.assertRaises(ValueError):
            amt_record.write(self.path, a, **opts)
        with self.assertRaises(ValueError):
            amt_record.read(self.path, skew_only=True)

    def test_bad_records(self):
        frame = np.zeros((10, 3, 4, 5))
        frame[0] = 1.
        opts = dict(shape=(2, 3, 4, 5), dct=.125, dx=.5)
        with self.assertRaises(ValueError):
            amt_record.write(self.path, [frame]*2, **{**opts, "dx": 0.})
        for count in (1, 3):
            with self.assertRaises(ValueError):
                amt_record.write(self.path, [frame]*count, **opts)
            with self.assertRaises(ValueError):
                amt_record.read(self.path)
            self.path.unlink()
        amt_record.write(self.path, [frame]*2, **opts)
        with self.path.open("ab") as file:
            file.write(b"x")
        with self.assertRaises(ValueError):
            amt_record.read(self.path)
        self.path.unlink()
        frame[0, 1, 1, 1] = 0.
        with self.assertRaises(ValueError):
            amt_record.write(self.path, [frame]*2, **opts)


if __name__ == "__main__":
    unittest.main(verbosity=2)
