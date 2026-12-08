---
id: task-continuum-linear-ea-test
level: low
status: done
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

### Result (2026-12-08): every candidate fails

**Done.** No Û-invariant energy in the preregistered set reaches p ≥ 0.98. Every exponent that could be measured is 0.73–0.78 (≈ ¾). Details are finding 4 in the [clebsch README](../proto/clebsch/README.md).

| candidate | ζ = 0.04, γ = 0 | ζ = 0.04, γ = 0.1 | ζ = 0.16, γ = 0 / 0.1 |
|---|---|---|---|
| L | p = 0.747 · invalidated | p = 0.757 · invalidated | failed as run (A = 1–2 / A = 1 only) |
| det | p = 0.748 · invalidated | p = 0.751 · invalidated | failed as run (A = 1–2 / A = 1 only) |
| SS | p = 0.732 on A = 1–5 · invalidated | p = 0.777 · invalidated | failed as run (A = 1–2 / A = 1 only) |
| AA | failed as run (no knot) | failed as run (no knot) | (ζ not read; not in the grid) |
| t1 (T₀₀) | failed as run (no knot) | failed as run | failed as run |
| t2 (T₀₀ + q) | failed as run (no knot) | failed as run (A = 2 only) | failed as run |

**Commits.**
- `3450cd0`: preregistration.
- `651aae9`: forms 3–5 (float64 law, c99, Vulkan, evidence lines), `loop.py --cap-s`, and `rel_dE`/`dt` per row.
- `e265140`: the c99 relax tier's portable barrier.
- `84fceb9`: the three run JSONs, and `clebsch_ctypes` loading `.dylib` on macOS.
- The closing commit: plates, kill records, the scored page and these notes.

**Checks.**
- `ilk check proto/clebsch.ilk`: 14/14 PASS on tosh (x86_64, c99 + Vulkan) after each kernel change, and 9/9 PASS on cake (darwin-arm64, c99 + colscale's metal/aarch64).
- Float64 finite-difference gradients of forms 3–5, at γ = 0 and 0.5: relative error ≤ 3.3e-8 (`proto/clebsch/tools/gradcheck_forms.py`, on tosh).
- Not verified: gold (no run there; `gold-slot` was not needed) and cake's GPU (the clebsch package has no Metal tier).

**Runs.** All used the preregistered lattice, `--no-score` and `--cap-s 1800`. Fields `*-fields.npz` stay on disk and are gitignored.
- `runs/20261208-121648`: L and det, tosh Vulkan, 96 configurations, 460 s, converged.
- `runs/20261208-121550`: SS and AA, tosh Vulkan, 72 configurations, 396 s, converged.
- `runs/20261208-124116`: t1 and t2, cake c99, 96 configurations. All 30 laps ran in 1747 s and the run ended unconverged (max rel dE was still large, from configurations that were unwinding). It did not hit the cap.

**Deviations from the preregistration.**
- The filter, the grid and the pass rule were applied as written.
- The cake run needed two code fixes before it could start, so there were two failed launches, both public in this log. First, macOS has no `pthread_barrier`, so the c99 relax tier would not build. Second, `clebsch_ctypes` looked for `.so`. Neither fix changes the arithmetic, and both tiers re-passed `ilk check`.
- The ζ = 0.16 failures come from the initial rule (its widening cap left the start past cavitation), not from the energy. A fixed initial rule would be a new entry.

**Records.** Each candidate has a plate and a record. The record is `invalidated` where p was measured and is below 0.98, and `failed-as-run` where no exponent was defined. No candidate passed, so none is alive without a record.
- Plates: `proto/clebsch/print/plates/linea-*` (22).
- Records: `proto/clebsch/kills/2026-12-08-linea-*` (22): 6 `invalidated` and 16 `failed-as-run`.

**What it does not show.**
- Only one lattice was used (72³, h = 0.203, A ≤ 6), with one initial rule.
- The fit range is only A = 1–6. Over that range E ∝ A^¾ and E ∝ A already differ by a factor of 6^¼ = 1.57 at A = 6, so the test separates them clearly.
- The invariants are Û's at T1. A combination outside the preregistered set (other powers, mixed terms) is untested.
