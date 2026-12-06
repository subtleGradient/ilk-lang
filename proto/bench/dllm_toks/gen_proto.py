#!/usr/bin/env python3
"""Timed generations with prototype samplers/steps, scored against the golden tokens (task-dllm-max-tokens-per-second).

    python3 -I gen_proto.py LIB MODE [ID ...] [--new N] [--k K] [--refresh R]

MODE
  exact    ilk_denoise every step (the shipped path; a baseline in the same process)
  cache    proto_denoise_cached (cells/denoise_cache.c): a full step at every block start (and every R steps when
           --refresh R > 0), the block's columns only against cached K/V between (CONTRACT change)
Both use the README sampler: low-confidence remasking, temperature 0; --k commits K tokens per step (steps =
new / K: the standard steps knob, a CONTRACT change when K > 1). Ids from golden/generations.jsonl (default
chat-dfs chat-math prose-short code-python). Golden tokens exist for 128 new tokens; --new 256 compares the first
128 against them only when the run used the golden schedule (k=1), else reports agreement on the overlap.

Prints per generation: wall s, tokens/s, ms/step, token agreement with golden (fraction of positions equal), first
divergence, and the 1-min load. Prototype, not evidence.
"""
from __future__ import annotations

import argparse
import ctypes
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "dllm"))
import dllm_ctypes  # noqa: E402
import dllm_paths  # noqa: E402

_i32p = ctypes.POINTER(ctypes.c_int32)
_f32p = ctypes.POINTER(ctypes.c_float)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lib"); ap.add_argument("mode", choices=["exact", "cache"])
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--new", type=int, default=128); ap.add_argument("--k", type=int, default=1)
    ap.add_argument("--refresh", type=int, default=0); ap.add_argument("--block", type=int, default=64)
    a = ap.parse_args()
    gens = {json.loads(l)["id"]: json.loads(l) for l in open(dllm_paths.GOLDEN / "generations.jsonl")}
    ids = a.ids or ["chat-dfs", "chat-math", "prose-short", "code-python"]
    lib = ctypes.CDLL(a.lib, mode=ctypes.RTLD_LOCAL)
    m = dllm_ctypes.Model(lib, str(dllm_paths.weights_file()))
    if a.mode == "cache":
        f = lib.proto_denoise_cached
        f.restype = ctypes.c_long
        f.argtypes = [ctypes.c_void_p, _i32p, _i32p, _f32p, ctypes.c_long, ctypes.c_long, ctypes.c_long, ctypes.c_long]
    bs, N, k = a.block, a.new, a.k
    for gid in ids:
        g = gens[gid]
        prompt = g["prompt_ids"]; P = len(prompt); L = P + N
        x = np.array(list(prompt) + [m.mask_id] * N, np.int32)
        top = np.zeros(bs, np.int32); conf = np.zeros(bs, np.float32)
        steps = N // k
        spb = steps // (N // bs)
        base, rem = bs // spb, bs % spb
        la = os.getloadavg()[0]
        t0 = time.perf_counter()
        for step in range(steps):
            b, i = divmod(step, spb)
            lo, hi = P + b * bs, P + (b + 1) * bs
            kk = base + (i < rem)
            if a.mode == "exact":
                tp, cf, _, _ = m.denoise(x, lo, hi)
            else:
                refresh = 1 if i == 0 or (a.refresh and i % a.refresh == 0) else 0
                r = f(m.h, x.ctypes.data_as(_i32p), top.ctypes.data_as(_i32p), conf.ctypes.data_as(_f32p), L, lo, hi,
                      refresh)
                if r < 0:
                    raise SystemExit(f"proto_denoise_cached -> {r}")
                tp, cf = top.copy(), conf.copy()
            c = np.where(tp >= 0, cf, -np.inf)
            for _ in range(kk):
                best = int(np.argmax(c))
                if c[best] == -np.inf:
                    break
                x[lo + best] = tp[best]
                c[best] = -np.inf
        wall = time.perf_counter() - t0
        out = Path(__file__).resolve().parent / "out"
        out.mkdir(exist_ok=True)
        np.save(out / f"{gid}-{a.mode}-k{k}-r{a.refresh or 'block'}-n{N}.npy", x)
        gold = np.array(g["gen_ids"], np.int32)
        n = min(len(gold), N)
        same = x[P:P + n] == gold[:n]
        div = int(np.argmin(same)) if not same.all() else -1
        print(f"{gid:12s} {a.mode} k={k} refresh={a.refresh or 'block'} new={N}: {wall:6.1f} s  {N / wall:5.2f} tok/s  "
              f"{1e3 * wall / steps:5.0f} ms/step  golden agreement {same.mean() * 100:5.1f}% of {n} "
              f"(first divergence {div})  load {la:.1f}->{os.getloadavg()[0]:.1f}", flush=True)
    m.close()


if __name__ == "__main__":
    main()
