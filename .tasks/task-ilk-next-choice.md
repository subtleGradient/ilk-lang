---
id: task-ilk-next-choice
level: medium
status: stale
blocked_by: ["task-ilk-next-rubric", "task-ilk-next-scout-dhara", "task-ilk-next-scout-dllm", "task-ilk-next-scout-ddpm", "task-ilk-next-scout-malama", "task-ilk-next-scout-decision", "task-ilk-next-scout-small-completion", "task-ilk-next-decide"]
---

# Scout the candidates and decide

Run every candidate through the same short spike so they can be compared
directly. A spike is a scouting pass, not an implementation. It reads the
real weights and runs a trusted CPU reference forward pass on a few inputs.
It lists which columns the package needs, separating new columns from those
Mayaz already proves. It also names the single directly callable primitive
the package would expose.

Done when every scout has filed its rubric row and evidence and the
`task-ilk-next-decide` scorecard and recommendation are written. The decide
task also adds the pick to the intent holder's needs-attention checklist.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
