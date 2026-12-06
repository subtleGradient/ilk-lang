---
id: task-ilk-next-scout-small-completion
level: low
status: stale
blocked_by: ["task-ilk-next-rubric"]
---

# Scout a small non-chat text-completion control (RWKV7-0.1B, Olmicro-275M)

Malama is the most interesting completion model but also the heaviest lift.
Scout the cheapest ways to bring plain text completion back to ILK, so the
decision has a low-friction alternative:

- **RWKV/RWKV7-0.1B.** About 191M parameters, Apache-2.0, a world base model
  with a fully recurrent, fixed-size per-layer state and no KV cache. It is
  in flash-linear-attention format, so read `modeling_rwkv7.py` and any
  loader before running them. The tokenizer is the custom
  `rwkv_vocab_v20230424.txt`.
- **research/Ai2/olmicro-275m-base.** 275M parameters, bf16, a base model
  that interleaves Gated DeltaNet with full attention. It is the smallest of
  a controlled five-size series, and it is structurally close to Malama's
  linear-attention hybrid. Scouting it would de-risk Malama.

For each, find out: whether a trusted CPU fp32 reference can be written from
the config and tensor names, the speed of one decode step and of a 128-token
prefill on `gold`, the primitive (step(state, token) → logits), and a few
greedy continuations of plain prose and code prompts.

Done when both rubric rows, the samples, and the timings are in this task's
Evidence section, with a note on whether either would make a good stepping
stone to Malama.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
