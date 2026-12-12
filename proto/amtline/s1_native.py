#!/usr/bin/env python3
"""S1 of the shatter sweep, natively: sweep1d.py's jobs through the 400 marks of its work() (0.1 .. 9.9 turns, then 10 .. 300), rows only, timed.
    python amtline/s1_native.py [EVERY_NTH] [PROCS]     (run with a Python that has numba: the oracle imports core1d)"""
import multiprocessing as mp, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtflow" / "shatter"), str(HERE.parent / "amtstream")]
import lines, sweep1d  # noqa: E402
MARKS = [0.1 * i for i in range(1, 100)] + list(range(10, 301))


def work(jb):
    t0 = time.process_time()
    r = lines.s1_jobs(jb, MARKS, regularized=True)
    return r, time.process_time() - t0


if __name__ == "__main__":
    nth = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    J = sweep1d.jobs()[::nth]
    J.sort(key=lambda j: (j["law"]["press"], j["law"]["load"], j["law"]["test"], j["law"]["broken"], bool(j.get("ideal"))))
    chunks = [J[i:i + 16] for i in range(0, len(J), 16)]
    t0 = time.time()
    with mp.get_context("spawn").Pool(procs) as p:
        parts = list(p.imap(work, chunks))
    res = [r for part, _ in parts for r in part]
    cpu = sum(c for _, c in parts)
    w = time.time() - t0
    steps = sum(r["steps"] for r in res)
    import collections
    print(f"{len(J)} of {len(sweep1d.jobs())} S1 jobs through {len(MARKS)} marks on {procs} processes ({lines.bound_tier()}): {w:.0f} s wall, {steps} run-steps; {cpu:.0f} CPU-seconds = {cpu / steps * 1e6:.0f} us per run-step; "
          f"numba+numpy at 0.95 ms/step would need {steps * 0.95e-3:.0f} core-seconds: x{steps * 0.95e-3 / cpu:.1f} in CPU time")
    print("outcomes:", collections.Counter(r["dead"] for r in res))
    print("last turns reached:", sorted(collections.Counter(int(r["rows"][-1]["turn"]) for r in res).items())[:10])
