---
id: task-nuclear-calibration-dbd-gas
level: low
status: done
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

## Evidence (2026-12-07)

The [T gas note](../nuclear/cases/D-Bd-cal-v1/runs/v2/gas-T.md) sits beside the v2 result. Its output is in
`gas-T.json`, reproduced by `python3 -I gas_bound.py` from `runs/v2/`. No physics was run, and no sealed artifact,
attempt directory or `result.md` was edited.

- **Schedule.** W0/v1-UNRATIFIED, from `working-decisions.md#meter-calibration-only`. The atomic receipts use the
  same unit: atomic C = 12, F = 14,905,262 and U = 4 gas per full evaluation.
- **T total.** T's recorded counts are identical across 4 trials × 2 hosts. They price at **1,330,747**: dots
  155,545, 36,485 Gaussian requests as exp at 32 = 1,167,520, and spectral bounds 7,682. Adding a source-derived
  ceiling for the unrecorded work in the pinned `primary.cpp` (sha `b8ea3acc…`) gives **≤ 63,784,748 per full
  evaluation, within the 1e8 cap**. That ceiling covers ≤ 920,640 reduction steps and ≤ 2,757,125 rotations,
  assembly arithmetic 171,891, and finite scans plus bisection 2,469,280. Pricing the two directed MPFR exp calls
  per request at all six precisions, the worst case, still gives 76,627,468.
  This is a bound, not a meter: `cap_certified` stays null.
- **Omitted.** MPFR internals, the Python bank decode, ctypes and band copies (memory, free under W0), the
  prepare and identity stages, and the separate verifier.
- **C not comparable.** It has 249,600 priced outer and bounds gas, plus 9,599 unpriced opaque `av18pw` calls.
  Reduction rotations are unrecorded; the same ceiling at n = 19,198 is 5.99e9, 59.9 times the cap. Its eigenvalue
  is uncertified: counts (1,1), with the lowest level below the lower endpoint.
