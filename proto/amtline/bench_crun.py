#!/usr/bin/env python3
"""crun's native run-steps per second with full lanes (B identical-law jobs of varying a0), one process, per tier; and the oracle's us/step (numba + numpy) when it is importable.
    python amtline/bench_crun.py [B] [N] [turns] [tier ...]"""
import math, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtline.ilk"), str(HERE.parent / "amtflow" / "shatter"), str(HERE.parent / "amtstream")]
import hooks, lines  # noqa: E402
B = int(sys.argv[1]) if len(sys.argv) > 1 else 16
N = int(sys.argv[2]) if len(sys.argv) > 2 else 600
turns = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
tiers = sys.argv[4:] or [None]
core = hooks._core1d()
L = core.Law()
rng = np.random.default_rng(0)
for broken in (1, 3):
    pcv = np.full(B, L.pc, np.float32); law = np.tile(np.array([L.de, L.tresca_k, L.heal, L.tr, L.place, L.mu, 1.0], np.float32), (B, 1)); alp = np.full(B, L.alpha, np.float32); clv = np.full(B, L.cl, np.float32)
    a0 = (3.0 * (1 + 0.05 * rng.standard_normal(B))).astype(np.float32)
    geo = np.stack([a0, np.ones(B, np.float32)], 1)
    ro = np.full(B, 1000.0, np.float32)
    T = 2 * math.pi * a0 / core.wall_speed("K", 0.5)
    R = 1 + int(4 * turns)
    tm = (np.arange(R)[None, :] * 0.25 * T[:, None]).astype(np.float32)
    for tier in tiers:
        lines.call_crun((pcv, law, alp, clv, geo, ro, tm), 4, N, 40 * N // 600, 2, (0, 0, 0, broken, 0), 20, tier, regularized=True)
        t0 = time.perf_counter()
        r, st = lines.call_crun((pcv, law, alp, clv, geo, ro, tm), B, N, 40 * N // 600, R, (0, 0, 0, broken, 0), 10 ** 7, tier, regularized=True)
        w = time.perf_counter() - t0
        steps = r[:, R, 0].sum()
        print(f"tier {tier or lines.bound_tier():10s} broken={'YTQNIHK'[broken]}  N{N}: {int(steps)} run-steps in {w:.2f} s = {w / steps * 1e6:6.1f} us/run-step  {steps / w:8.0f} run-steps/s  (dead {sorted(set(r[:, R, 1].tolist()))})", flush=True)
s = core.Run(L, 3.0, N=N, n0=40 * N // 600, strict=False)
for _ in range(20):
    s.step()
t0 = time.perf_counter()
for _ in range(300):
    s.step()
print(f"oracle (numba kernels + numpy): {(time.perf_counter() - t0) / 300 * 1e6:.0f} us/step")
