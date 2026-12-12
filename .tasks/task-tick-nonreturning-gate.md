---
id: task-tick-nonreturning-gate
level: low
status: pending
blocked_by: ["task-tick-loop-productivity", "task-tick-setup-proof"]
---

# Gate whole-program nonreturning evidence separately from returning cells

Apply the [gate review](task-tick-prove-loop.md#nonreturning-gate-review-2026-12-12-0a20677)
to a fixed typed statement for the shipped ELF. Preserve the returning proof criteria.
Bind the checked theorem, executable and assumptions into versioned evidence.

Done when the checker accepts a complete positive control and rejects post-setup
safety alone, stale identities, vacuous premises, stuck execution and silent spin.
Document the label and its scope before using it on the server.
