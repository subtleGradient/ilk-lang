---
id: task-nuclear-calc-b11-gamma
level: low
status: pending
blocked_by: ["task-nuclear-calc-gamma-pattern-design", "task-nuclear-calc-b11-source-audit"]
---

# ¹¹B/¹¹C bound-state gamma pattern from the continuum Hamiltonian

Scope narrowed by the [design debate](../log/2026/12/2026-12-07-astrapair-gan-gamma-patterns/FINAL.md): the 5.02 MeV parent only, with that FINAL's frozen operators, controls, stops and caps. Runs only if the source audit passes.

Binyamin's [#110 candidate](https://github.com/lilalittle/asymmetric-tensor/issues/110): ¹¹B
(2α+t) and mirror ¹¹C (2α+h) bound states below S_α. Using the M04 GCM machinery at `01ada1f`
with no new fitted parameters, compute levels, J^π, multipolarities, B(Mλ) and branching ratios
from each initial state under the benchmark frozen by `calc-gamma-pattern-design`. Then score
against ENSDF/TUNL A=11 (Kelley et al., Nucl. Phys. A 880, 88 (2012)) and the frozen shell-model
comparator. Label: model-unseen, publicly evaluated (the snapshot holds 76 A=11 gamma rows); not
blind. Secondary ¹⁰B relative-intensity test only if the design adopts it.

Done when frozen predictions are committed before scoring and a results file reports matches,
misses, extra lines and cost.
