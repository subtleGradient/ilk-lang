---
id: task-nuclear-calc-m04-two-revision
level: low
status: done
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

## Evidence

- Results: [M04 two-revision results](../nuclear/theory/results/m04-two-revision.md). Raw run:
  `nuclear/theory/results/m04-work/run-01ada1f-cake.json` and `.log`. Harness:
  `nuclear/theory/machines/m04_two_revision.py`. Patch (ours):
  `nuclear/theory/patches/m04-hoyle-coulomb-k2.patch`.
- Code path: the Hoyle V_BO (L1871 call) uses the Soldner element of the L1586 tuple return.
  Recomputing it reproduces the pushed `v2a` bitwise. The A ≤ 7 GCM takes the `rot_only` path.
- Rule (eigenvalue index 1, upstream L1905), energies vs the model's 3α threshold, Ex vs the
  computed g.s.:
  - control −0.092 MeV (Ex 7.466)
  - Coulomb fix only +1.299 (8.858)
  - K=2 removal only +0.759 (8.317)
  - both +2.137 (9.696)
  - The rule's level is box-unstable once either fix is applied. Under both fixes, the
    box-stable lowest level is at +0.098 (Ex 7.657), which is post hoc and not scored.
- Run: cake, 2822 s wall, 6435 MiB peak RSS, 2026-12-07T08:57Z.
- Binyamin's V_BO quote matches at 7.5 and 10.5 fm. At R ≤ 4.2 fm it is off by 0.02–0.08 MeV
  under both metrics.
- Note left on #106: https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7478133518
