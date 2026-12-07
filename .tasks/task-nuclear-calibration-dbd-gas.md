---
id: task-nuclear-calibration-dbd-gas
level: low
status: pending
blocked_by: []
---

# Close the deuteron pilot's gas gap from its recorded counts

The [v2 result](../nuclear/cases/D-Bd-cal-v1/runs/v2/result.md) says "Gas total and cap compliance unknown." T
records per-evaluation counts, about 36,485 Gaussian requests per evaluation (in
`runs/v2/*/result.json` `gas.per_completed_evaluation`), but the total is not mapped to a schedule and
`cap_certified` is null. C records only partial-wave potential calls.

Done when a note beside the v2 result does the following, without new runs or edits to the sealed artifacts:

- Maps T's recorded counts onto a named, versioned gas schedule, such as the
  [ILK gas schedule](../nuclear/gas/), and states T's total per evaluation and whether it is within the 1e8 cap.
- States which costs are omitted.
- Records why C's gas is not comparable: its counts are partial and its eigenvalue is uncertified.

If the counts cannot support a total, record that as the documented gap.
