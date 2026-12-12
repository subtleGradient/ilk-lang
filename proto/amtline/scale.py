#!/usr/bin/env python3
"""Native run-steps per second summed over P processes, each running batches of law-K (or LAW) jobs flat out.
    python amtline/scale.py [LAW] [N] [P ...]"""
import multiprocessing as mp, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtflow" / "cavity"), str(HERE.parent / "amtstream")]
import lines, rung0b  # noqa: E402


def burn(a):
    law, N, seconds = a
    j0 = next(j for j in rung0b.jobs() if j["N"] == 800 and j["ext"] == "line" and j["case"] == "hM_rc" and j["law"] == law)
    jobs = [dict(j0, N=N, G=j0["G"] * (1 + 0.01 * i)) for i in range(16)]
    lines.run(jobs[:4], T=0.2, regularized=True)
    t0 = time.perf_counter(); n = 0
    while time.perf_counter() - t0 < seconds:
        n += sum(r["steps"] for r in lines.run(jobs, T=1.0, regularized=True))
    return n / (time.perf_counter() - t0)


if __name__ == "__main__":
    law = sys.argv[1] if len(sys.argv) > 1 else "K"
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 800
    for P in [int(x) for x in sys.argv[3:]] or [1, 2, 4, 8]:
        with mp.get_context("spawn").Pool(P) as pool:
            r = pool.map(burn, [(law, N, 4.0)] * P)
        print(f"law {law} N{N} tier {lines.bound_tier()}: {P} processes: {sum(r):9.0f} run-steps/s  ({sum(r) / P:8.0f} per process)", flush=True)
