---
id: task-dllm-bd3lm
level: low
status: done
blocked_by: ["task-dllm-c99"]
---

# Third decoding scheme: Qwen3-0.6B BD3LM block diffusion

The dllm-hub BD3LM checkpoint has the same shapes as the MDLM one but
different weights. It decodes block by block with a staircase attention
mask: each block sees the finished blocks before it and itself. Finished
blocks can therefore be cached, which bidirectional MDLM cannot do. Adapt
the README's `build_staircase_attention_mask` and sampler into the oracle,
and cross-check against the reviewed modeling code.

In the package, add the staircase as a mode of the mask column and a
cache of the finished blocks' K/V in the arena. Use it in `denoise` and
`generate` behind a flag on the handle or the call. Add golden items for
the mask, one step with a cache, and full generations.

Note `gguf/qwen3-bd3lm-q4_0.gguf`, a third-party Q4_0 conversion, as a
later quantized-tier experiment only.

Done when BD3LM passes `check` on c99 and on the CPU tiers verified for
MDLM on `gold`, its golden generations match, and a table compares the
speed and sample quality of MDLM against BD3LM at the same prompt, block
size, and step count.

## Evidence (2026-12-06, gold + tosh; lane/dllm-bd3lm)

**Oracle** (`proto/dllm/ref/spec.py`, BD3LM section; the MDLM functions are untouched, and MDLM golden rows still
reproduce from the packed weights at 3.9e-14):
- `staircase_mask` is the README's `build_staircase_attention_mask`. `bd3lm_generate` is the README sampler.
  `layer_forward_kv`/`encode_kv` handle masks and past K/V. With every position visible and no past, they are bit for
  bit `encode` (checked on MDLM weights).
- There are three cache modes. `incremental` (the `BlockCache` of finished physical blocks, re-encoding only a
  shared prompt tail) is the package's design. `readme` re-encodes the prefix at every block, as the README does.
  `none` runs the full canvas with the prefix cut from the block.
- **The README's prefix cache is not a plain staircase.** When the prompt ends mid-block, the cached prompt tail
  never reads the new block that shares its id. Every implementation follows this.
