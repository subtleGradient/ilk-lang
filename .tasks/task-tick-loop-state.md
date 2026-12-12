---
id: task-tick-loop-state
level: low
status: pending
blocked_by: ["task-tick-prove-cells"]
---

# Prove tick's reachable data invariant and boundary progress

Start at word 137 under the [setup precondition](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12).
Use [prefixRun](../proto/tick.ilk/laws/loop.aarch64.ilk.lean) and the checked block results. Prove the
mapped ranges of every load/store and kernel buffer (including immutable image literals), and discharge each
embedded call's preconditions and return existence with the actual cell proofs. Include the LDR X access.

Relate x24, x25, parser state, slot modes, ages and live fd generations to the trace at block boundaries.
Handle the transient accepted fd, failed ADD, stale events and fd reuse. Show the table count equals the
serving snapshot before each tick, and `AtMostN 43000` for every prefix. Do not assume any of these invariants.

Done when the subset and axiom gates check the induction and progress on the shipped ELF, with ledger evidence.
