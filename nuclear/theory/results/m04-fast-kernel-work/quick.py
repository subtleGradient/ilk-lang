#!/usr/bin/env python3
"""Development check: a few kernel calls of main(), upstream Python against the C, with times (one BLAS thread).

    quick.py [COLUMN:INDEX ...]    INDEX counts that kernel's calls in main(); default: one of each shape listed
"""
import os
import sys

for _v in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "proto/m04core.ilk"))
import m04core  # noqa: E402

DEFAULT = ["slater:0", "slater:3", "slater:111", "slater:510", "slater:168", "slater:2190", "slater:2414",
           "slater:2664", "slater:2774", "slater:2897", "slater:2987", "slater:2972",
           "box:0", "box:508", "box:2412", "box:2662", "box:2878", "box:3001", "box:3091",
           "gordon:0", "gordon:3", "gordon:166", "gordon:508", "gordon:509",
           "r2:0", "r2:508", "r2:2395", "r2:2966"]


def rel(got, ref):
    if isinstance(ref, dict):
        got, ref = (tuple(a for n in sorted(d) for a in d[n]) for d in (got, ref))
    got, ref = (got if isinstance(got, tuple) else (got,)), (ref if isinstance(ref, tuple) else (ref,))
    out = []
    for g, r in zip(got, ref):
        scale = np.max(np.abs(r))
        out.append(float(np.max(np.abs(g - r)) / (scale if scale > 0 else 1.0)))
    return out


def main():
    m04, calls = m04core.setup()
    k = m04core.Kernels(m04, nthreads=int(os.environ.get("NT", "1")))
    worst = 0.0
    for spec in sys.argv[1:] or DEFAULT:
        col, idx = spec.split(":")
        args = calls[col][int(idx)]
        cu = args[2] if col == "slater" else args[0] if col == "q2" else args[1]
        al = args[6] if col == "slater" else args[5] if col in ("box", "gordon") else args[2] if col == "q2" else args[3]
        t = time.perf_counter()
        ref = getattr(m04, m04core.FUNCTIONS[col])(*args)
        tp = time.perf_counter() - t
        k.call(col, args)
        t = time.perf_counter()
        got = k.call(col, args)
        tc = time.perf_counter() - t
        r = rel(got, ref)
        worst = max(worst, *r)
        s = k.stats or {}
        print(f"{spec:12s} p{len(cu[0])} n{len(cu[3])} E{len(al):<4d} py {tp:8.4f} s  C {tc:8.4f} s  x{tp / tc:6.1f}  "
              f"rel {' '.join(f'{x:.1e}' for x in r)}  pts {s.get('points')} pairs {s.get('pairs')}", flush=True)
    print(f"worst relative difference {worst:.2e}; tier {k.tier}, threads {k.nthreads}")


if __name__ == "__main__":
    main()
