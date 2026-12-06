# dllm: reference and golden data for `dllm.ilk` (Qwen3-0.6B MDLM; Qwen2.5-Coder-0.5B MDLM in `golden/coder/`)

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

## Second weight set: Qwen2.5-Coder-0.5B-Instruct MDLM (`golden/coder/`)

`/var/lib/shared-models/diffusion/dllm-hub/Qwen2.5-Coder-0.5B-Instruct-diffusion-mdlm-v0.1` runs through the same
code as parameters (`spec.Cfg`, `spec.CODER`). Select it with `--model coder`, `DLLM_MODEL=coder`, or a
`DLLM_MODEL_DIR` whose config.json says `a2d-qwen2`. Its golden data lives in `golden/coder/`. How it differs from
Qwen3:

| | Qwen3-0.6B MDLM | Qwen2.5-Coder-0.5B MDLM |
| --- | --- | --- |
| width, layers | 1024, 28 | 896, 24 |
| heads (query/KV), head_dim | 16/8, 128 | 14/2, 64 (query head h reads KV head h // 7) |
| q/k/v | per-head q/k RMSNorm, no biases | biases added after the projection, no q/k norm |
| SwiGLU | 3072 | 4864 |
| `<\|mask\|>` | 151669 | 151665 (own tokenizer.json) |
| chat prompt | `...assistant\n<think>\n\n</think>\n\n` | `...assistant\n` (Qwen2.5 template, no think block) |
| packed weights | 596,049,920 floats (2.38 GB) | 494,032,768 floats (1.98 GB), sha256 `2bdbf49de02c3dbd…` |

The rest is the same: RMSNorm eps 1e-6, RoPE θ 1e6, vocabulary 151936, `<|im_end|>` 151645, `<|endoftext|>` 151643,
and a tied head (`lm_head.weight` is byte-identical to the embedding). The modeling file is `modeling_qwen2.py`
(A2DQwen2LMHeadModel), with the same padding-only bidirectional mask and the same `BlockMask = torch.Tensor`
fallback as Qwen3's. Both READMEs use the system message "You are a helpful AI assistant.", although the Coder
template's own default is "You are Qwen, ...".

Export: `spec.py --model coder --export` writes the same layout as Qwen3's. There are no `attn.q_norm`/`attn.k_norm`
tensors, and each layer has one fused `layers.N.attn.bqkv.bias` [896 q | 128 k | 128 v] after `attn.Wqkv.weight`. The
index's `[config]` gains `model = "coder"`, `qk_norm = false` and `qkv_bias = true`. On gold the file sits in the
model dir. `golden/coder/weights.sha256` pins it for the ilk evidence.

The golden data has the same 8 rows as Qwen3's (same texts, re-tokenized, so chat-tail is L = 65), with logits,
taps, 10 temperature-0 generations (README sampler, 128 new tokens, 128 steps, block 64) with traces, and one seeded
sample. Six of the generations are plain code completion without a template: `code-python`, `code-c`, a function
body from a signature and docstring (`fn-body-py`, `fn-body-js`), and the next lines of a file (`next-lines-py`,
`next-lines-c`). Four are chat: the README's two prompts (`chat-bfs`, `chat-pytest`) and the template-wrapped
`chat-fn-body-py` and `chat-next-lines-py`. `qwen3-code.jsonl` holds Qwen3 on the same 8 new code prompts. These
are oracle-only samples for comparison, not golden items.

## Running

```sh
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --quick        # short rows + one generation
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py                # all rows + all generations (slow on gold)
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --packed --rows  # rows from the exported weights.f32
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --time 128 512 # one denoising step
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --complete "PROMPT" [--chat]
python3 proto/dllm/dllm_paths.py                                    # where everything resolves
proto/.venv-ref/bin/python -I proto/dllm/ref/spec.py --model coder --packed --rows   # any of these for the Coder
```

Building golden data (big host, float64 weights cached): `DLLM_MODEL_DIR=<dir> python -I proto/dllm/ref/golden.py
[--model coder] rows gens seeded`. Generations can be split over processes or hosts with `gens --only id1,id2
--part NAME [--stream]` and then joined with `merge`. `golden.py compare` writes Qwen3's samples on the Coder's code
prompts.

The independent check needs torch and transformers 4.57 in a separate venv. It was run on tosh:
`uv venv -p 3.12 ~/dllm-oracle/.venv && uv pip install torch "transformers==4.57.*" numpy tokenizers safetensors
jinja2 accelerate`, then `DLLM_MODEL_DIR=<copy of the model dir> python -I proto/dllm/ref/xcheck_torch.py --gen
--out proto/dllm/golden/xcheck.json`.
