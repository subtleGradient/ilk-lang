---
id: task-nuclear-calc-b11-source-audit
level: low
status: done
blocked_by: ["task-nuclear-calc-gamma-pattern-design"]
---

# Audit the ¹¹B 5.02 MeV triton-gated gamma branches for detection sensitivity

Per the [design FINAL](../log/2026/12/2026-12-07-astrapair-gan-gamma-patterns/FINAL.md), "Evidence
gate" (cap: four person-hours). From Carlson & Norbeck, Phys. Rev. 131, 1204 (1963), TUNL 1968AJ02
reaction 8, the Kelley–Sheu adopted rows and any later coincidence study, archive the following:
branch placements, inequalities with denominators and confidence construction, gate purity,
feeding, efficiency, resolution, Doppler/angular corrections, background, and coincidence summing
(the 2895.30 + 2124.473 cascade sum is 0.793 keV from the direct line). The aim is a documented
95% upper limit at ≤ 1% of the strongest direct photon over 0.30–6.00 MeV, or failing that a
record of what the sources do establish.

Done when an audit file states either "sensitivity adequate" with sources, or "two established
branches; extras not testable", plus the frozen experimental ratio interval. No model calculation
in this task.

## Evidence

- Audit: [b11-source-audit.md](../nuclear/theory/results/b11-source-audit.md); branch table: [b11-5020-branches.csv](../nuclear/cards/data/reference/b11-5020-branches.csv).
- Verdict: **two established branches; extras not testable.** The only kinematically possible extra photon is 5.02→4.44 (575.30 keV). Its published limits are < 5% (1963CA09, triton gate; 5.9% of ground) and < 0.3% (1965OL03, p–γ). Neither states a CL, and the originals were not accessed.
- Frozen ratio R = I(→1/2⁻₁)/I(→g.s.) ∈ [0.148, 0.185]: the union of the 95% Gaussian intervals of 1982MI08 (14.4 ± 0.6) and 2009RU04 (14.2 ± 0.6 / 85.8 ± 2.6), with ± assumed to be 1σ. Summing bias is one-sided (it lowers R) and unverified, so the upper end is conditional.
- No model calculation was done, and no theoretical branch predictions were recorded.
