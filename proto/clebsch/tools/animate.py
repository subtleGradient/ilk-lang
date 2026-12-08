#!/usr/bin/env python3
"""animate: run the AMT fluid forward in time (clebsch.ilk relax with damp >= 0: Newton's second law, never arrested)
and save frames for tools/viewer.html. Every frame records the knot cores (points where n3 < -0.5, the preimage of the
south pole, coloured by the twist angle atan2(n2, n1)), the energy and the Hopf charge, so a "decay from one pattern to
another" is measured, not drawn.

Scenes (each a rule of its arguments only):
  relax    A, seed: the arrested flow itself from the initial rule to a steady knot (key frames of the relaxation)
  breathe  A: a relaxed knot squeezed by 20%, then let go (damp 0): does it ring and keep its charge?
  collide  speed: two relaxed A=1 knots side by side, pushed together (v = -u.grad n): do they merge to A=2?
  decay    A, seed: a torus map Z1^a/Z0^b of charge A (the initial rule), released with light drag: what does it
           become?

  python3 proto/clebsch/tools/animate.py SCENE [--A 2] [--seed 0] [--zeta 0.02] [--N 64] [--hq 160] [--frames 80]
                                              [--every 40] [--damp 0.0] [--speed 0.5] [--tier vulkan] [--out FILE]
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "ref"))
sys.path.insert(0, str(HERE))
import spec as S                     # noqa: E402
import clebsch_ctypes as CT           # noqa: E402


def cores(n, h, cap=6000, seed=0):
    """the knot cores: lattice points with n3 < -0.5, as [x, y, z, hue in 0..1], at most cap of them."""
    N = n.shape[1]
    idx = np.argwhere(n[2] < -0.5)
    if len(idx) > cap:
        idx = idx[np.random.default_rng(seed).choice(len(idx), cap, replace=False)]
    x = (idx - (N - 1) / 2) * h
    hue = (np.arctan2(n[1][tuple(idx.T)], n[0][tuple(idx.T)]) / (2 * math.pi)) % 1.0
    return np.round(np.column_stack([x, hue]), 3).tolist()


def relaxed(N, h, hq, A, seed, zeta, tier, laps=10, steps=400):
    bt = CT.Batch(S.init(N, h, A, seed, 1.2 * A ** (1 / 3))[None], np.array([[zeta, 0.0, -1.0, 0.0]]), hq)
    for _ in range(laps):
        bt.run(steps, tier)
    return bt.fields()[0]


def shift(n, d):
    """the field moved by d lattice points along x (vacuum fills in)."""
    m = np.roll(n, d, axis=1)
    if d > 0:
        m[:, :d] = np.array([0, 0, 1.0])[:, None, None, None]
    elif d < 0:
        m[:, d:] = np.array([0, 0, 1.0])[:, None, None, None]
    return m


def combine(a, b):
    """two separated knots in one field: through W = (n1 + i n2)/(1 + n3), the sum of the two stereographic maps."""
    wa = (a[0] + 1j * a[1]) / (1 + a[2] + 1e-12)
    wb = (b[0] + 1j * b[1]) / (1 + b[2] + 1e-12)
    return S.n_from_w(wa + wb)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene", choices=["relax", "breathe", "collide", "decay"])
    ap.add_argument("--A", type=int, default=2)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--zeta", type=float, default=0.02)
    ap.add_argument("--N", type=int, default=64)
    ap.add_argument("--hq", type=int, default=160)
    ap.add_argument("--frames", type=int, default=80)
    ap.add_argument("--every", type=int, default=40)
    ap.add_argument("--damp", type=float, default=0.0)
    ap.add_argument("--speed", type=float, default=0.5)
    ap.add_argument("--tier", default="vulkan")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    N, hq = a.N, a.hq
    h = hq / 1024
    damp = a.damp
    v0 = None
    if a.scene == "relax":
        n0, damp = S.init(N, h, a.A, a.seed, 1.2 * a.A ** (1 / 3)), -1.0
    elif a.scene == "breathe":
        r = relaxed(N, h, hq, a.A, a.seed, a.zeta, a.tier)
        X, Y, Z = S.grid(N, h)                     # squeeze: sample the relaxed field at 1/0.8 of each position
        from scipy.ndimage import map_coordinates
        c = np.stack([X, Y, Z]) / 0.8 / h + (N - 1) / 2
        n0 = np.stack([map_coordinates(r[k], c, order=1, mode="nearest") for k in range(3)])
        n0 /= np.sqrt((n0 * n0).sum(0))
        S._pin(n0)
    elif a.scene == "collide":
        r = relaxed(N, h, hq, 1, a.seed, a.zeta, a.tier)
        d = int(round(1.6 / h))
        left, right = shift(r, -d), shift(r, d)
        n0 = combine(left, right)
        S._pin(n0)
        gl = np.gradient(left, h, axis=1)          # each knot moves toward the other: v = -u dn/dx
        gr = np.gradient(right, h, axis=1)
        v0 = -a.speed * gl + a.speed * gr
    else:
        n0 = S.init(N, h, a.A, a.seed, 1.2 * a.A ** (1 / 3))
    bt = CT.Batch(n0[None], np.array([[a.zeta, 0.0, damp, 0.0]]), hq)
    if v0 is not None:
        v = v0 - (v0 * n0).sum(0) * n0
        bt.v[:] = v.astype(np.float32).reshape(-1)
    frames, t0 = [], time.time()
    for f in range(a.frames):
        n = bt.fields(accepted=damp < 0)[0]
        o = S.observe(n, h, a.zeta, 0.0)
        frames.append({"t": f * a.every, "E": o["E_norm"], "Q": o["Q"], "r": o["r_rms"], "load": o["load_max"],
                       "points": cores(n, h, seed=f)})
        print(f"frame {f:3d} step {f * a.every:6d}  E/NORM {o['E_norm']:.4f}  Q {o['Q']:+.3f}  r {o['r_rms']:.3f}  "
              f"load {o['load_max']:.2f}  {len(frames[-1]['points'])} core points", flush=True)
        bt.run(a.every, a.tier)
    out = Path(a.out or HERE / "runs" / f"anim-{a.scene}-A{a.A}-z{a.zeta}-{time.strftime('%Y%m%d-%H%M%S')}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"scene": a.scene, "args": vars(a), "h": h, "N": N, "dt_note": "steps of the arrested or free flow; dt adapts in relax mode",
                               "wall_s": time.time() - t0, "frames": frames}))
    print(f"wrote {out} ({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
