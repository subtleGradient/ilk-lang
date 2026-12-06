---
id: task-dllm-oracle
level: low
status: done
blocked_by: []
---

# dllm fp32 oracle and golden fixture (Qwen3-0.6B MDLM)

Mayaz has `proto/ref/spec.py` and `proto/golden/`. Produce dllm's
equivalents, beside where the package will live, so that `ilk` never
resolves Mayaz's `ref/spec.py` for this package.

- **NumPy reference.** Write the forward pass from `config.json` and the
  safetensors tensor names: embedding, then 28 bidirectional layers, then
  the final norm, then the head. The layers use RMSNorm, q/k per-head
  RMSNorm, RoPE θ 1e6, GQA 16/8, and SwiGLU. Upcast the bf16 weights to
  fp32 exactly and compute in float64. Compare `lm_head.weight` with
  `embed_tokens.weight`: the config says they are tied, but both are
  stored.
- **Sampler.** Write the README's MDLM sampler in the same file: semi-
  autoregressive blocks (default block size 64), with a per-block transfer
  count over `steps` and `low_confidence` remasking. At temperature 0 it
  is deterministic. At temperature above 0, the caller supplies the Gumbel
  noise, so a seed fully determines the output.
- **Independent check.** Read `modeling_qwen3.py` (the A2D subclass) and
  `_refs/dllm` before running either. In a separate venv, cross-check one
  forward pass and one full generation against transformers with the
  reviewed modeling code, and record the transformers and torch versions.
  The bidirectional mask is the one place this differs from stock Qwen3,
  so confirm it directly.
- **Weights.** Export fp32 weights in the layout the kernels will want
  (feature-major like Mayaz, padded to 32), with a TOML index. Record the
  size, about 2.4 GB in fp32, and say whether golden checks use the full
  file or a resolver like `mayaz_paths`.
- **Golden items.**
  - Logits and top-1 confidence at the masked positions of fixed rows,
    with lengths from 32 to 1024 and 1 to 64 masked positions. Include
    per-layer taps, so a failing column can be found quickly.
  - Full temperature-0 generations for about 8 prompts: plain prose and
    code with no chat template, and two with the chat template. Each has
    its token IDs and decoded text.
  - Record whether plain completion without the template produces usable
    text.

This task carries the reference work from `task-ilk-next-scout-dllm`.

Done when the reference matches the independent check (state the maximum
|Δlogit|), and the golden generations' tokens match exactly. The golden
files and samples must be committed, or fetched by a documented script if
they are too large. Record the time of one reference denoising step at
L = 128 and L = 512 on `gold`.

## Evidence (2026-12-06, gold + tosh)

**Layout.** This is dllm's own reference and golden home, kept apart from Mayaz's: `proto/dllm/` (see
[`proto/dllm/README.md`](../proto/dllm/README.md)). The `proto/dllm.ilk/hooks.py` that ilk-share will write should reach it there.
- `proto/dllm/dllm_paths.py` is the resolver, modelled on `mayaz_paths`. It resolves the model dir (`$DLLM_MODEL_DIR`,
  default `/var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1`), the packed weights (explicit,
  `$DLLM_WEIGHTS`, `$DLLM_DATA/weights.f32`, `proto/dllm/golden/weights.f32` (gitignored), then
  `<model dir>/weights.f32`) and `weights_id()` (sha256).
- `proto/dllm/ref/spec.py` is the float64 oracle. It holds the forward pass, the README sampler (`generate`, with
  Gumbel noise from the caller via `seeded_noise`), `--export`, the `Packed` reader, the golden check and `--time`.
- `proto/dllm/ref/golden.py` builds the golden data. `proto/dllm/ref/xcheck_torch.py` is the independent check.
- `proto/dllm/golden/` (about 19 MB, committed) holds `rows.jsonl`, `logits.npz`, `taps.npz`, `generations.jsonl`,
  `traces.jsonl`, `seeded.jsonl` and `xcheck.json`.

**Tied head.** `lm_head.weight` and `model.embed_tokens.weight` are byte-identical, so the export stores only the
embedding [V, D] and uses it as the head.

**Weights.** `spec.py --export` wrote `weights.f32`: 596,049,920 floats, 2,384,199,680 bytes (2.38 GB), sha256
`aa903e55b7592477…`, plus `weights.toml`. Matrices are (in, out) row-major. q|k|v are fused [1024, 4096] and
gate|up are fused [1024, 6144]. Offsets are aligned to 32 floats, and no padding was needed since every dim is a
multiple of 32. On gold the file is in the model dir, shared by all checkouts and not committed. Golden checks go
through the resolver, not a committed copy. `spec.py --packed --rows` on gold reproduces all 8 golden rows from the
packed file, with max |Δlogit| 4.4e-14 (cross-host, aarch64 against the x86 values).

