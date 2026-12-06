---
id: task-nuclear-pilot-nucleus
level: low
status: in-progress
blocked_by: ["task-nuclear-pilot-atom", "task-nuclear-asymmetric-tensor-import"]
---

# Pilot one nuclear observable

Proposed next case: a stable light nucleus's ground-state observable, such
as deuteron binding energy. Pin evaluated measurement data and uncertainty.
Compare a conventional calculation with an asymmetric-tensor calculation if
the pinned upstream supplies a route to the same observable; document the
equations and fit inputs behind each. If no comparable upstream prediction
can be reproduced, record the gap and compare two runnable conventional
approaches. An evaluated value used to set model parameters only calibrates
the model for this datum.

Done when each runnable approach has an accuracy/gas/time receipt under the
same case contract, and the comparison identifies what the nuclear case
required that the atomic pilot did not.

## Evidence

In progress, **UNRATIFIED**. The [v2 registration](../nuclear/cases/D-Bd-cal-v1/registration-v2.md)
is frozen at `dda6e4e`; host attempts were allocated at `ae30aeb`.
`tools/ilk-remote --no-merge --lane nuclear-v2-synthetic tosh -- ilk-python -B nuclear/cases/D-Bd-cal-v1/test_synthetic.py`
passed 8/8 tests in 2.218 s. These include the tiny known-answer solve,
method-specific approvals, incomplete cost accounting and the watchdog. They
are not a measurement comparison. The earlier fitted bank replay (`9d6c1dc`)
and the failed v1 strictness audit (`b951b1a`) remain distinct from v2.
