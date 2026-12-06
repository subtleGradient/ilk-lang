# dllm: reference and golden data for `dllm.ilk` (Qwen3-0.6B MDLM)

This folder belongs to the dllm package. It is kept apart from Mayaz's `proto/ref`, `proto/golden` and
`proto/mayaz_paths.py`, so nothing here resolves a Mayaz file and nothing of Mayaz's resolves a dllm file. The
package directory itself is `proto/dllm.ilk/` (spec, implementations). The ilk package hooks should point at:

| what | path | committed |
| --- | --- | --- |
| path resolver (weights, model dir, golden) | `proto/dllm/dllm_paths.py` | yes |
| fp32/float64 oracle + README sampler + export | `proto/dllm/ref/spec.py` | yes |
| golden builder (big host) | `proto/dllm/ref/golden.py` | yes |
| independent check (torch + transformers) | `proto/dllm/ref/xcheck_torch.py` | yes |
| golden rows (logits at masked positions) | `proto/dllm/golden/rows.jsonl` | yes |
| full logits, 2 positions per row | `proto/dllm/golden/logits.npz` | yes |
| per-layer taps | `proto/dllm/golden/taps.npz` | yes |
| temperature-0 generations | `proto/dllm/golden/generations.jsonl` | yes |
| per-step decisions and margins | `proto/dllm/golden/traces.jsonl` | yes |
| seeded temperature > 0 generation (oracle only) | `proto/dllm/golden/seeded.jsonl` | yes |
| independent check report | `proto/dllm/golden/xcheck.json` | yes |
| packed fp32 weights + index (2.38 GB) | resolved by `dllm_paths.weights_file()` | **no** |

## Weights

The source is `/var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1` (bf16 safetensors;
`$DLLM_MODEL_DIR` overrides it). The oracle reads the safetensors directly with mmap and upcasts bf16 to fp32 exactly
(a 16-bit shift), then computes in float64, one layer at a time (peak RSS about 1.5 GB).

Kernels read the packed file instead: `python -I proto/dllm/ref/spec.py --export [OUT]` writes `weights.f32`
(596,049,920 floats, 2,384,199,680 bytes) and `weights.toml` beside it. Layout: matrices (in, out) row-major
(feature-major, as Mayaz), q|k|v fused into `attn.Wqkv` [1024, 4096], gate|up fused into `mlp.Wi` [1024, 6144],
every tensor offset aligned to 32 floats. All dimensions are already multiples of 32, so there is no padding inside
tensors. `lm_head.weight` is byte-identical to `embed_tokens.weight` (tied), so only `embed_tokens.weight` [V, D] is
stored: it is both the embedding gather and the head (`logits = h @ E^T`).

The golden checks use the resolver, not a committed copy. The search order is in `dllm_paths.py`: explicit path,
`$DLLM_WEIGHTS`, `$DLLM_DATA/weights.f32`, `proto/dllm/golden/weights.f32` (gitignored), then
`<model dir>/weights.f32`. On gold the export is at the model dir, so every checkout finds it. Evidence should name
the weights by `dllm_paths.weights_id()` (sha256), not by path. `spec.py --packed` runs the golden checks from the
packed file, which proves the export layout.

## Golden rows

`rows.jsonl` has 8 rows: L = 32, 64, 128, 69, 200, 256, 512, 1024, with 1 to 64 masked positions, made of prose, chat
template, Python source and Apache-2.0 text, with masks at the tail, in the middle or scattered. Each masked position
has its top-1 id, softmax confidence, logsumexp, and top-16 ids and logits (float64 values). `taps.npz` holds the
residual stream after the embedding and after every layer at up to 8 masked positions per row, the whole of
`prose-32` (all 32 positions), and the layer-0 internals of `prose-32`. Use it to find the first layer where a
failing column diverges.

## Generations and the margin warning

The README sampler (`generate` in `spec.py`) runs with `max_new_tokens = 128`, `steps = 128`, `block_size = 64`,
`low_confidence` and temperature 0, so it commits one token per step. With these settings the dllm framework's own
`MDLMSampler` schedule (linear alpha) gives the same per-step counts as the README's.

`traces.jsonl` records each step's committed position and token, plus two margins: `conf_margin`, the gap between the
committed confidence and the best one left masked, and `logit_margin`, the top-1 minus top-2 logit. The smallest
confidence margin is 2.3e-7 (`prose-short`), and the others are between 2e-6 and 5e-5 (see `min_conf_margin` in
`generations.jsonl`). Stock fp32 transformers, whose logits differ by up to 9.4e-5, still reproduced all 8 generations
token for token. So fp32 kernels can be expected to match, but a mismatch at a step with a margin near fp32 rounding
is a legitimate divergence and not a bug. When a generation fails, replay the trace (force the oracle's committed
positions) to see whether the first difference is a near-tie. Whether to compare tokens exactly is the spec task's
decision.

