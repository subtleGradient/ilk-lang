---
id: task-dllm-oracle
level: low
status: in-progress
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
