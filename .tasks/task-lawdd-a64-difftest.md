---
id: task-lawdd-a64-difftest
level: low
status: pending
blocked_by: ["task-lawdd-a64-semantics"]
---

# Differential-test the Lean AArch64 model against real hardware

For every admitted instruction, generate random register, flag and vector
states and immediates (including edge values: 0, −1, INT_MIN, sign
boundaries, every shift amount used). Run the single instruction natively in
a tiny harness and in the Lean model, and compare full post-states. Run on
cake (M4, macOS; see [tools/README.md](../tools/README.md)). Gold is
optional, and only through `tools/gold-slot`.

Done when every admitted instruction has passed at least 100k random states
plus its edge set on cake with zero mismatches, mismatches found along the
way are fixed in the model (each with a note), and the harness re-runs with
one command so that every future admission must pass it.
