---
id: task-lawdd-bias-functional
level: low
status: pending
blocked_by: ["task-lawdd-bias-footprint"]
---

# Prove `bias`'s functional law for every input (verdict L4)

Extend the footprint proof's invariants so they also carry the values:
after the run, every `bg`/`bl` cell in range equals `mask_bias` bit for bit.
Reuse the footprint proof; don't fork it.

Done when `ilk prove` passes under the gate on tosh and cake, `#print axioms`
is clean, the warm re-check time is recorded, and a mutation that changes
the local window from 64 to 63 is rejected, as is a mutation that swaps
`cmge` for `cmgt` (or a nearest equivalent). Say whether each mutation also
slips past the existing `rand 16` evidence, which shows what the proof buys.
