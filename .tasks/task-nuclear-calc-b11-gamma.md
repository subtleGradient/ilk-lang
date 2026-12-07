---
id: task-nuclear-calc-b11-gamma
level: low
status: stale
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

## Status: stale (stopped by the frozen design rule)

The [source audit](../nuclear/theory/results/b11-source-audit.md) (`173a8c8`) found "two
established branches; extras not testable". No documented 95% limit at ≤ 1% exists for the only
possible third line (5.02 → 4.44 MeV, 575.30 keV). The triton gate gives "< 5%"; the
proton-gated "< 0.3%" (1965OL03) has no stated confidence and its full text was not read.
[FINAL](../log/2026/12/2026-12-07-astrapair-gan-gamma-patterns/FINAL.md) says to stop before
timing or building in that case, so no calculator was built. Frozen ratio interval, should this
ever be reopened: R = I(→1/2⁻₁)/I(→g.s.) ∈ [0.148, 0.185]. A one-ratio benchmark is too weak to
fund two developer-days. Reopen if (a) the 1965OL03 or 1982MI08 full text documents the limit,
or (b) Binyamin names a case with two viable schemes on
[#110](https://github.com/lilalittle/asymmetric-tensor/issues/110).
