---
id: task-ilk-next-package
level: high
status: stale
blocked_by: ["task-ilk-next-choice"]
---

# Choose ILK's second package after Mayaz

`mayaz.ilk` showed that one hardware-neutral `spec.ilk` can carry a model's
contract across c99, t8103, x86_64_v3, agx, metal, vulkan, and ane tiers,
with golden evidence. The next package should test something Mayaz did not:
iterative refinement, continuous outputs, recurrent state, or plain text
completion. It should not repeat Mayaz with more parameters.

Candidates come from `/var/lib/shared-models`, with interest weighted toward
dllm text diffusion, DDPM-CIFAR10, the other decision models, Malama Base,
and a non-chat text-completion model.

Done when the intent holder has chosen a package from the comparable scout
evidence and the chosen package has its own task graph under `.tasks/`. That
graph starts with an oracle and a golden fixture, then a c99 tier. Its
`@intent` should be in the user's own words.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
