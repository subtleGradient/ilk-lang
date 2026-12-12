---
id: task-tick-loop-productivity
level: low
status: pending
blocked_by: ["task-tick-loop-trace"]
---

# Exclude silent divergence between tick syscalls

Starting at any reachable cut of [postSetupLoop](../proto/tick.ilk/laws/loop.aarch64.ilk.lean),
bound consecutive internal transitions to the next trap. Check a decreasing measure
over the actual successors, including batch and tick cursors and embedded calls.
Use the wake budget to bound the path to the next wait under normal syscall returns.
The existing finite extensions do not exclude a silent spin.

Done when Lean checks the bound and a reachable self-branch mutant is rejected.
Keep scheduling, readiness and elapsed time out of the instruction bound.
