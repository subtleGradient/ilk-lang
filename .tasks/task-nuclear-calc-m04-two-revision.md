---
id: task-nuclear-calc-m04-two-revision
level: low
status: pending
blocked_by: []
---

# Compare M04 at d2bda8d and 01ada1f; isolate the promised Hoyle fixes

Binyamin's [#106 reply](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7475121913)
calls the lost Coulomb tail (~0.46376 MeV/pair) and the forbidden K=2 Hoyle channel bugs; the
relayed review found the pushed M04 at `01ada1f` still has the bare `v2a` line, K=2 in `k_modes`,
and a live Soldner return. Treat `01ada1f` M04 as the pre-fix control. Verify which return path
executes, then apply the Coulomb-tail fix and K=2 removal separately and together (our patch,
outside the vendored prefix) with one state-selection rule. Hoyle is exposed calibration:
diagnostic only.

Done when a results file gives the four Hoyle energies with run receipts and the code-path facts,
and a note is left on #106 if the pushed code and the comment still disagree.
