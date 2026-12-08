---
id: task-nuclear-pilot-transfer
level: low
status: done
blocked_by: ["task-nuclear-pilot-atom"]
---

# Test the first isotope transfer, H to D

The define-solved seed's first milestone includes D as well as H. Freeze the
method, tolerance and cost gates before comparison. Count D 1S–2S conditioned
on H and the D−H shift as one observation group. Do not present this public
comparison as blind. No D line or radius extracted from it may enter the solver.

Done when a replay receipt reports both related outputs, or a documented gap
identifies which target-excluded input or method is missing. Keep exposed
development calculations and conditional nulls separate from a clean test.

## Evidence

Astra-pair contract 3838e2c, freeze f2cb435, direct-child output on branch `evidence/nuclear-d-v1a`, two arithmetic receipts in `nuclear/cases/D-A5-transfer-v1/*-v1a.md`. On tosh via `tools/ilk-remote` the manifest-checked sandbox on one core had no network or catalogue. Six unmetered invocations, independently verified exact arithmetic and counter vectors per route. Exposed finite-mass diagnostic costs 21 gas; invariant leading null 13. Both returned related D/shift fields; no target-free physical comparison is claimed. `python3 -B nuclear/cases/D-A5-transfer-v1/test_synthetic.py`: 2 tests pass. Reopen only with a target-excluded mass combination, audited reductions and bounded omitted physics, not retrospective relabeling.
