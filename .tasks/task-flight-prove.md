---
id: task-flight-prove
level: low
status: pending
blocked_by: ["task-flight-a64"]
---

# Prove the AArch64 Flight encoder

Its cells against the laws, in the Lean model, admitting what it needs through the SOP. The laws to carry: byte-exact output, bounded memory, and the
streaming law. Predict the cost first, from what `tick`'s proofs cost.

Done when the encoder is `proved (draft law)` and its blind mutants are rejected.
