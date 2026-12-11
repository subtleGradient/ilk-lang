---
id: task-ilk-softmax-sum
level: low
status: pending
blocked_by: ["task-ilk-bounded-all"]
---

# `softmax` breaks its law when one key dominates a long column

Found 2026-12-11 by the bounded run's author ([evidence](task-ilk-bounded-all.md)). When every other key is about 16.6 below the top one, each float32 addition
rounds the same way, so the error in the sum grows with M. `r` (one over the sum) leaves its tolerance from M = 54 and reaches 11 times it at
M = 576, a length the model uses. aarch64, c99 and x86_64_v3 all do it; metal and vulkan reach 1.3 times. No `\ev` line draws such a column.

- Find out whether it happens in practice: measure the spread of real softmax inputs in the Mayaz and dllm golden runs, and the effect on the final
  logits. Say plainly if it is harmless there; it is still a broken law.
- Prefer fixing the sum (for example, lane-wise partial sums, pairwise, or compensated) in every CPU tier over weakening the law. Measure the cost
  against `\bud`.
- Add an `\ev` line that draws such columns, and see it fail before the fix.

Changing `softmax` voids its records and the drivers' golden evidence on each platform, gold included, so land it with the other softmax work.

Done when the hostile columns pass at the stated tolerance on every CPU tier, the new `\ev` line guards it, and the speed cost is recorded.
