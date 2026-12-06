---
id: task-ilk-next-scout-dllm
level: low
status: stale
blocked_by: ["task-ilk-next-rubric"]
---

# Scout the dllm-hub Qwen3-0.6B diffusion models (MDLM and BD3LM)

`/var/lib/shared-models/diffusion/dllm-hub/` holds the Qwen3-0.6B MDLM and
BD3LM conversions (Apache-2.0, bf16, 28 layers, hidden 1024, 16 Q / 8 KV
heads, head_dim 128, vocab 151936). It also holds a Qwen2.5-Coder-0.5B MDLM.
The framework is cloned in `diffusion/_refs/dllm` and the paper is
arXiv:2602.22661. The stock `Qwen/Qwen3-0.6B` is the same-shape
autoregressive control.

The question that matters most for ILK is whether one Qwen3 column set can
serve three decode contracts: causal (stock), bidirectional masked (MDLM),
and block-staircase with a KV cache (BD3LM). The difference would then sit
in the mask and the sampler, not in the kernels. Verify that against the
modeling code and the staircase mask in the README.

These checkpoints were SFT'd on chat mixtures (tulu-3, smoltalk, OpenCoder
SFT). Try raw completion prompts without the chat template and record
whether the output is usable as plain text continuation.

Measure one denoising step at block sizes 32 and 128 using a trusted fp32
reference. Note the third-party `qwen3-bd3lm-q4_0.gguf` as an optional
quantized-kernel experiment.

Done when the rubric row, the mask comparison across the three contracts,
the raw-completion samples, and the timings are in this task's Evidence
section.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