Plain completion without the chat template does not produce usable text: all 6 plain prompts degenerate into runs
of `,`, `1,`, ` the itself` or a repeated line. With the chat template the output is good (correct DFS code, and the
right arithmetic for the README's word problem). Wrapping a completion in the template ("Continue this text ...")
works: see the task's Evidence section.

## BD3LM (Qwen3-0.6B block diffusion)

`/var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1` uses the MDLM shapes, the same tokenizer,
chat template and A2D modeling file (byte-identical), but different weights. Only decoding differs. The BD3LM section
of `ref/spec.py` follows the model README:

- `staircase_mask(ids, bs)`. This is the README's `build_staircase_attention_mask`. Row q reads column k when
  `k // bs <= q // bs` and both tokens are valid. `<|endoftext|>` (pad) tokens are read by no row, read nothing
  themselves, and are skipped when positions are counted.
- `bd3lm_generate`. This is the README sampler. Each new block fills the current physical block. The prefix is
  encoded once with the staircase and its K/V are kept. Each step encodes only the block's rows, which read the cached
  K/V and the block itself. The step rule is MDLM's. The defaults are block 32 and `ceil(steps / ceil(new / bs))` steps
  per block. Steps whose count is 0 are skipped.
- **The prefix cache is not a plain staircase pass.** When the prompt ends mid-block, its tail shares the new block's
  id. The tail's K/V were cached before the block existed, so the tail never reads it. `cache="none"` reproduces
  this on the full canvas by cutting rows `< T0` off from columns `>= T0`.
- There are three `cache` modes, and they give identical tokens:
  - `"incremental"` (the package's design) keeps the K/V of complete physical blocks. At a block start it encodes
    only the finished block, plus any prompt tail that shares that block, reading the cache.
  - `"readme"` re-encodes the whole prefix at every block.
  - `"none"` encodes the cut canvas at every step.
- **References disagree** (AGENTS.md rule): the stop rule follows the framework (`_refs/dllm` rev ca17675,
  `samplers/bd3lm.py:431-434`), not the model card README (rev 60f77bb, `generate()` L220-223); the prefix cache
  follows the README (the framework left-pads prompts to a block boundary instead, `samplers/bd3lm.py:234-246`); the
  per-step counts follow the README's even split, not the framework's `round(n0 / (spb - j))` from the initial mask
  count (`samplers/utils.py:28-39`), which over-commits late steps. Reasons at the code in `ref/spec.py`.
- **`stop`.** The README stops after the first step that leaves `<|im_end|>` in the block. The model commits
  `<|im_end|>` at the block's last slot first, so short answers come back as masks: `chat-short-readme-stop` is 27
  masks and then `<|im_end|>`. The default `stop="block"` is the dllm framework `BD3LMSampler`'s rule: finish the
  block, then stop. `"readme"` and `"never"` are also available. They agree wherever `<|im_end|>` is never committed.

Packed weights come from `spec.py --bd3lm --export`, in the same layout as MDLM. On gold they sit in the BD3LM model
dir: 2,384,199,680 bytes, sha256 `4606bc54a223a7d9…`. The resolver keeps a separate search order
(`dllm_paths.bd3lm_weights_file()`: explicit, `$DLLM_BD3LM_WEIGHTS`, then `<bd3lm model dir>/weights.f32`), so the
MDLM copy in `golden/weights.f32` can never shadow it.

Golden data lives in `golden/bd3lm/`, built by `ref/golden_bd3lm.py` on tosh:

| file | content |
| --- | --- |
| `mask.jsonl` | staircase and cut masks of 4 small canvases (aligned, mid-block, pads, chat at block 32) |
| `steps.jsonl`, `steps.npz` | 5 single steps with a cache (first block after a mid-block chat prompt; second block after the finished first; a mid-block state; an aligned prose prompt; block 8). Each has top-1, confidence, logsumexp and top-16 at every masked row, the three cache modes' agreement, full logits at the first and last row, 29 residual taps, and the first item's cached K/V at layers 0 and 27 |
| `generations.jsonl`, `traces.jsonl` | the 8 MDLM golden prompts at block 32, 128 new tokens and 128 steps; plus `chat-short` and `chat-wrap` (stop "block"), and `chat-short-readme-stop` |
| `seeded.jsonl` | chat-math at T = 0.7, `seeded_noise(1234)` (oracle only) |
| `compare.jsonl` | the MDLM oracle at the same prompt, block 32 and 128 steps, for the MDLM-vs-BD3LM table |
| `xcheck.json` | the torch and transformers cross-check (`ref/xcheck_bd3lm_torch.py`) |
| `speed-c99-gold.jsonl` | libdllm c99 on gold, MDLM vs BD3LM (cache on and off) at block 32, 128 steps (`ref/speed_bd3lm.py`); the table is in `.tasks/task-dllm-bd3lm.md` |
| `cache_equal.jsonl` | `spec.py --bd3lm --packed --cache-equal chat-short,chat-wrap` on gold: the full generations under all three cache modes match the golden tokens, with max \|Δconf\| 6.0e-15 |

Plain completion without the chat template is **not usable** with BD3LM either. All 6 plain prompts degenerate into
loops: `It was the same around 1440.` repeated, runs of `,` or `, the`, counting `1, 2, 3, …`, `return n` repeated,
and `* * *`. With the template, the output is good. chat-math gets 12 × 4 = 48 and 10 × 6 = 60 right. chat-dfs
writes a documented DFS. chat-short answers `Paris`. chat-wrap ("Continue this text with two more sentences: …") gives
two good sentences and then `<|im_end|>`.

```sh
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --bd3lm [--packed] [--quick] [--rows] [--cache none|readme|incremental]
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --bd3lm --complete "PROMPT" --chat [--block 32]
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --bd3lm --export [OUT]
```

## Running

```sh
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --quick        # short rows + one generation
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py                # all rows + all generations (slow on gold)
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --packed --rows  # rows from the exported weights.f32
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --time 128 512 # one denoising step
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --complete "PROMPT" [--chat]
python3 proto/dllm/dllm_paths.py                                    # where everything resolves
```

The independent check needs torch and transformers 4.57 in a separate venv. It was run on tosh:
`uv venv -p 3.12 ~/dllm-oracle/.venv && uv pip install torch "transformers==4.57.*" numpy tokenizers safetensors
jinja2 accelerate`, then `DLLM_MODEL_DIR=<copy of the model dir> python -I proto/dllm/ref/xcheck_torch.py --gen
--out proto/dllm/golden/xcheck.json`.
