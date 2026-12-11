---
id: task-tick-prove-cells
level: low
status: pending
blocked_by: ["task-tick-a64"]
---

# Prove `tick`'s pure AArch64 cells

Parse, render and the slot table, against their laws, in the existing Lean model; admit encodings through the SOP with the hardware diff test.
The law to watch: no request byte reaches any output.

Done when each cell is `proved (draft law)` and its blind mutants are rejected.
