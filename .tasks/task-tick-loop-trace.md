---
id: task-tick-loop-trace
level: low
status: pending
blocked_by: ["task-tick-loop-state"]
---

# Refine tick's completed prefixes to the trace law

Use the [reachable data invariant](task-tick-loop-state.md) to prove `follows 43000 exact` for every
post-setup prefix, deriving `kernelOk` via `prefixSafety`. Check attendance and the wake budget, timer errors,
the owed chunks and counts, all first responses, and close reasons before the next wait. Derive
[Wire](../proto/tick.ilk/laws/loop.ilk.lean) per fd generation. Keep delivery, scheduling and latency separate.

Done when Lean checks the composed statement without trace-correctness premises and rejects an altered
count and a skipped send. Refresh the ledger and record actual labels.
