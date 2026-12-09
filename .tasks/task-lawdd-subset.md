---
id: task-lawdd-subset
level: medium
status: done
blocked_by: ["task-lawdd-subset-sop", "task-lawdd-lean-toolchain", "task-lawdd-subset-gate"]
---

# The ILK Lean subset: pinned, gated, and grown only by admission

Done when a pinned Lean toolchain checks `.ilk.lean` files on tosh and cake,
a gate rejects anything outside the admitted subset, and the SOP plus its
admissions ledger explain every feature in use.

## Evidence (2026-12-09)

All three children are done: the charter (lane/lawdd-sop), the pinned toolchain and `ilk prove` (lane/lawdd-toolchain), and the gate (lane/lawdd-gate). Open ruling: the gate implicitly allows `IlkLean.*` imports in scope `lib`; this is recorded in SUBSET.md but is not yet a `subset.toml` entry.
