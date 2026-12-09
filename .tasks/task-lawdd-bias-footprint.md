---
id: task-lawdd-bias-footprint
level: low
status: pending
blocked_by: ["task-lawdd-bias-law", "task-lawdd-a64-semantics", "task-lawdd-subset-gate", "task-ilk-mc-design"]
---

# Prove `bias`'s footprint law for every input (verdict L1)

Write the AI-owned proof file at the place the design chose (beside the
cell, if that is what was decided). Prove the footprint law from
[task-lawdd-bias-law](task-lawdd-bias-law.md) against the decoded words of
the built cell under the Lean AArch64 model. That needs loop invariants for
the copy loop and the two nested mask loops. Write those invariants as
annotations where [the listing design](../proto/notes/ilk-mc-listing-design.md)
says they live (in the committed listing, or in `bias.s` comments), using
its syntax, so they sit next to the instructions they describe. The proof file treats them as obligations it must
discharge, never as facts. Progressive refinement: don't wait for
[the round-trip tool](task-ilk-mc-roundtrip.md). Start from the hand-made
sample listing, or keep the invariants in the proof file for now, and move
them into the generated listing once the tool lands. Admit each tactic or lemma
through the SOP as you need it, with real pain numbers.

Done when `ilk prove` passes under the gate on tosh and cake, `#print axioms`
is clean, the warm re-check time is recorded, and three hand mutations of
`bias.s` are each rejected: a store one row past `Lq`, a stack
over-allocation that breaks the bound, and a skipped SP restore.
