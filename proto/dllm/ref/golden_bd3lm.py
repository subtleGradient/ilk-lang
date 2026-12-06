"""Write proto/dllm/golden/bd3lm/ from the oracle's BD3LM section (ref/spec.py). Heavy: run it on a big host
(Weights(cache=True), about 5 GB of float64 weights; tosh).

    DLLM_BD3LM_MODEL_DIR=... python -I proto/dllm/ref/golden_bd3lm.py [mask] [steps] [gens] [compare] [seeded]
                                                                     (default: mask steps gens seeded)

Outputs (small enough to commit):
  mask.jsonl         staircase masks of small canvases (with and without pads, prompt ending mid-block and on a
                     boundary): ids, block_size, positions, block ids, and every row's readable columns as a bit
                     string ("1" = may read); plus the cut mask cache="none" uses for the first block of a canvas
  steps.jsonl        single denoising steps of a block with a cache: the canvas x[:T1], the block [T0, T1), the
                     masked rows and their top-1 id, confidence, logsumexp, top-16 ids and logits; and the largest
                     |dlogit| between the three cache modes (incremental, readme, none), which must agree
  steps.npz          full fp32 logits at the first and last masked row of each step item ("<id>"), the residual
                     stream after the embedding and every layer at up to 8 block rows ("<id>/x" [29, n, D]), and
                     for the first item the cached prefix K/V of layers 0 and 27 ("<id>/cache/l<i>/k|v" [8, T0, 128])
  generations.jsonl  temperature-0 README BD3LM generations (block 32, 128 new tokens, 128 steps, low_confidence,
                     stop at <|im_end|> after a block: spec.bd3lm_generate stop="block"), the MDLM golden prompts
                     plus EXTRA (chat-short, chat-wrap), and chat-short with the README's per-step stop
                     (chat-short-readme-stop): prompt ids, generated ids, text, margins
  traces.jsonl       one line per denoising step of every generation
  seeded.jsonl       one temperature 0.7 generation from seeded_noise(1234): oracle only
  compare.jsonl      (compare) the oracle MDLM sampler at the same prompt, block size and step count, for the
                     MDLM-vs-BD3LM quality table; with forward-pass row counts as a machine-independent cost
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dllm_paths  # noqa: E402
import golden  # noqa: E402
import spec  # noqa: E402

G = dllm_paths.BD3LM_GOLDEN
TOPK = 16
BS = spec.BD3LM_BLOCK
GEN = dict(max_new_tokens=128, steps=128, block_size=BS)
MODES = ("incremental", "readme", "none")
# BD3LM-only prompts beside the MDLM golden ones: a short chat answer that ends in <|im_end|> inside a block (the
# README's early stop), and a plain completion wrapped in the chat template (the oracle lane's workaround)
EXTRA = [
    ("chat-short", "chat", "What is the capital of France? Answer with one word.", True),
    ("chat-wrap", "chat", "Continue this text with two more sentences: " + golden.PROMPTS[0][2], True),
]
README_STOP = [("chat-short-readme-stop", "chat", EXTRA[0][2], True)]   # the README's per-step stop, for the record


def bits(row) -> str:
    return "".join("1" if b else "0" for b in row)


def build_mask(tok):
    M, P = spec.MASK_ID, spec.PAD_ID
    prose = spec.encode_text(tok, golden.PROSE)
    cases = [
        ("aligned-8-4", prose[:8], 4, "prompt of 8 = two blocks of 4, then one masked block"),
        ("midblock-6-4", prose[:6], 4, "prompt of 6 ends mid-block: the first new block has 2 rows"),
        ("pads-9-4", prose[:3] + [P] + prose[3:5] + [P, P] + prose[5:6], 4,
         "pad (<|endoftext|>) tokens inside the prompt: no row reads them, they read nothing, positions skip them"),
        ("chat-32", spec.encode_text(tok, spec.chat_prompt("Hi")), 32, "a chat prompt with the default block 32"),
    ]
    with open(G / "mask.jsonl", "w") as f:
        for cid, prompt, bs, note in cases:
            T0 = len(prompt)
            cur = bs - T0 % bs
            ids = list(prompt) + [M] * cur
            allowed, pos = spec.staircase_mask(ids, bs)
            cut = allowed.copy()
            cut[:T0, T0:] = False
            valid = np.array(ids) != P
            rec = {"id": cid, "note": note, "block_size": bs, "ids": [int(t) for t in ids], "T0": T0, "T1": len(ids),
                   "positions": pos.tolist(),
                   "block_ids": np.where(valid, np.arange(len(ids)) // bs, -1).tolist(),
                   "allowed": [bits(r) for r in allowed], "cut": [bits(r) for r in cut]}
            f.write(json.dumps(rec) + "\n")
            print(f"mask {cid:<14} T={len(ids)} bs={bs}")


def step_items(tok, gens):
    """(id, canvas x[:T1], T0, block_size, note). Gens give a real first block to cache for the second-block items."""
    M = spec.MASK_ID
    items = []
    chat = spec.encode_text(tok, spec.chat_prompt(golden.PROMPTS[7][2]))      # chat-math
    T0 = len(chat)
    cur = BS - T0 % BS
    items.append(("chat-first", chat + [M] * cur, T0, BS,
                  f"chat-math prompt (P={T0}) ends mid-block: first step of the {cur}-row first block; the prefix "
                  f"cache includes the prompt tail that shares the block"))
    g = gens.get("chat-math")
    if g:
        filled = chat + g["gen_ids"][:cur]
        items.append(("chat-second", filled + [M] * BS, len(filled), BS,
                      "first step of the second block: the finished first block (and the prompt tail it shares a "
                      "physical block with) re-encoded into the cache"))
        part = filled + g["gen_ids"][cur:cur + BS]
        part = part[:len(filled)] + [t if i % 3 else M for i, t in enumerate(part[len(filled):])]
        items.append(("chat-second-mid", part, len(filled), BS,
                      "a later step of the second block: every third row still masked, the rest committed"))
    prose = spec.encode_text(tok, golden.PROSE)
    items.append(("prose-aligned", prose[:64] + [M] * BS, 64, BS,
                  "plain prose prompt of 64 = two whole blocks: the cut and the plain staircase coincide"))
    items.append(("prose-small-block", prose[:21] + [M] * 3, 21, 8,
                  "block size 8, prompt of 21 ends mid-block: 3-row first block"))
    return items


def build_steps(w, tok):
    gens = {}
    gp = G / "generations.jsonl"
    if gp.is_file():
        gens = {json.loads(l)["id"]: json.loads(l) for l in gp.read_text().splitlines()}
    out_npz = {}
    with open(G / "steps.jsonl", "w") as f:
        for n, (sid, ids, T0, bs, note) in enumerate(step_items(tok, gens)):
            t = time.time()
            x = np.array(ids, dtype=np.int64)
            T1 = len(x)
            allowed, pos = spec.staircase_mask(x, bs)
            rows = T0 + np.flatnonzero(x[T0:] == spec.MASK_ID)
            lgs = {}
            for mode in MODES:
                if mode == "none":
                    past = None
                elif mode == "readme":
                    past = spec.encode_kv(w, x[:T0], pos[:T0], allowed[:T0, :T0])[1]
                else:   # build it the way a generation does: whole blocks first, then the tail
                    bc = spec.BlockCache(bs)
                    bc.extend(w, x, (T0 // bs) * bs, allowed, pos)
                    past = bc.extend(w, x, T0, allowed, pos)
                lgs[mode] = spec.bd3lm_block_logits(w, x, T0, T1, rows, allowed, pos, mode, past)
            lg = lgs["incremental"]
            dmode = {m: float(np.abs(lgs[m] - lg).max()) for m in MODES[1:]}
            top, conf, lse = spec.softmax_stats(lg)
            ti = np.argsort(-lg, -1, kind="stable")[:, :TOPK]
            rec = {"id": sid, "note": note, "block_size": bs, "ids": x.tolist(), "T0": T0, "T1": T1,
                   "masked": rows.tolist(), "positions": pos.tolist(), "top1": top.tolist(), "conf": conf.tolist(),
                   "lse": lse.tolist(), "top_ids": ti.tolist(), "top_logits": np.take_along_axis(lg, ti, -1).tolist(),
                   "max_abs_dlogit_vs_incremental": dmode}
            f.write(json.dumps(rec) + "\n")
            taps = []
            past = spec.encode_kv(w, x[:T0], pos[:T0], allowed[:T0, :T0])[1]
            spec.encode_kv(w, x[T0:T1], pos[T0:T1], allowed[T0:T1, :T1], past, taps)
            sel = rows[:8]
            out_npz[sid] = lg[[0, -1]].astype(np.float32)
            out_npz[f"{sid}/rows"] = rows[[0, -1]].astype(np.int32)
            out_npz[f"{sid}/x"] = np.stack(taps)[:, sel - T0].astype(np.float32)
            out_npz[f"{sid}/x_rows"] = sel.astype(np.int32)
            if n == 0:
                for l in (0, spec.NL - 1):
                    out_npz[f"{sid}/cache/l{l}/k"] = past[l][0].astype(np.float32)
                    out_npz[f"{sid}/cache/l{l}/v"] = past[l][1].astype(np.float32)
            print(f"step {sid:<18} T0={T0:<4} T1={T1:<4} masked={len(rows):<3} top1 {tok.decode([int(top[0])])!r} "
                  f"modes {dmode}  {time.time() - t:.1f}s", flush=True)
    np.savez_compressed(G / "steps.npz", **out_npz)


def run_gen(w, tok, gid, kind, text, chat, f, ft, stop="block", **kw):
    t = time.time()
    pids = spec.encode_text(tok, spec.chat_prompt(text) if chat else text)
    trace = []
    out = spec.bd3lm_generate(w, pids, **GEN, trace=trace, stop=stop, **kw)
    gen = out[len(pids):]
    cm = [s["conf_margin"] for s in trace if s["conf_margin"] is not None]
    lm = [m for s in trace for m in s["logit_margin"]]
    rec = {"id": gid, "kind": kind, "chat_template": chat, "prompt": text, "prompt_ids": pids, **GEN,
           "temperature": 0.0, "remasking": "low_confidence", "stop": stop, "gen_ids": gen,
           "steps_run": len(trace), "text": tok.decode(gen, skip_special_tokens=False),
           "text_clean": golden.clean(tok, gen), "min_conf_margin": min(cm) if cm else None,
           "min_logit_margin": min(lm) if lm else None, "seconds": round(time.time() - t, 1)}
    f.write(json.dumps(rec) + "\n")
    for s in trace:
        ft.write(json.dumps({"id": gid, **s}) + "\n")
    f.flush()
    ft.flush()
    print(f"gen {gid:<14} {time.time() - t:.0f}s  {len(trace)} steps  min conf margin {rec['min_conf_margin']}\n"
          f"{rec['text_clean']!r}\n", flush=True)


def build_gens(w, tok, resume=False):
    """resume: keep the generations (and their traces) already in the files, run only the missing prompts."""
    keep, keep_tr = [], []
    if resume and (G / "generations.jsonl").is_file():
        keep = (G / "generations.jsonl").read_text().splitlines()
        done = {json.loads(l)["id"] for l in keep}
        keep_tr = [l for l in (G / "traces.jsonl").read_text().splitlines() if json.loads(l)["id"] in done]
    done = {json.loads(l)["id"] for l in keep}
    with open(G / "generations.jsonl", "w") as f, open(G / "traces.jsonl", "w") as ft:
        f.writelines(l + "\n" for l in keep)
        ft.writelines(l + "\n" for l in keep_tr)
        for gid, kind, text, chat in golden.PROMPTS + EXTRA:
            if gid not in done:
                run_gen(w, tok, gid, kind, text, chat, f, ft)
        for gid, kind, text, chat in README_STOP:
            if gid not in done:
                run_gen(w, tok, gid, kind, text, chat, f, ft, stop="readme")


def build_seeded(w, tok):
    gid, kind, text, chat = golden.PROMPTS[7]
    pids = spec.encode_text(tok, spec.chat_prompt(text))
    seed, temp = 1234, 0.7
    g = dict(max_new_tokens=64, steps=64, block_size=BS)
    out = spec.bd3lm_generate(w, pids, **g, temperature=temp, noise=spec.seeded_noise(seed))
    gen = out[len(pids):]
    rec = {"id": gid + "-seeded", "prompt": text, "chat_template": True, "prompt_ids": pids, **g,
           "temperature": temp, "seed": seed, "stop": "block",
           "noise": "spec.seeded_noise(seed): numpy PCG64 uniforms [n_masked_in_block, V] per forward step, in order",
           "remasking": "low_confidence", "gen_ids": gen, "text": tok.decode(gen, skip_special_tokens=False)}
    (G / "seeded.jsonl").write_text(json.dumps(rec) + "\n")
    print("seeded:", repr(rec["text"]))


def build_compare(tok):
    """The oracle MDLM sampler on the MDLM weights at block 32 / 128 steps / 128 new tokens for the chat prompts and
    one plain prompt, beside the BD3LM golden generations: the quality half of the MDLM-vs-BD3LM table. Rows per
    forward pass: MDLM encodes the whole canvas (P + 128) every step; BD3LM cached encodes the block rows each step
    plus the finished block once."""
    wm = spec.Weights(dllm_paths.model_dir(), cache=True)
    bd = {json.loads(l)["id"]: json.loads(l) for l in (G / "generations.jsonl").read_text().splitlines()}
    with open(G / "compare.jsonl", "w") as f:
        for gid, kind, text, chat in golden.PROMPTS:
            if gid not in ("chat-dfs", "chat-math", "prose-short", "code-python"):
                continue
            t = time.time()
            pids = spec.encode_text(tok, spec.chat_prompt(text) if chat else text)
            out = spec.generate(wm, pids, **GEN)
            gen = out[len(pids):]
            b = bd[gid]
            rec = {"id": gid, "chat_template": chat, **GEN, "mdlm_gen_ids": gen,
                   "mdlm_text_clean": golden.clean(tok, gen), "mdlm_seconds": round(time.time() - t, 1),
                   "mdlm_rows_encoded": GEN["steps"] * (len(pids) + GEN["max_new_tokens"]),
                   "bd3lm_text_clean": b["text_clean"], "bd3lm_seconds": b["seconds"], "bd3lm_steps_run": b["steps_run"]}
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(f"compare {gid:<12} mdlm {rec['mdlm_seconds']}s {rec['mdlm_text_clean']!r}", flush=True)


def main(argv):
    what = set(argv) or {"mask", "steps", "gens", "seeded"}
    G.mkdir(parents=True, exist_ok=True)
    tok = spec.tokenizer()
    if "mask" in what:
        build_mask(tok)
    w = spec.Weights(dllm_paths.bd3lm_model_dir(), cache=True) if what & {"steps", "gens", "seeded"} else None
    if "gens" in what:
        build_gens(w, tok, resume="resume" in what)
    if "steps" in what:
        build_steps(w, tok)
    if "seeded" in what:
        build_seeded(w, tok)
    if "compare" in what:
        del w
        build_compare(tok)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