**Independent check.** This ran on tosh in `~/dllm-oracle/.venv` with torch 2.15.0+cu132 (CPU), transformers 4.57.6
and numpy 2.5.5, using the model dir's own `modeling_qwen3.py` (A2DQwen3LMHeadModel, `trust_remote_code`, sdpa).
The full report is `golden/xcheck.json`.
- Mask: the 4-D mask reaching each of the 28 layers is all zeros (padding-only, no padding). Changing the last
  token moves position 0's logits by 9.6. Under the stock causal `Qwen3Model.forward`, position 0 moves by 0.0. The
  mask is bidirectional.
- Logits over the full vocabulary at every masked position of the 8 rows:
  - stock fp32 transformers: max |Δlogit| **9.4e-5**, top-1 identical everywhere;
  - float64 transformers: max |Δlogit| **8.0e-14**. For this run, the two places where stock Qwen3 forces fp32
    even in a float64 model were patched to float64: RMSNorm's upcast and RoPE's cos/sin. That is the oracle's
    definition: exact float64 RoPE.
- Generations: the README `generate()`, copied verbatim, reproduced all **8/8 golden generations token for token**,
  in float64 and also in stock fp32.

**Golden rows.** There are 8 rows: L = 32, 64, 128, 69, 200, 256, 512 and 1024, with 1, 8, 64, 37, 5, 16, 32 and
64 masked positions. Each masked position has its top-1, confidence, logsumexp and top-16. `logits.npz` holds the
full logits at the first and last masked position of each row. `taps.npz` holds 29 residual taps at up to 8 masked
positions per row, plus all of `prose-32` and its layer-0 q, k and v after q/k norm and RoPE, the attention output
and o_proj.

**Generations.** They use the README sampler with 128 new tokens, 128 steps, block 64, `low_confidence` and T = 0.
Steps equal new tokens, so the dllm framework's `MDLMSampler` gives the same per-step counts. There are 8 prompts:
4 prose, 2 code and 2 chat (chat template, `enable_thinking=False`). The smallest confidence margin along a
trajectory is 2.3e-7 (`prose-short`); the others are 2e-6 to 5e-5. Stock fp32 still matched every generation. The
seeded T = 0.7 sample (`seeded.jsonl`, PCG64 seed 1234) is oracle-only.

**Plain completion.** Without the chat template it is **not usable**. All 6 plain prompts degenerate: runs of `,`,
`, 1, 1`, ` the itself`, and a repeated `"ndefdefonacci(n)",` line. Shorter variants were tried on gold and are not
golden: 32 new tokens in one block gives `' was a singleTheTheTheTheAnd\n\n<|endoftext|>…'`, and block 8 gives
`TheThe of the…`. With the template the output is good. `chat-math` gets 48 + 60 = 108 right. `chat-dfs` writes a
documented DFS, although its recursive call drops the `graph` argument. Wrapping a completion in the template works:
"Continue this text with two more sentences: <prompt>" gives `revolutionized the way books printed and
distributed.<|im_end|>`, and "Complete this Python function and output only code: …" gives a correct recursive
`fibonacci`. Recommendation for `bin/dllm complete`: wrap the prompt in the chat template by default, keep a `--raw`
flag, and stop at `<|im_end|>`.

**Timing on gold.** One reference denoising step is a full float64 forward pass plus the head over 64 masked
positions. The machine is an M1 Air on Linux aarch64 with numpy 2.5.5 (OpenBLAS), and it was shared, with a load
average of about 8:
- from the bf16 safetensors, streamed layer by layer: L = 128 takes 2.5–3.8 s and L = 512 takes 7.5–7.8 s when
  warm; cold runs under memory pressure took 12–19 s and 14.5 s;
- from the packed fp32 file: L = 128 takes 2.0 s and L = 512 takes 7.1–7.3 s.
- Peak RSS is 1.5 GB.
- A full 128-token generation (`prose-short`) took 308 s on gold from the packed file. It is the cross-host check
  that reproduced the golden tokens.
- On tosh, with weights cached in float64 (about 6 GB RSS), building the rows took 1.6 s for L = 32 and 15 s for
  L = 1024, and a generation took 200–270 s (up to 1000 s while other lanes shared the CPU).

**Note for the Coder/BD3LM tasks.** The model dir's shipped `modeling_qwen3.py` sets `BlockMask = torch.Tensor` when
flex attention is unavailable. Every tensor then passes `isinstance(mask, BlockMask)`, and a 2-D padding mask is
never converted. The `_refs/dllm` copy fixes this. It does not apply with torch 2.15, which has flex attention: the
captured mask is 4-D. Transformers also refuses to load the file without the `dllm` package, because of an import
under `__main__`. `xcheck_torch.py` skips that one import check.
