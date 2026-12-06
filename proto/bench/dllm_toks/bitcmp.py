#!/usr/bin/env python3
"""Bitwise comparison of two prototype libs' denoise outputs on the golden rows, plus their warm step time.

    python3 -I bitcmp.py LIB_A LIB_B [REPS]

Runs every golden/rows.jsonl row through LIB_A, then (after closing it) LIB_B, one model in memory at a time, and
reports per row whether top, conf, zl and lse are bit-identical, then the median warm step time of each lib on the
L=291 row of the 256-token generation's shape (hooks.workload's L291). Prototype, not evidence.
"""
import ctypes, json, os, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "dllm"))
import dllm_ctypes, dllm_paths

rows = [json.loads(l) for l in open(dllm_paths.GOLDEN / "rows.jsonl")]
reps = int(sys.argv[3]) if len(sys.argv) > 3 else 5
out = {}
for lib in sys.argv[1:3]:
    m = dllm_ctypes.Model(ctypes.CDLL(lib, mode=ctypes.RTLD_LOCAL), str(dllm_paths.weights_file()))
    res = [m.denoise(r["ids"]) for r in rows]
    ids = np.random.default_rng(0).integers(0, 151643, 291).astype(np.int32); ids[-64:] = m.mask_id
    for _ in range(2): m.denoise(ids)
    ts = []
    la = os.getloadavg()[0]
    for _ in range(reps):
        t = time.perf_counter(); m.denoise(ids); ts.append(time.perf_counter() - t)
    out[lib] = (res, float(np.median(ts)), la, os.getloadavg()[0])
    m.close()
(ra, ta, *la), (rb, tb, *lb) = out[sys.argv[1]], out[sys.argv[2]]
same = 0
for r, a, b in zip(rows, ra, rb):
    eq = all(np.array_equal(x.view(np.uint32) if x.dtype == np.float32 else x, y.view(np.uint32) if y.dtype == np.float32 else y)
             for x, y in zip(a, b))
    same += eq
    if not eq:
        print(f"  row {r['id']}: DIFFERS (max |Δ zl| {np.nanmax(np.abs(a[2] - b[2])):.3g})")
print(f"bit-identical rows: {same}/{len(rows)}")
print(f"L=291 step median: A {1e3 * ta:.0f} ms (load {la[0]:.1f}->{la[1]:.1f}), B {1e3 * tb:.0f} ms (load {lb[0]:.1f}->{lb[1]:.1f})")