- **The README's stop rule is unusable.** It stops after the first step that leaves `<|im_end|>` in the block, and
  the model commits `<|im_end|>` at the block's last slot first. On "capital of France" the README returns 27
  masks and then `<|im_end|>`. The default is now `stop="block"` (the framework BD3LMSampler's rule). Both rules
  agree on every generation that never commits `<|im_end|>`. This is recorded in needs-attention.

**Weights.** `spec.py --bd3lm --export` writes into the BD3LM model dir on gold (writable): 2,384,199,680 bytes,
sha256 `4606bc54a223a7d9…`, with the same layout as MDLM, plus `block_diffusion = true` in `[config]`.
`dllm_paths.bd3lm_weights_file()` has its own search order, and `golden/bd3lm/weights.sha256` pins the content.
`spec.py --bd3lm --packed --rows` on gold reproduces the masks and all 5 step items in all three cache modes, with
max |Δlogit| 4.3e-14 cross-host.

**Golden** (`proto/dllm/golden/bd3lm/`, built on tosh by `ref/golden_bd3lm.py`):
- 4 masks.
- 5 single steps with a cache, plus taps and K/V at layers 0 and 27. The three cache modes agree to 2.8e-14.
- 11 generations: the 8 MDLM prompts at block 32 with 128 tokens and 128 steps, plus chat-short, chat-wrap and
  chat-short-readme-stop. The smallest conf margins are 7.7e-8 (chat-math) and 2.0e-7 (chat-short).
- 1 seeded run and `compare.jsonl`.

**Independent check** (tosh, `ref/xcheck_bd3lm_torch.py`, torch 2.15.0, transformers 4.57.6; model dir
`modeling_qwen3.py`, sdpa; README `generate()` verbatim):
- The 4-D boolean staircase reaches all 28 layers unchanged and equals `spec.staircase_mask`, and the positions are
  equal too. Changing the last block moves earlier blocks' logits by exactly 0.0 and its own block's by 18.2.
- Step logits over the full vocabulary: fp32 **2.7e-5**, float64 (RMSNorm/RoPE patched) **5.0e-14** max |Δlogit|,
  with top-1 the same everywhere.
- Generations: **8/8 exact in fp32 and in float64**. The 3 extras are exact in both too (the stop rule moved to
  after the block, and verbatim for `chat-short-readme-stop`).

**Cached == uncached.**
- Oracle on gold, from the packed weights: chat-short and chat-wrap run under all three cache modes and give the
  golden tokens, with max |Δconf| 6.0e-15 (`golden/bd3lm/cache_equal.jsonl`).
- C (c99): the same step logits with `kv_cache` on and off (golden-bd3lm vs -nocache). For generation, see the
  generate check below.

**Plain completion** is not usable for BD3LM either. All 6 plain prompts loop. With the chat template the output is
good: chat-math gets 48 and 60, chat-dfs writes a documented DFS, chat-short answers "Paris", and chat-wrap gives two
good sentences.

**C side** (`proto/dllm.ilk`, c99; merged lane/dllm-c99):
- `denoise` with `bs > 0`: the mask ids are `2·(p // bs) + (p ≥ lo)`, so the prefix before `lo` is cut from the
  block. A pad token returns -4: BD3LM pads are not a column yet, and no golden generation has one.
- With `kv_cache` on, `_bd3lm.c` keeps the finished blocks' K/V in the arena. Per layer, K is feature-major
  `[KV·hd][MAXL+32]` and V token-major. The new rows' K/V are written in place by `transpose`, and the score and
  value gemms read cached and new keys as one. Reuse is checked against the prefix ids the handle records.
  `dllm_poison` empties the cache. The cache adds 242 MB, and only for BD3LM weights.
- `generate` runs the README block schedule when the handle is `block_diffusion` (from `weights.toml`).
  `dllm_set(m, "kv_cache" | "block_diffusion", v)` is in the public API. No new column was needed: `mask`, `transpose`,
  `rope_gather` (its p0) and gemm's ldq do it.
- `check --col denoise --target c99` on gold: **PASS, 63 cases**. That covers MDLM golden, poisoned and pairs (8.3e-5),
  and BD3LM golden-bd3lm, -nocache, -poisoned and pairs-bd3lm, each at 1.28e-4 max |Δ top-1 logit|, with no near-tie
  flips.
- `check --col generate --target c99` on gold: **PASS, 21 cases** (7170 s). It covers MDLM 8/8 exact plus poisoned, and
  BD3LM **10/10 exact** (no near-tie replays) at 112–139 s each for 128 tokens. Two of the 10 stop at `<|im_end|>`
  with the rest left masked. chat-wrap with `kv_cache` off gives the same tokens (cached == uncached in C), and
  chat-short is exact when run step by step with the arena poisoned and the cache emptied before every step.
  `mask/c99` was rechecked (its `\in` changed).

**MDLM vs BD3LM** (c99 on gold, M1 Air, one core, all cells c99; the same chat prompt, block 32, 128 steps, 128 new
tokens, T = 0; `golden/bd3lm/speed-gold.jsonl`, `ref/speed_bd3lm.py`). Every C run reproduced its oracle's tokens.

| prompt | model | cache | time | s/step | output (quality) |
| --- | --- | --- | --- | --- | --- |
| chat-math (P = 63) | MDLM | n/a (full canvas every step) | 639 s | 4.99 | correct and concise: 12·4 = 48, 10·6 = 60, **\boxed{108}** within 128 tokens |
| chat-math | BD3LM | on | **148 s** | 1.15 | correct steps (48, 60), but wordier: 128 tokens end before the sum |
| chat-math | BD3LM | off | 479 s | 3.74 | the same tokens as cached |
| chat-math | BD3LM 256 / 256 | on | 221 s (193 steps, stopped at `<|im_end|>`) | 1.14 | complete and correct: 48 + 60 = **\boxed{108}** |
| chat-dfs (P = 35) | MDLM | n/a | 635 s | 4.96 | a documented iterative DFS (stack), cut at 128 |
| chat-dfs | BD3LM | on | 133–145 s | 1.04–1.14 | a documented DFS with a docstring, cut at 128 |

At these settings BD3LM with the cache is **4.3–4.8× faster per token** than MDLM. A step encodes the 32 block rows
against cached K/V, while MDLM encodes the whole canvas. Without the cache BD3LM is still 1.3× faster, because the
staircase is narrower and the head runs only over the block. On quality, the two are comparable on these chat
prompts. MDLM's answers are terser. BD3LM follows the README model card's style (wordier), needs its default 256
tokens to finish the math, and stops cleanly at `<|im_end|>`. Neither is usable without the chat template. The
model card's GSM8K numbers (BD3LM 46.6 vs MDLM 29.8) are not re-measured here.

**After the CPU tiers merged** (master c71b79d, merged here as 150d03a):
- The BD3LM cache encode and head moved onto the handle's thread pool, with size-fixed partitions and the vocabulary
  head in 8 slices merged in order, as `denoise` does.
- The CPU overrides cope with BD3LM's layout. NEON `transpose` takes any strides and unaligned rows. AMX `gemm`
  gets 128-byte-aligned K-cache rows (MAXC = MAXL + 32, a multiple of 32) and J = ceil16 keys. `mask` and
  `rope_gather`, which carry BD3LM's mask mode and start position, are c99 on every tier.
- Full `ilk check proto/dllm.ilk`, every column and tier on each host:
  - **gold** (linux-aarch64, aarch64_amx > aarch64 > c99, plus the agx and vulkan cells; via gold-slot): denoise
    63 and generate 21 pass, with **10/10 BD3LM generations exact** and every cell passing.
  - **tosh** (linux-x86_64, x86_64_v3 > c99): denoise 63 and generate 21 pass (BD3LM 10/10 exact). This ledger was
    brought back with `ilk merge`.
- The pure-c99 driver evidence (`--target c99`, single-threaded) dates from before the merge and is described
  above. The current records are the published chains.
- The bins are republished for both platforms. `bin/dllm complete --model bd3lm "PROMPT"` answers "Paris" to the
  capital question, and `--golden` reproduces 3/3 on gold and 2/2 on tosh.
- The "references disagree" rule is applied. The stop rule is the framework's, and the README prefix cache and
  even-split counts are kept. Notes with sources are at the code, in `spec.ilk` and in the README. Both
  needs-attention items are resolved.

**MDLM vs BD3LM on the CPU tiers.** Same chat prompt, block 32, 128 steps, 128 new tokens, T = 0, with every run
matching its oracle. The files are `golden/bd3lm/speed-gold.jsonl` and `speed-tosh.jsonl`. Both hosts were shared
with other lanes, so the numbers are noisy:

| host / tier | prompt | MDLM | BD3LM cache on | BD3LM cache off | BD3LM 256/256 (stops at 193 steps) |
| --- | --- | --- | --- | --- | --- |
| gold, AMX/NEON, 4 threads (run 2, load ~5) | chat-math | 37.1 s (0.29 s/step) | **12.0 s (0.09)** | 29.6 s (0.23) | — |
| gold, run 1 (load ~8) | chat-math / chat-dfs | 54.0 / 49.0 s | 26.4 / 19.8 s | 42.2 s | 19.8 s, the complete answer **\boxed{108}** |
| tosh, x86_64_v3, 4 threads (load ~9) | chat-math / chat-dfs | 314.7 / 296.7 s | **61.9 / 59.8 s** | 232.6 s | 91.5 s |
| gold, c99, 1 thread (above) | chat-math / chat-dfs | 639 / 635 s | 148 / 133–145 s | 479 s | 221 s |

With the cache, BD3LM is 2.5–5× faster than MDLM per token on every tier. It is about 3× on gold's
AMX tier (12.0 vs 37.1 s quiet), where MDLM's full-canvas steps are already cheap, and about 5× on the others.
Without the cache, BD3LM is 1.2–1.4× faster. The quality findings are unchanged (see above).

**Left:**
- Pads inside a BD3LM canvas return -4 in C. The README skips them in positions, and no golden generation has one.
- `complete --model bd3lm` has no `--watch` and no resident worker. It runs the C generate whole.
- `gguf/qwen3-bd3lm-q4_0.gguf` is left for a later quantized-tier experiment, as the task says.
