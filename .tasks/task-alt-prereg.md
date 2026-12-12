---
id: task-alt-prereg
level: low
status: done
blocked_by: ["task-alt-plan", "task-alt-distance"]
---

# Freeze the alternatives' preregistration

[`proto/amtflow/ALT-PREREG.md`](../proto/amtflow/ALT-PREREG.md): the lexicographic objective; reality razors RR1–RR10 with pass marks and tolerances; which are on paper and which are runs; the distance convention by reference to its table; for each of the three runs its medium, constants and their ranges, generic starts, seeds, grids, what is measured and the mark; the `known-answer`, `evidence` and `planted` labels; the rule that a new constant is a knob. The scorecard and holdout of [SHATTER-PREREG.md](../proto/amtflow/SHATTER-PREREG.md) are taken over unchanged. Freeze and record the sha256 here.

Done when the hash is recorded and no alternative evidence run exists.

## Frozen (2026-12-11)

[`proto/amtflow/ALT-PREREG.md`](../proto/amtflow/ALT-PREREG.md) sha256 `f97b45ae8eeec8e8a16583ff7150d65eb0cfc9cfcbcb6cbd93d56cff6087b1dd`, committed before any run of the alternatives. Departures with their distance cost: [ALT-LEDGER.md](../proto/amtflow/ALT-LEDGER.md).

Not as the graph had it: frozen before [task-alt-distance](task-alt-distance.md) is done, on the orchestrator's instruction to write pass marks before each first run. The full distance table stays open; ALT-LEDGER holds only the departures these runs make.
