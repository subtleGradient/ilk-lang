---
id: task-nuclear-calc-trinucleon-ff-score
level: low
status: pending
blocked_by: ["task-nuclear-calc-trinucleon-ff-prereg"]
---

# Score the preregistered trinucleon form factor

Run the frozen calculator, score both isotopes against all rows and the comparators, report
pulls, wall time and peak memory. No operator change after scoring; diagnostics (M03
contraction, neutron extension, density × prescription cross) are labelled diagnostics.

Plan: [synthesis §1](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md),
[calculator gates](../nuclear/decision-records/calculator-planning-gates.md).

Done when a results file reports the verdict under the preregistered rule, including failures,
and names whether ⁴He transfer is earned.
