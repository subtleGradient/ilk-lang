---
id: task-ilk-next-scout-decision
level: low
status: stale
blocked_by: ["task-ilk-next-rubric"]
---

# Scout the other decision models in the zoo

`/var/lib/shared-models/decision/` holds more typed-decision models beside
MayaZ-17M. Rank them by what each would add to ILK, not only by quality.
Fill one rubric row for each shortlisted model:

- **MayaZ-68M.** Same family and ONNX path. Its main use is to test whether
  `spec.ilk` is truly parametric: today's columns hard-code 256 features,
  `[512, 32]` pools, and the like. List every hard-coded dimension that
  would have to become a parameter.
- **Verdict-151M and Anarkali-150M.** ONNX graphs with tokenizers, and
  Verdict ships a calibrator. They could use the same onnxruntime-golden
  workflow as Mayaz. List the ops and how many need new columns.
- **AgentJev.** Built on Qwen3-0.6B, bf16, with branch-aware prefill and a
  permutation-equivariant head. Shares a backbone with the dllm scout and
  with `systemone`'s Jev API. Note the overlap.
- **Julia-1/1.5, Laya, GLiDE-0.4B/0.8B, Kev-0.8B, Cribl-2-Mini,
  d1-omni-600M.** One line each: backbone, readout, oracle availability,
  and anything that rules it out, such as licence, size, or untrusted code.

Done when the shortlisted rows and the one-line triage are in this task's
Evidence section, with a recommended decision model to pair with or follow
Mayaz.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
