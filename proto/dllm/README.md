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
