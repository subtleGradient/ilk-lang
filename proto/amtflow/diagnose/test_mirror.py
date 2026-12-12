#!/usr/bin/env python3
"""Mirror and start-point tests of the core tracker's two start-dependent operations (numpy only, light).
python3 proto/amtflow/diagnose/test_mirror.py"""
import sys
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent)]
import cores  # noqa: E402
import topo  # noqa: E402


def trefoil(n=480, mirror=False, phase=0.0):
    s = np.linspace(0, 2 * np.pi, n, endpoint=False) + phase * 2 * np.pi / n
    X = np.stack([np.sin(s) + 2 * np.sin(2 * s), np.cos(s) - 2 * np.cos(2 * s), -np.sin(3 * s)], 1) * 0.25
    return X * np.array([-1.0, 1, 1]) if mirror else X


class Tests(unittest.TestCase):
    def test_dmin_does_not_depend_on_the_start_or_a_reflection(self):
        X = trefoil()
        ex = float(np.linalg.norm(X.max(0)))
        outs, olds = [], []
        for Y in (X, trefoil(phase=0.31), trefoil(phase=0.77), trefoil(mirror=True, phase=0.5), np.roll(trefoil(mirror=True, phase=0.13)[::-1], 11, 0)):
            s = np.linalg.norm(np.roll(Y, -1, 0) - Y, axis=1).sum()
            outs.append(cores.min_gap_fine(Y, s / 6))
            olds.append(topo.min_gap(Y, s / 6))
        self.assertLess(np.ptp(outs) / outs[0], 2e-6)
        self.assertGreater(np.ptp(olds) / olds[0], 1e-5)       # the old search moved with the phase (it is a sampled minimum)
        self.assertLessEqual(outs[0], olds[0] + 1e-12)          # and the refined one is never above the sampled one

    def test_refined_gap_of_two_circles(self):
        t = np.linspace(0, 2 * np.pi, 480, endpoint=False)
        # one closed curve passing close to itself: a figure-eight-like stretched ring; gap known in closed form is not needed:
        # a circle's diametrically opposite points are 2R apart, and no pair beyond excl is closer
        R = 0.7
        C = np.stack([R * np.cos(t), R * np.sin(t), 0 * t], 1)
        self.assertAlmostEqual(cores.min_gap_fine(C, 2 * np.pi * R / 6, up=16), 2 * R * np.sin(np.pi / 6 / 1) * 1.0, places=3)

    def test_median_over_all_stations_is_start_independent(self):
        rng = np.random.default_rng(1)
        n = 480
        G = 1.3 + 0.004 * np.sin(np.arange(n) * 2 * np.pi * 3 / n) + 0.001 * rng.normal(size=n)   # a station value along the line
        by16 = [np.median(np.roll(G, -p)[np.arange(16) * n // 16]) for p in range(30)]
        all_ = [np.median(np.roll(G, -p)) for p in range(30)]
        self.assertGreater(np.ptp(by16) / np.mean(by16), 1e-3)  # the v1 statistic moves with the start by more than the 1e-3 limit
        self.assertEqual(np.ptp(all_), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
