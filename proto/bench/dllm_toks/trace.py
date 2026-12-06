#!/usr/bin/env python3
"""Full per-step traces of dllm's temperature-0 generations, for offline what-if analysis (task-dllm-max-tokens-per-second).

Steps the README sampler (low-confidence remasking, one schedule as ilk_generate) through ilk_denoise one call at a
time, and records for every step the whole current block's top-1, conf, top-1 logit and log-sum-exp (not only the
committed position, as golden/traces.jsonl does). Checks the final tokens against golden/generations.jsonl.

    python3 -I trace.py LIB OUT.npz [ID ...]     (ids from generations.jsonl; default all; DLLM_THREADS as usual)

Prototype, not evidence: it writes no ledger record.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROTO = HERE.parent.parent
sys.path.insert(0, str(PROTO / "dllm"))
import dllm_ctypes  # noqa: E402
import dllm_paths  # noqa: E402


def schedule(N, steps, bs):
    spb = steps // (N // bs)
    base, rem = bs // spb, bs % spb
    for step in range(steps):
        b, i = divmod(step, spb)
        yield step, b, base + (i < rem)


def main(argv):
    lib, out, ids = argv[1], argv[2], argv[3:]
    gens = [json.loads(l) for l in open(dllm_paths.GOLDEN / "generations.jsonl")]
    gens = [g for g in gens if not ids or g["id"] in ids]
    m = dllm_ctypes.Model(lib, str(dllm_paths.weights_file()))
    arrays = {}
    for g in gens:
        P = len(g["prompt_ids"])
        x = np.array(list(g["prompt_ids"]) + [m.mask_id] * g["max_new_tokens"], np.int32)
        bs, steps, N = g["block_size"], g["steps"], g["max_new_tokens"]
        tops, confs, zls, lses, commits, ms = [], [], [], [], [], []
        for step, b, k in schedule(N, steps, bs):
            lo, hi = P + b * bs, P + (b + 1) * bs
            t0 = time.perf_counter()
            top, conf, zl, lse = m.denoise(x, lo, hi)
            ms.append(1e3 * (time.perf_counter() - t0))
            tops.append(top.copy()); confs.append(conf); zls.append(zl); lses.append(lse)
            c = np.where(top >= 0, conf, -np.inf)
            got = []
            for _ in range(k):
                best = int(np.argmax(c))
                x[lo + best] = top[best]
                got.append(lo + best)
                c[best] = -np.inf
            commits.append(got[0])
        ok = bool((x[P:] == np.array(g["gen_ids"] if isinstance(g["gen_ids"], list) else [])).all()) if isinstance(g["gen_ids"], list) else None
        print(f"{g['id']}: P={P} steps={steps} median step {np.median(ms):.0f} ms; tokens match golden: {ok}", flush=True)
        arrays.update({f"{g['id']}/top": np.array(tops), f"{g['id']}/conf": np.array(confs),
                       f"{g['id']}/zl": np.array(zls), f"{g['id']}/lse": np.array(lses),
                       f"{g['id']}/commit": np.array(commits, np.int32), f"{g['id']}/ms": np.array(ms),
                       f"{g['id']}/x": x.copy(), f"{g['id']}/P": np.int32(P)})
    m.close()
    np.savez_compressed(out, **arrays)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
