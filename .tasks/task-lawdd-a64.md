---
id: task-lawdd-a64
level: medium
status: done
blocked_by: ["task-lawdd-a64-semantics", "task-lawdd-a64-difftest"]
---

# A minimal, tested AArch64 model in Lean

Only the instructions real cells use, decoded from their machine words, with
semantics checked against hardware. Done when both children are done and
the model's instruction list matches `ADMISSIONS.md`.

## Evidence (2026-12-10)

Both children are done: the model ([semantics](task-lawdd-a64-semantics.md)) and its hardware test
([difftest](task-lawdd-a64-difftest.md): 34 encodings, 3,578,224 cases on one M4, 0 mismatches). The instruction list equals
`[isa]` in [subset.toml](../ilk/lean/subset.toml) (admission A-0001), and a test keeps them equal. Tested on one CPU only.
