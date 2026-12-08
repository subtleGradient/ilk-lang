---
id: task-continuum-linear-ea-test
level: low
status: pending
blocked_by: ["task-continuum-t00-energy"]
---

# Can any Û-invariant energy give near-linear E(A)?

The invalidation test for the AMT formulation:
- **Candidates:** the Lagrangian form, T₀₀, and a small set of Û-invariant combinations (S:S, A:A, det Û, powers).
- **Method:** fit E(A) ∝ A^p on A = 1–6 (or larger).
- **Pass:** p ≥ 0.98, giving about 1% binding.

Record every candidate in the graveyard or on the podium.

## Evidence

### Preregistration (2026-12-08, committed before any candidate run)

Written before the kernel forms below exist and before any of these candidates has run. Nothing in this block changes after this commit. Any later deviation is listed under "Deviations" with its reason.

**Candidates.** In units where the quartic coefficient is 1, with s = Σ|D_i n|², q = Σ_{i<j}|D_i n × D_j n|², ε = ζs (T1 maps the load to s), and the vacuum costing 0:

| id | energy density e₀ | Û invariant | form (`prm[3]`) |
|---|---|---|---|
| `L` | f(ζs)/ζ + q | ¼(Û:Û − 4), the Lagrangian | 0 (exists) |
| `t1` | min(s, 1/ζ) | T₀₀ = P_c(1 − α_s²), §4.1 (the paper's T₀₀ contestant) | 1 (exists) |
| `t2` | min(s, 1/ζ) + q | T₀₀ + ¼A:A (our labelled variant, T3) | 2 (exists) |
| `SS` | f(ζs)/ζ | ¼(S:S − 4), the symmetric half of L | 3 (new) |
| `AA` | q | ¼A:A, the antisymmetric half of L | 4 (new) |
| `det` | ((1 − ζs)⁻² − 1)/(2ζ) + q | (−det Û − 1)/2: det Û = −(α_s⁻⁴ + Σ_{i<j}A_ij²) | 5 (new) |

**Powers.** Each form also runs with the paper's hyperelastic square, e = e₀ + γe₀², at γ = 0.1. That is the "powers" family; no other power is tried.

**Grid** (the whole set; nothing is added after seeing results):
- `L`, `SS`, `det`, `t1`, `t2`: ζ ∈ {0.04, 0.16} × γ ∈ {0, 0.1}.
- `AA`: ζ = 0.04 (used only by the initial rule's load cap) × γ ∈ {0, 0.1}.
- 22 variants. Lattice as T₀₀'s main run: N = 72, h = 0.203 (hq 208), A = 1–6, seeds 0 and 1, 30 laps × 400 steps, tol 2e-5. `--no-score`: no measured data is read by the runs.

**Measure.** Per variant and A, the lowest-energy steady state: E, Q, r_rms, edge finite; |Q − A| < 0.5 (nearest integer is A; stricter than loop.py's 35%, which admitted a lost unit at A = 5); edge ≤ 0.01. Then p = least-squares slope of ln E against ln A over the A that have one.

**Pass rule.** p ≥ 0.98 on A = 1–6. An exponent is defined only if A = 1 and at least 4 of A = 1–6 have a steady state.
- p ≥ 0.98: passes; gets a plate and stays alive.
- p < 0.98: **invalidated** by this test (a kill record), and still gets a plate.
- No exponent defined: **failed as run** (no knot held on this lattice in this budget), a kill record in that category, not a theory kill. Its plate has rows only where it predicts.

**Run cap.** About 30 min of wall time per run. A run stopped at the cap is recorded as capped; its partial laps are used as they stand.

**Where.** tosh (Vulkan) and cake (c99), lane `linea`; gold only through `tools/gold-slot`.
