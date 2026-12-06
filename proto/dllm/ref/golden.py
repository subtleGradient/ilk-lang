"""Write proto/dllm/golden/ from the oracle (ref/spec.py). Heavy: run it on a big host with Weights(cache=True)
(about 5 GB of float64 weights; tosh took the times recorded in golden/README.md).

    DLLM_MODEL_DIR=... python -I proto/dllm/ref/golden.py [rows] [gens] [seeded]     (default: all three)
    DLLM_MODEL_DIR=<coder dir> python -I proto/dllm/ref/golden.py --model coder [rows] [gens] [seeded]
    DLLM_MODEL_DIR=<qwen3 dir> python -I proto/dllm/ref/golden.py compare     Qwen3 on the Coder's code prompts
  Splitting the generations over processes or hosts (each part writes generations.part-NAME.jsonl and
  traces.part-NAME.jsonl; `merge` joins them in prompt order and removes the parts):
    ... golden.py [--model coder] gens --only id1,id2 --part NAME [--stream]      (--stream: no float64 cache)
    ... golden.py [--model coder] merge [compare]

The Coder set (golden/coder/) has the same rows (re-tokenized with its tokenizer, its own <|mask|> and chat template)
and its own prompts: CODER_PROMPTS, code completion with and without the chat template. `compare` runs the Coder's
code prompts through Qwen3 into golden/coder/qwen3-code.jsonl: oracle-only samples for the "is either model good
for code completion without a chat template" question, not golden items.

Outputs (all small enough to commit):
  rows.jsonl         fixed rows (L 32..1024, 1..64 masked): ids, masked positions, top-1 id and confidence,
                     logsumexp, top-16 ids and logits at every masked position
  logits.npz         full fp32 logits [2, V] at the first and last masked position of each row ("<row id>")
  taps.npz           residual stream x after the embedding and after each of the 28 layers, plus the final-normed h,
                     at the first 8 masked positions of every row ("<row id>/x" [29, n, D], "<row id>/h" [n, D]);
                     the whole of row prose-32 ("prose-32/x_all" [29, 32, D]) and its layer-0 internals
                     ("prose-32/l0/q" after q_norm+RoPE [16, L, 128], k, v [8, L, 128], attn_out [L, 2048], attn [L, D])
  generations.jsonl  temperature-0 generations (README sampler, low_confidence): prompt ids, settings, generated ids,
                     decoded text, and the smallest decision margins along the way
  traces.jsonl       one line per denoising step of every generation (positions, tokens, confidences, margins)
  seeded.jsonl       one temperature > 0 generation with seeded_noise(seed): an oracle-only reproducibility item
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dllm_paths  # noqa: E402
import spec  # noqa: E402

G = dllm_paths.GOLDEN        # main() points this at golden_dir(model)
TOPK = 16

PROSE = ("The lighthouse keeper climbed the spiral stairs every evening at dusk, carrying a small lamp and a notebook. "
         "From the top he could see the whole bay: the fishing boats returning with their catch, the gulls circling "
         "above the harbor, and the long line of cliffs that ran north toward the old monastery. He wrote down the "
         "weather, the ships that passed, and anything unusual he noticed on the water. Over thirty years the "
         "notebooks filled two shelves in the cottage below, and the village came to trust his records more than "
         "the forecasts on the radio. When a storm was coming, people would walk up the hill to ask him what he "
         "thought, and he would open the newest notebook and read them what the sky had said the last time it "
         "looked like this.")

PROMPTS = [  # id, kind, text, chat
    ("prose-short", "prose", "The printing press was invented by Johannes Gutenberg around 1440. It", False),
    ("prose-story", "prose", "Once upon a time, in a small village at the edge of a forest, there lived", False),
    ("prose-explain", "prose", "Photosynthesis is the process by which plants", False),
    ("prose-list", "prose", "Here are three tips for staying productive while working from home:\n\n1.", False),
    ("code-python", "code", 'def fibonacci(n):\n    """Return the n-th Fibonacci number."""\n', False),
    ("code-c", "code", "#include <stdio.h>\n\n/* Print the squares of the numbers 1 to 10. */\nint main(void) {\n", False),
    ("chat-dfs", "chat", "Implement a DFS traversal in Python with clear inline comments.", True),
    ("chat-math", "chat", "Lily can run 12 kilometers per hour for 4 hours. After that, she runs 10 kilometers per hour. "
                          "How many kilometers can she run in 10 hours?", True),
]
GEN = dict(max_new_tokens=128, steps=128, block_size=64)

FN_PY = ('def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:\n'
         '    """Merge overlapping closed intervals and return them sorted by start."""\n')
FN_JS = ("function debounce(fn, ms) {\n"
         "  // Return a function that calls fn only after ms milliseconds have passed without another call.\n")
FILE_PY = ('import argparse\nimport csv\nimport sys\n\n\ndef read_rows(path):\n    with open(path, newline="") as f:\n'
           '        return list(csv.DictReader(f))\n\n\ndef main(argv=None):\n'
           '    parser = argparse.ArgumentParser(description="Sum a numeric column of a CSV file.")\n'
           '    parser.add_argument("path")\n    parser.add_argument("column")\n')
FILE_C = ("#include <stdlib.h>\n\nstruct node {\n    int value;\n    struct node *next;\n};\n\n"
          "/* Push value onto the front of the list and return the new head (NULL if out of memory). */\n"
          "struct node *push(struct node *head, int value) {\n")
CODER_PROMPTS = [  # id, kind, text, chat
    ("code-python", "code", PROMPTS[4][2], False),
    ("code-c", "code", PROMPTS[5][2], False),
    ("fn-body-py", "code", FN_PY, False),
    ("fn-body-js", "code", FN_JS, False),
    ("next-lines-py", "code", FILE_PY, False),
    ("next-lines-c", "code", FILE_C, False),
    ("chat-bfs", "chat", "Implement a BFS traversal in Python with clear inline comments.", True),
    ("chat-pytest", "chat", "Write a concise pytest that checks a Fibonacci implementation.", True),
    ("chat-fn-body-py", "chat", "Complete this Python function and output only code:\n\n```python\n" + FN_PY + "```", True),
    ("chat-next-lines-py", "chat", "Continue this Python file and output only code:\n\n```python\n" + FILE_PY + "```",
     True),
]


def corpus(tok):
    """The row texts: PROSE, the dllm framework's Apache-2.0 LICENSE and its MDLM sampler source
    ($DLLM_REFS_DIR, default /var/lib/shared-models/diffusion/_refs/dllm). Rows store their token ids, so checks
    never need these files; only rebuilding the rows does."""
    refs = Path(os.environ.get("DLLM_REFS_DIR", "/var/lib/shared-models/diffusion/_refs/dllm"))
    lic, code = refs / "LICENSE", refs / "dllm/core/samplers/mdlm.py"
    for p in (lic, code):
        if not p.is_file():
            raise SystemExit(f"missing {p}: set DLLM_REFS_DIR to the dllm framework checkout")
    return spec.encode_text(tok, PROSE), spec.encode_text(tok, lic.read_text()), spec.encode_text(tok, code.read_text())


def make_rows(tok, c=spec.QWEN3):
    prose, lic, code = corpus(tok)
    rng = np.random.default_rng(20261206)
    M = c.MASK_ID

    def scatter(ids, n, lo=1):
        ids = list(ids)
        pos = sorted(rng.choice(np.arange(lo, len(ids)), n, replace=False).tolist())
        for p in pos:
            ids[p] = M
        return ids, pos

    rows = []

    def add(rid, ids, masked, note):
        assert all(ids[p] == M for p in masked) and len(ids) >= 1
        rows.append({"id": rid, "L": len(ids), "ids": [int(t) for t in ids], "masked": masked, "note": note})

    ids = prose[:31] + [M]
    add("prose-32", ids, [31], "prose, last token masked")
    ids, pos = scatter(prose[:64], 8)
    add("prose-64", ids, pos, "prose, 8 scattered masks")
    ids = prose[:64] + [M] * 64
    add("gen-128", ids, list(range(64, 128)), "first denoising step of a 64-token block after a 64-token prose prompt")
    chat = spec.encode_text(tok, spec.chat_prompt("Write a haiku about the sea.", c=c))
    ids = chat + [M] * 37
    add("chat-tail", ids, list(range(len(chat), len(ids))), "chat template prompt + 37 masks (L not a multiple of 32)")
    ids, pos = scatter(code[:200], 5)
    add("code-200", ids, pos, "Python source (dllm mdlm sampler), 5 scattered masks, L not a multiple of 32")
    ids = list(lic[:256])
    ids[120:136] = [M] * 16
    add("license-256", ids, list(range(120, 136)), "Apache-2.0 text, 16 contiguous masks in the middle")
    ids, pos = scatter(lic[:512], 32)
    add("license-512", ids, pos, "Apache-2.0 text, 32 scattered masks")
    ids = lic[:960] + [M] * 64
    add("license-1024", ids, list(range(960, 1024)), "Apache-2.0 text, 64-mask tail block at L=1024")
    return rows


def build_rows(w, tok):
    rows = make_rows(tok, w.cfg)
    taps_out, logits_out = {}, {}
    with open(G / "rows.jsonl", "w") as f:
        for r in rows:
            t = time.time()
            taps, l0 = [], {}
            h = spec.encode(w, r["ids"], taps, l0 if r["id"] == "prose-32" else None)
            pos = np.array(r["masked"])
            lg = spec.head(w, h[pos])
            top, conf, lse = spec.softmax_stats(lg)
            ti = np.argsort(-lg, -1, kind="stable")[:, :TOPK]
            r.update(top1=top.tolist(), conf=conf.tolist(), lse=lse.tolist(), top_ids=ti.tolist(),
                     top_logits=np.take_along_axis(lg, ti, -1).tolist())
            f.write(json.dumps(r) + "\n")
            sel = pos[:8]
            X = np.stack(taps)                                # [29, L, D]
            taps_out[f"{r['id']}/x"] = X[:, sel].astype(np.float32)
            taps_out[f"{r['id']}/h"] = h[sel].astype(np.float32)
            taps_out[f"{r['id']}/positions"] = sel.astype(np.int32)
            if r["id"] == "prose-32":
                taps_out["prose-32/x_all"] = X.astype(np.float32)
                taps_out["prose-32/h_all"] = h.astype(np.float32)
                for k, v in l0.items():
                    taps_out[f"prose-32/l0/{k}"] = v.astype(np.float32)
            logits_out[r["id"]] = lg[[0, -1]].astype(np.float32)
            logits_out[f"{r['id']}/positions"] = pos[[0, -1]].astype(np.int32)
            print(f"row {r['id']:<14} L={r['L']:<5} masked={len(pos):<3} top1 {tok.decode([int(top[0])])!r} "
                  f"conf {conf[0]:.3f}  {time.time() - t:.1f}s", flush=True)
    np.savez_compressed(G / "taps.npz", **taps_out)
    np.savez_compressed(G / "logits.npz", **logits_out)


def clean(tok, ids):
    cut = next((i for i, t in enumerate(ids) if t in (spec.EOS_ID, spec.PAD_ID)), len(ids))
    return tok.decode(ids[:cut], skip_special_tokens=True)


def build_gens(w, tok, prompts=None, out="generations.jsonl", traces="traces.jsonl"):
    prompts = prompts or (PROMPTS if w.cfg.name == "qwen3" else CODER_PROMPTS)
    with open(G / out, "w") as f, open(G / traces, "w") as ft:
        for gid, kind, text, chat in prompts:
            t = time.time()
            pids = spec.encode_text(tok, spec.chat_prompt(text, c=w.cfg) if chat else text)
            trace = []
            out = spec.generate(w, pids, **GEN, trace=trace)
            gen = out[len(pids):]
            cm = [s["conf_margin"] for s in trace if s["conf_margin"] is not None]
            lm = [m for s in trace for m in s["logit_margin"]]
            rec = {"id": gid, "model": w.cfg.name, "kind": kind, "chat_template": chat, "prompt": text, "prompt_ids": pids, **GEN,
                   "temperature": 0.0, "remasking": "low_confidence", "gen_ids": gen,
                   "text": tok.decode(gen, skip_special_tokens=False), "text_clean": clean(tok, gen),
                   "min_conf_margin": min(cm) if cm else None, "min_logit_margin": min(lm)}
            f.write(json.dumps(rec) + "\n")
            for s in trace:
                ft.write(json.dumps({"id": gid, **s}) + "\n")
            f.flush()
            ft.flush()
            print(f"gen {gid:<14} {time.time() - t:.0f}s  min conf margin {rec['min_conf_margin']:.2e}  "
                  f"min logit margin {rec['min_logit_margin']:.2e}\n{rec['text_clean']!r}\n", flush=True)


def build_seeded(w, tok):
    gid, kind, text, chat = (PROMPTS if w.cfg.name == "qwen3" else CODER_PROMPTS)[0]
    pids = spec.encode_text(tok, text)
    seed, temp = 1234, 0.7
    g = dict(max_new_tokens=64, steps=64, block_size=64)
    out = spec.generate(w, pids, **g, temperature=temp, noise=spec.seeded_noise(seed, w.cfg.V))
    gen = out[len(pids):]
    rec = {"id": gid + "-seeded", "prompt": text, "prompt_ids": pids, **g, "temperature": temp, "seed": seed,
           "noise": "spec.seeded_noise(seed): numpy PCG64 uniforms [n_masked_in_block, V] per step, in step order",
           "remasking": "low_confidence", "gen_ids": gen, "text": tok.decode(gen, skip_special_tokens=False)}
    (G / "seeded.jsonl").write_text(json.dumps(rec) + "\n")
    print("seeded:", repr(rec["text"]))


def merge(prompts, out, traces):
    """join generations.part-*.jsonl (and their traces) into out/traces in prompt order; remove the parts"""
    parts = sorted(G.glob(out.replace(".jsonl", ".part-*.jsonl")))
    recs = {}
    for f in parts:
        for line in f.read_text().splitlines():
            recs[json.loads(line)["id"]] = line
    trs = {}
    for f in parts:
        tf = G / f.name.replace(out.replace(".jsonl", ""), traces.replace(".jsonl", ""), 1)
        for line in tf.read_text().splitlines():
            trs.setdefault(json.loads(line)["id"], []).append(line)
    ids = [p[0] for p in prompts if p[0] in recs]
    missing = [p[0] for p in prompts if p[0] not in recs]
    (G / out).write_text("".join(recs[i] + "\n" for i in ids))
    (G / traces).write_text("".join(l + "\n" for i in ids for l in trs[i]))
    for f in parts:
        f.unlink()
        (G / f.name.replace(out.replace(".jsonl", ""), traces.replace(".jsonl", ""), 1)).unlink()
    print(f"merged {len(ids)} generations into {G / out}" + (f"; MISSING {missing}" if missing else ""))


def _opt(argv, key):
    if key not in argv:
        return argv, None
    i = argv.index(key)
    return argv[:i] + argv[i + 2:], argv[i + 1]


def main(argv):
    global G
    argv, model = _opt(argv, "--model")
    argv, only = _opt(argv, "--only")
    argv, part = _opt(argv, "--part")
    stream = "--stream" in argv
    argv = [a for a in argv if a != "--stream"]
    what = set(argv) or {"rows", "gens", "seeded"}
    sfx = (lambda name: name.replace(".jsonl", f".part-{part}.jsonl")) if part else (lambda name: name)
    pick = (lambda ps: [p for p in ps if p[0] in only.split(",")]) if only else (lambda ps: ps)
    CODE = [p for p in CODER_PROMPTS if p[0] not in ("code-python", "code-c")]   # Qwen3 already has those two
    if "merge" in what:
        if "compare" in what:
            G = dllm_paths.golden_dir("coder")
            merge(CODE, "qwen3-code.jsonl", "qwen3-code-traces.jsonl")
        else:
            G = dllm_paths.golden_dir(model)
            merge(CODER_PROMPTS if dllm_paths.model_key(model) == "coder" else PROMPTS, "generations.jsonl",
                  "traces.jsonl")
        return 0
    if "compare" in what:   # Qwen3 on the Coder's code prompts: samples next to the Coder's golden data
        G = dllm_paths.golden_dir("coder")
        G.mkdir(parents=True, exist_ok=True)
        w = spec.Weights(cache=not stream, model="qwen3")
        build_gens(w, spec.tokenizer(model="qwen3"), pick(CODE),
                   out=sfx("qwen3-code.jsonl"), traces=sfx("qwen3-code-traces.jsonl"))
        return 0
    w = spec.Weights(cache=not stream, model=model)
    G = dllm_paths.golden_dir(w.cfg.name)
    G.mkdir(parents=True, exist_ok=True)
    tok = spec.tokenizer(model=w.cfg.name)
    if "rows" in what:
        build_rows(w, tok)
    if "gens" in what:
        build_gens(w, tok, pick(PROMPTS if w.cfg.name == "qwen3" else CODER_PROMPTS),
                   out=sfx("generations.jsonl"), traces=sfx("traces.jsonl"))
    if "seeded" in what:
        build_seeded(w, tok)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
