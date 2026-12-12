#!/usr/bin/env python3
"""Native steps per second: B copies of one kind of job (parameters varied a little), one process, per tier and per law.
    python amtline/bench.py [B] [N] [T] [tier ...]"""
import sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtflow" / "cavity"), str(HERE.parent / "amtstream")]
import lines, rung0b  # noqa: E402
B = int(sys.argv[1]) if len(sys.argv) > 1 else 16
N = int(sys.argv[2]) if len(sys.argv) > 2 else 800
T = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
tiers = sys.argv[4:] or [None]
base = {j["id"]: dict(j, N=N) for j in rung0b.jobs() if j["N"] == 800 and j["ext"] == "line" and j["case"] == "hM_rc"}
rng = np.random.default_rng(0)
for tier in tiers:
    for law in (sys.argv[4].split(',') if False else "KTSQIYN"):
        j0 = next(j for j in base.values() if j["law"] == law)
        jobs = [dict(j0, G=j0["G"] * (1 + 0.01 * rng.standard_normal())) for _ in range(B)]
        lines.run(jobs[:4], T=0.25, tier=tier, regularized=True)                                          # warm
        t0 = time.perf_counter(); r = lines.run(jobs, T=T, tier=tier, regularized=True); w = time.perf_counter() - t0
        st = sum(x["steps"] for x in r)
        print(f"tier {tier or lines.bound_tier():10s} law {law} N{N}: {st} run-steps in {w:6.2f}s = {w / st * 1e6:7.1f} us/run-step  {st / w:9.0f} run-steps/s  (dead {sum(x['dead'] is not None for x in r)})", flush=True)
