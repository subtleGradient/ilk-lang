---
id: task-nuclear-calculators
level: medium
status: pending
blocked_by: ["task-nuclear-calc-trinucleon-ff-score", "task-nuclear-calc-np-archive", "task-nuclear-calc-mirror-timing", "task-nuclear-calc-m05-crossing", "task-nuclear-calc-m04-two-revision", "task-nuclear-calc-gamma-a7-replay", "task-nuclear-calc-gamma-pattern-design", "task-nuclear-calc-b11-source-audit", "task-nuclear-calc-anchor-slater-prereg", "task-nuclear-calc-anchor-slater-scale", "task-nuclear-calc-odd-spins", "task-nuclear-calc-three-cluster-projector", "task-nuclear-cards-alpha-gas-3b", "task-nuclear-cards-ilk-port", "task-nuclear-gap-loop-lap1", "task-nuclear-gap-loop-lap2", "task-nuclear-calc-trinucleon-ff-locv", "task-nuclear-paper-template-c11", "task-nuclear-calc-m05-final-audit", "task-nuclear-remote-sync-tracked", "task-nuclear-calc-alpha-shape-gen", "task-nuclear-calc-trinucleon-ff-locv-self", "task-nuclear-m05-fast-kernel", "task-nuclear-comparator-baselines", "task-nuclear-calc-c13-excited", "task-nuclear-calc-gt-matrix", "task-nuclear-calc-he4-ff", "task-nuclear-calc-c14-gt", "task-nuclear-calc-alpha-chartwide", "task-nuclear-calc-a3-moments", "task-nuclear-gap-loop-correlated-states", "task-nuclear-papers-wide", "task-nuclear-m04-fast-kernel", "task-nuclear-remote-detach", "task-nuclear-papers-theory-wiring", "task-nuclear-papers-theory-wiring-2", "task-nuclear-corr-states-variants", "task-nuclear-ilk-shared-pool"]
---

# Calculators from Binyamin's theory that work, ranked and tested

Dataset growth is paused (user, 2026-12-07). This component replaces further
chart-wide fitting with a ranked set of calculators, each with an
equation-to-observable route, a competitive conventional comparator, a frozen
stop rule and a measured cost. Theory revisions are allowed as labelled
extensions; the continuum is the only premise (see the gates note).

Plan: [calculator gates and decision](../nuclear/decision-records/calculator-planning-gates.md),
[Astra synthesis](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md) and
[audit dissent](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/DISSENT.md).
Heavy runs on cake or tosh via `tools/ilk-remote`, never gold. Cite the upstream pin
(`d2bda8d` or `01ada1f`), file and line for every equation. Label our extensions as ours.

Done when every blocker is done or stale with evidence, and
[the gates note](../nuclear/decision-records/calculator-planning-gates.md) records for each
calculator: verdict (promoted, archived or retired), comparator, cost, and which results are
calibration, replay or preregistered test.
