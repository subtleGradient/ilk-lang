---
id: task-dllm-bd3lm
level: low
status: pending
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
