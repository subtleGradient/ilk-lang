---
id: task-nuclear-calibration-format-record
level: low
status: pending
blocked_by: []
---

# Record what the two pilots changed about the solution format

The calibration component requires this before scaling up. The lessons are scattered:

- The atomic pilot showed that zero-tick timing of tiny kernels needs frozen batch timing
  ([C receipt](../nuclear/cases/H-A6-replay-v1/receipts/C-v1a.md)), and that a reference taken from a CODATA
  adjustment cannot validate prediction.
- The nuclear pilot showed the need for fitted-bank pinning, grid and channel regulation, lowest-eigenvalue
  certification and a separate assembly bound (`task-nuclear-pilot-nucleus` Evidence). It also showed that gas
  totals need primitive counts.
- Partial gas went unreported against the schedule.

The [v1 template](../nuclear/solutions/v1/template.md) has not changed since `972f312`.

Done when a short dated changelog section in `nuclear/solutions/v1/` (or a v1.1 template) lists each
pilot-driven change or open question, with a link to its source receipt. It must also say which changes are
adopted and which are only proposed. Pending a ratified standard, label it UNRATIFIED.
