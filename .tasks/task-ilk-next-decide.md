---
id: task-ilk-next-decide
level: low
status: stale
blocked_by: ["task-ilk-next-scout-dhara", "task-ilk-next-scout-dllm", "task-ilk-next-scout-ddpm", "task-ilk-next-scout-malama", "task-ilk-next-scout-decision", "task-ilk-next-scout-small-completion"]
---

# Score the candidates and recommend the next package

Fill the full scorecard in `proto/notes/next-package-rubric.md` from the
scouts' Evidence sections. Recommend one package and its first slice, and
include a runner-up. Also consider combinations a single row can hide. Two
examples:

- dhara and dllm could share one masked-diffusion column set.
- Olmicro could serve as the c99 stepping stone to Malama's KDA.

Say which existing Mayaz columns would move to a shared package and which
would stay model-specific.

The choice belongs to the intent holder. Add an item for this task to that
day's `blocked-by-user/needs-attention-YYYY-MM-DD.md` that links the
scorecard. Once the item is answered, draft the chosen package's task graph
(oracle, then golden fixture, then the c99 tier, then the CPU and GPU tiers)
and leave `@intent` for the user's own words.

Done when the scorecard and recommendation are committed, the user's pick
is recorded here, and the new package's high task exists.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
