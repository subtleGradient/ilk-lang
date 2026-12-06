---
id: task-dllm
level: high
status: pending
blocked_by: ["task-ilk-shared-code", "task-dllm-package"]
---

# dllm-hub text diffusion as an ILK package

On 2026-12-06 the intent holder chose the dllm-hub Qwen masked-diffusion
family as the next ILK package after Mayaz. It replaces DDPM, which was
dropped because it generates images, and the next-package rubric, scouts,
and decide step. The models live in `/var/lib/shared-models/diffusion/
dllm-hub/` (Apache-2.0, bf16). Paper: arXiv:2602.22661. Framework:
`diffusion/_refs/dllm`. They come in this order:

1. **Qwen3-0.6B MDLM.** 28 layers, width 1024. GQA with 16 query and 8
   KV heads, head_dim 128, q/k RMSNorm, SwiGLU 3072, RoPE θ 1e6, vocabulary
   151936, mask token `<|mask|>` = 151669. The modeling code replaces the
   causal mask with a padding-only bidirectional one.
2. **Qwen2.5-Coder-0.5B-Instruct MDLM**, a second set of weights for code.
   24 layers, width 896, 14 query and 2 KV heads (head_dim 64), q/k/v
   biases, no q/k norm, SwiGLU 4864.
3. **Qwen3-0.6B BD3LM.** The same shapes with a third decoding scheme:
   block-staircase attention, with the completed blocks cached.

One MDLM denoising step is a full bidirectional encoder pass, like Mayaz's
decide, followed by a vocabulary head over the masked positions. That
makes it the closest new model to what Mayaz already proves. The package
is `dllm.ilk` and reuses shared ILK code, so it waits for
`task-ilk-shared-code`.

The checkpoints were fine-tuned on chat data (tulu-3, smoltalk, OpenCoder
SFT). Plain completion without the chat template is something to measure,
not assume.

Done when `dllm.ilk` has passing evidence for Qwen3 MDLM on c99 and on at
least one CPU tier and one GPU tier on `gold`, with published binaries.
`bin/dllm complete "PROMPT"` must reproduce the oracle's tokens for the
golden prompts. The Coder and BD3LM tasks are either done or reported with
the reason they stopped.
