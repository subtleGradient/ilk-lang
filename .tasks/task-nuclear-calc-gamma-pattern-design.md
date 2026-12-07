---
id: task-nuclear-calc-gamma-pattern-design
level: low
status: done
blocked_by: ["task-nuclear-calc-gamma-a7-replay"]
---

# Design the preregistered gamma branching-pattern benchmark

Run the Astra debate (`tools/gan`, effort high, rounds 3) on
[gamma-patterns.md](../nuclear/questions/gamma-patterns.md) with the A=7 replay as context.
Choose one light system with multiple branches from one initial state, a pinned shell-model
comparator, the matching rule, thresholds and stop rule. Binyamin answered
[#110](https://github.com/lilalittle/asymmetric-tensor/issues/110): primary ¹¹B/¹¹C bound states
(presence/absence of companions in the 6.7–6.8 MeV region), secondary ¹⁰B 1⁺ vs 2⁺ relative
intensity, plus an exposure ledger. Include his reply and the
[reply record](../nuclear/theory/upstream-replies-2026-12-07.md) as context. The A=11 data is in our
ENSDF snapshot: label as model-unseen, not blind.

Done when a frozen benchmark spec is committed with the debate's FINAL/DISSENT and which side was
followed, or the record says why no system is ready.

## Evidence

Astra–Astra debate, high effort, three rounds; converged; audit found no blocking objections
([FINAL](../log/2026/12/2026-12-07-astrapair-gan-gamma-patterns/FINAL.md),
[audit](../log/2026/12/2026-12-07-astrapair-gan-gamma-patterns/91-audit.md)). The frozen design
is in FINAL. Parent: ¹¹B 5.02 MeV 3/2⁻, tagged by ⁷Li(⁷Li,t). Lines scored at ≥ 1% of the
strongest direct line, one-to-one matching within 100 keV, branch ratios within ×2. The model must
strictly beat Cohen–Kurath (`ckpot.snt`) and equal-B(M1) controls. Stop qualification if CK lies
inside the experimental interval. Cap: two developer-days, two cake hours. **First a
four-person-hour source audit of detection sensitivity; no calculation until it passes.**
Binyamin's 6.7–6.8 MeV doublet was not chosen: its assignments are public and well established,
so it cannot discriminate. I followed the synthesis, including A's choice to keep the Gordon term
(`dgh`), with the audit's warning that the pushed full-K builder stores spin–orbit separately.
