---
id: task-ilk-next-scout-dhara
level: low
status: stale
blocked_by: ["task-ilk-next-rubric"]
---

# Scout dhara-70m: small masked-diffusion text completion

`/var/lib/shared-models/diffusion/codelion/dhara-70m` (Apache-2.0) is a
71.3M-parameter bf16 base model, not chat. It is a masked diffusion model
with 32 layers of width 384, GQA with 8 query heads, 4 KV heads, and
head_dim 48, SwiGLU 1024, RoPE, "canon" depthwise convolutions with
kernel 4 (set AC), and mask token 50256. It is the smallest real
text-diffusion model in the zoo and close to Mayaz in size.

Read `modeling_dhara.py` before running anything. Write a NumPy fp32
reference from the config and tensor names, then check it against the
publisher's code on at least one input. Use the publisher's code only if
review clears it. Using that reference, find out:

- whether the attention is fully bidirectional, as the Mayaz encoder is
- what one denoising step costs at L = 128 and L = 512
- what the sampler does, in a few lines: steps, unmask order, and
  temperature
- whether a greedy, seedless sampler gives a deterministic golden
  continuation

Generate a few plain-prose continuations, without a chat template, and keep
them as samples.

Done when the rubric row, the reference script under `proto/ref/` (or a
note of why it is not there), the continuation samples, and the timings are
recorded in this task's Evidence section.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
