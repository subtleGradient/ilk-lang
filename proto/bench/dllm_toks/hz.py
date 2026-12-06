#!/usr/bin/env python3
"""Price the Horizon Constant candidate (coronagraph r2): a certified skip of the vocabulary head at positions that
cannot win this step's commit ranking. Reference = the same position's state at the previous step (its zl and lse
are known). With Lmax = max_v |e_v|, r = |h_p - h_p(prev)|:  conf_p <= exp(zl_prev - lse_prev + 2 Lmax r).
A position is skippable when that ceiling is below the step's winning confidence (a lower bound on the bar, so the
count is an upper bound on what a real implementation could skip). Exact by construction, if it fires.

    python3 -I hz.py LIB [ID ...]        (lib from build.sh with +cells/denoise_cache.c; uses ilk_denoise)
"""
import ctypes, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "dllm"))
import dllm_ctypes, dllm_paths

lib = ctypes.CDLL(sys.argv[1], mode=ctypes.RTLD_LOCAL)
ids = sys.argv[2:] or ["prose-short", "chat-math"]
W = dllm_paths.weights_file()
E = np.memmap(W, np.float32, "r", 0, (151936, 1024))
Lmax = max(float(np.sqrt((np.asarray(E[i:i + 8192], np.float64) ** 2).sum(1)).max()) for i in range(0, 151936, 8192))
m = dllm_ctypes.Model(lib, str(W))
f = lib.proto_hm; f.restype = ctypes.c_long
f.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_long, ctypes.POINTER(ctypes.c_float)]
gens = {json.loads(l)["id"]: json.loads(l) for l in open(dllm_paths.GOLDEN / "generations.jsonl")}
print(f"Lmax = max |e_v| = {Lmax:.3f}")
for gid in ids:
    g = gens[gid]; P = len(g["prompt_ids"]); N, bs = g["max_new_tokens"], g["block_size"]
    x = np.array(list(g["prompt_ids"]) + [m.mask_id] * N, np.int32)
    prev = {}
    rs, skip, total = [], 0, 0
    for step in range(N):
        b = step // bs; lo, hi = P + b * bs, P + (b + 1) * bs
        top, conf, zl, lse = m.denoise(x, lo, hi)
        cols = [lo + i for i in range(bs) if top[i] >= 0]
        H = np.zeros((len(cols), 1024), np.float32)
        f(m.h, len(x), len(cols), H.ctypes.data_as(ctypes.POINTER(ctypes.c_float)))
        bar = float(conf[top >= 0].max())
        for i, p in enumerate(cols):
            if p in prev:
                hp, zp, lp = prev[p]
                r = float(np.linalg.norm(H[i].astype(np.float64) - hp))
                rs.append(r); total += 1
                skip += int(zp - lp + 2 * Lmax * r < np.log(bar))
            prev[p] = (H[i].astype(np.float64), float(zl[p - lo]), float(lse[p - lo]))
        best = int(np.argmax(np.where(top >= 0, conf, -np.inf)))
        x[lo + best] = top[best]
    rs = np.array(rs)
    print(f"{gid}: r = |h_p - h_p(prev)| median {np.median(rs):.3f}, p10 {np.percentile(rs, 10):.3f}, "
          f"min {rs.min():.4f}; 2*Lmax*r median {2 * Lmax * np.median(rs):.1f} nats; "
          f"head rows certifiably skippable {skip}/{total} ({100 * skip / max(total, 1):.1f}%)", flush=True)
m.close()
