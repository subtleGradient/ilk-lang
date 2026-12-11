---
id: task-shatter-prereg
level: low
status: done
blocked_by: ["task-shatter-plan", "task-shatter-ledger", "task-shatter-paper"]
---

# Freeze the shatter preregistration

[`proto/amtflow/SHATTER-PREREG.md`](../proto/amtflow/SHATTER-PREREG.md) from [SHATTER-PLAN.md](../proto/amtflow/SHATTER-PLAN.md) §1–3 and §6: axioms, axes and ranges, the scorecard with tolerances and the dev and holdout split, how each target is measured, the persistence test, the knob rule, holdout custody (who may evaluate it, and the log), the negative controls and planted targets with their seeds, the stop rules. Freeze and record the sha256 here.

Done when the hash is recorded and no sweep run exists.

Added by [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md): the pass marks of razors R0–R9, the recurrence rule and its controls, and the replayable check are frozen in the same file.

Corrected by [COLLIDER-PLAN.md](../proto/amtflow/COLLIDER-PLAN.md): freeze also the generic ensemble and its genericity check, the `evidence` and `planted` labels, the fresh-seed rule, the N axes, razors E1–E10 in place of R0–R9, the flag and eviction rules, and the scheduler's stop rules.

## Evidence

Frozen 2026-12-11 17:03 EST, before any sweep run: [SHATTER-PREREG.md](../proto/amtflow/SHATTER-PREREG.md), sha256 `e142224280f0c18633e816666e20966021ad7bc86e2820f3caa36c64e2e9569a`. Freezes SHATTER-PLAN §1–3, §6 and COLLIDER-PLAN by hash; adds stage S1's numbers and the planted wrong size.
