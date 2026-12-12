---
id: task-tick-loop-history-induction
level: low
status: pending
blocked_by: ["task-tick-loop-indexed"]
---

# Carry the generation history across the loop back edges

Use the [serving transfers](task-tick-loop-serving.md) and [route induction](../proto/tick.ilk/laws/loop_route.py)
to derive `valid (slot t.mem f) (story tr f) lag` from `serviceStart` and distinct setup
descriptors in the [machine binding](../proto/tick.ilk/laws/loop.aarch64.ilk.lean).
`serviceStart` adds the x20 timer identity and actual header payload to `vacantStart`.
No assumption about epoll ADD succeeding, event freshness, earlier slot contents, or
an earlier prefix satisfying the trace law.

- At word 171 derive the packed entry state from earlier reads. At 183 relate it to the
  history **excluding** the read in `parseInput`. Rejoin on pending and EAGAIN, and follow
  all other responses through the whole-header store or close. Frame every other live fd.
- Derive lag zero at 137, 149, 171 and 280, one at 284. At 291 split waiting clients at
  x15: lower fds have been aged, the rest still lag one. Track x16 after the cursor moves.
  Use the age-five and short-send close edges before rejoining the scan.
- At 284 recover the pre-clock waiting relation and apply `pagesOf` and `countClock`.
  Compose with `countLive` for `tickCount`. Keep transient mode/`served` disagreements
  local to their actual instructions.

Done when these reachable facts pass both proof gates and are recorded in the ledger.
Leave scheduler fairness, delivery, and latency outside this induction.
