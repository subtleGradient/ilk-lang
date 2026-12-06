"""MDLM vs BD3LM through libdllm (any built tier): the same chat prompt, block size and step count, 128 new tokens.
Writes one JSON line per run (seconds, steps, tokens, text) and checks the tokens against the oracles where they
exist (golden/bd3lm/generations.jsonl for BD3LM, golden/bd3lm/compare.jsonl for MDLM at block 32).

    python -I proto/dllm/ref/speed_bd3lm.py LIBDLLM.so [--ids chat-math,chat-dfs] [--nocache chat-math]
                                            [--long chat-math] [--out F]
--long runs BD3LM at the README's own 256 new tokens / 256 steps (no oracle tokens at that length).
"""
from __future__ import annotations

import ctypes
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dllm_ctypes  # noqa: E402
import dllm_paths  # noqa: E402
import golden  # noqa: E402
import spec  # noqa: E402

G = dllm_paths.BD3LM_GOLDEN


def main(argv):
    lib = ctypes.CDLL(argv[0])
    lib.dllm_set.restype = ctypes.c_long
    lib.dllm_set.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_long]
    ids = argv[argv.index("--ids") + 1].split(",") if "--ids" in argv else ["chat-math", "chat-dfs"]
    nocache = argv[argv.index("--nocache") + 1].split(",") if "--nocache" in argv else ["chat-math"]
    nocache = [g for g in nocache if g]
    out = open(argv[argv.index("--out") + 1], "a") if "--out" in argv else None
    tok = spec.tokenizer()
    bd = {json.loads(l)["id"]: json.loads(l) for l in (G / "generations.jsonl").read_text().splitlines()}
    cmp_ = {json.loads(l)["id"]: json.loads(l) for l in (G / "compare.jsonl").read_text().splitlines()} \
        if (G / "compare.jsonl").is_file() else {}
    block = 32
    long_ = argv[argv.index("--long") + 1].split(",") if "--long" in argv else []
    runs = [("bd3lm", gid, 1, 128) for gid in ids] + [("bd3lm", gid, 0, 128) for gid in nocache] + \
        [("mdlm", gid, 0, 128) for gid in ids] + [("bd3lm", gid, 1, 256) for gid in long_]
    for model, gid, kv, new in runs:
        steps = new
        g = bd[gid]
        w = dllm_paths.bd3lm_weights_file() if model == "bd3lm" else dllm_paths.weights_file()
        m = dllm_ctypes.Model(lib, w)
        if model == "bd3lm":
            lib.dllm_set(m.h, b"kv_cache", kv)
        P = len(g["prompt_ids"])
        t = time.time()
        x, at = m.generate(g["prompt_ids"], new, steps, block)
        sec = time.time() - t
        m.close()
        gen = x[P:].tolist()
        nsteps = int(at.max()) + 1
        if model == "bd3lm" and new != g["max_new_tokens"]:
            match = None                       # no oracle at this length (the README's own 256 / 256 / 32)
        elif model == "bd3lm":
            ref = g["gen_ids"]
            match = gen[:len(ref)] == ref and all(t == spec.MASK_ID for t in gen[len(ref):])
        else:
            ref = cmp_.get(gid, {}).get("mdlm_gen_ids")
            match = None if ref is None else gen == ref
        rec = {"model": model, "id": gid, "kv_cache": bool(kv), "block": block, "steps": steps, "new": new,
               "prompt_len": P, "seconds": round(sec, 1), "steps_run": nsteps, "s_per_step": round(sec / nsteps, 2),
               "matches_oracle": match, "text": golden.clean(tok, gen)}
        print(json.dumps(rec), flush=True)
        if out:
            out.write(json.dumps(rec) + "\n")
            out.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
