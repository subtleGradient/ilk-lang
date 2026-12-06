---
id: task-ilk-next-rubric
level: low
status: stale
blocked_by: []
---

# Define the next-package scout rubric

Write `proto/notes/next-package-rubric.md`: one table row per candidate and
one column per criterion, plus a short "how to fill this in" for scouts.
Criteria:

- **Excitement.** Does it match what the intent holder said: dllm, DDPM,
  decision models, Malama, or non-chat text completion?
- **New to ILK.** Which column kinds and call shapes Mayaz never needed:
  convolution, group norm, recurrent or linear-attention state, sampler
  loops, KV cache, and noise schedules. Also note which Mayaz columns it
  reuses (gemm, ln/rmsnorm, rope, softmax, gelu/geglu).
- **Oracle.** Is there an fp32 CPU reference we can trust? Prefer one written
  from the config and tensor names, as `ref/spec.py` was for Mayaz, over
  running the publisher's modeling code. Third-party code in the zoo is
  untrusted until read. Also record whether a deterministic golden fixture
  is possible, given seeds, sampler noise, and bf16 weights.
- **Primitive.** The one C call it would expose, with its inputs and outputs.
  Examples: a denoising step, eps(x_t, t), or the next-token logits from a
  recurrent state.
- **Iteration cost on `gold`.** Weights as stored and as fp32, the time for
  one reference forward pass, and the expected warm budget for one
  primitive call on the M1.
- **Tier reach.** Which existing tiers (c99, t8103, x86_64_v3, agx, metal,
  vulkan, ane) can realistically take it, and what blocks the others.
- **Demo.** What a person sees: text continuing, an image appearing, a
  decision.
- **Friction.** License (Malama is CC BY-NC), missing files such as
  tokenizers or external code, and runtime dependencies.

Done when the rubric file exists and every scout task can fill one row
without inventing new criteria.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
