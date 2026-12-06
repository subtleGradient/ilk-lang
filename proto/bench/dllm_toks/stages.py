#!/usr/bin/env python3
"""Wall-clock stage breakdown of one denoising step, per thread count, from a lib built with cells/denoise_staged.c.

    python3 -I stages.py LIB L THREADS[,THREADS...] [REPS]

Opens the model once per thread count (DLLM_THREADS), runs 2 warm steps and REPS timed steps over a row of L ids
whose last 64 are masked (as hooks.workload's L<n>), and prints each stage's share and the 1/5/15-min load.
Prototype, not evidence.
"""
from __future__ import annotations

import ctypes
import os
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "dllm"))
import dllm_ctypes  # noqa: E402
import dllm_paths  # noqa: E402

NAMES = ["rmsnorm×2", "qkv gemm", "heads (qknorm, rope, vT)", "attention", "o gemm", "gate|up gemm", "swiglu",
         "down gemm", "vocab head", "", "", "total"]


def main(argv):
    lib, L, threads = argv[1], int(argv[2]), [int(t) for t in argv[3].split(",")]
    reps = int(argv[4]) if len(argv) > 4 else 5
    for t in threads:
        os.environ["DLLM_THREADS"] = str(t)
        cl = ctypes.CDLL(lib, mode=ctypes.RTLD_LOCAL)
        m = dllm_ctypes.Model(cl, str(dllm_paths.weights_file()))
        ns = (ctypes.c_double * 12).in_dll(cl, "dn_stage_ns")
        ids = np.random.default_rng(0).integers(0, 151643, L).astype(np.int32)
        ids[-min(64, L):] = m.mask_id
        for _ in range(2):
            m.denoise(ids)
        for i in range(12):
            ns[i] = 0.0
        la0 = os.getloadavg()
        wall = []
        for _ in range(reps):
            t0 = time.perf_counter(); m.denoise(ids); wall.append(time.perf_counter() - t0)
        la1 = os.getloadavg()
        tot = ns[11] / reps
        print(f"L={L} threads={t}: step median {1e3 * np.median(wall):.0f} ms (min {1e3 * min(wall):.0f}); "
              f"load {la0[0]:.1f}->{la1[0]:.1f}")
        rest = tot
        for i, n in enumerate(NAMES[:9]):
            v = ns[i] / reps
            rest -= v
            print(f"   {n:26s} {v / 1e6:8.1f} ms {100 * v / tot:5.1f}%")
        print(f"   {'(embed, mask, merge, ...)':26s} {rest / 1e6:8.1f} ms {100 * rest / tot:5.1f}%", flush=True)
        m.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
