---
id: task-opening-softening
level: low
status: done
blocked_by: []
---

# Can a softening reserve (the Q reading) open a vacuum from smooth data?

Conditional analytic falsification of the Q reading of [OPENING-TRACTION §5](../proto/amtflow/OPENING-TRACTION.md#5-reference-stiffness-versus-a-release-law): K_local = qK₀ = ρP′ ⇒ P = P_c(ρ/ρ_τ)². Check:
- finite-time vacuum from smooth positive data under bounded expansion (continuity);
- the loss of regularity it would need;
- the exact discontinuous release threshold, with unequal densities and subluminal controls;
- reference against transported inertia;
- zero-temperature classical against AMT;
- consequences for the search.

Paper only; no solver campaigns or native ports.

Done when [OPENING-SOFTENING.md](../proto/amtflow/OPENING-SOFTENING.md) states the result, its scope and consequences.

## Evidence

2026-12-12: [OPENING-SOFTENING.md](../proto/amtflow/OPENING-SOFTENING.md).
- **Falsified, in its scope** (planar 1D, density-only Q, inviscid): finite-time vacuum from smooth positive data. Continuity ρ = ρ₀ exp(−∫u_x) needs a non-integrable expansive gradient or an expansive jump.
    - **Classical solutions:** u_x is bounded above and ρ ≥ C(1+t)⁻¹ (G. Chen, arXiv:1508.04337, abstract checked).
    - **Lax shocks** are compressive.
    - **The invariant-range bound** a ≥ (inf w₀ − sup z₀)/4 holds for classical and invariant-region entropy solutions.
- **Release thresholds** (exact two-rarefaction criterion u_R − u_L ≥ H_L + H_R): at reference density, symmetric U ≥ 2c under Q. Subluminal opening only for √ρ_L + √ρ_R < 1, and never next to reference-density medium.
- **Three closure readings, tabulated:** reference-configuration stiffness gives c; the mixed reading has no traction-free state. Reference and transported inertia are the same momentum equation; only the closure differs. Closed forms checked numerically.
- **Not settled:** multi-D, kinematic q(|v|), entropy solutions where the invariant ranges cross (Liu–Smoller 1980 not checked: web search unavailable).
- **Relativistic inertia, SC-1** (§6): the continuity and invariant-range statements carry over (rapidity invariants, H = 2 asinh(√(s/m))). A release from rest needs 0.980c per side (SC-1a) or 0.943c (SC-1b). No relativistic analogue of Chen's bound is cited, so the remaining case is open. The U5 row of [SOLUTION.md](../proto/amtflow/SOLUTION.md) is updated.
