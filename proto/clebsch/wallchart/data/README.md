# Nucleus shapes for the wall chart

[`shapes.json`](shapes.json) gives the poster a small 3D shape per nucleus, derived from continuum (AMT) mechanics where we have one, plus a confidence tier. [`build_shapes.py`](../build_shapes.py) writes it in about 2 s. It reads committed sources only, so it is light enough to run on gold:

```sh
uv run --no-project --with numpy python proto/clebsch/wallchart/build_shapes.py
```

## Contract

- `shapes[card_id]` exists for confirmed, estimate and rough cells. **A missing card_id means unknown (?).**
- Each record has `tier`, `badge`, `check` (`pass` / `mixed` / `fail` / `none`), `checks` (the individual comparisons), `geometry`, `provenance`, `custody`, and sometimes `alternatives` (other shapes for the same cell, such as M05's own tournament winners).
- Geometry kinds:
  - `clusters`: α centres in fm. They are in the principal frame, with z on the distinct axis (the long axis when γ ≤ 30°, the short one when γ > 30°). Each α is a Gaussian of `width_fm` 1.43. `beta2`, `gamma_deg` and `q0_efm2` come from the centres. `blocks`, when present, lists valence pieces (n, p, 2n, 2p, d, t, h) that the model puts in spherical orbitals. They are listed, not placed. Draw them as a halo, if at all. `core` names the core whose centres are drawn.
  - `deformation`: `beta2`, `gamma_deg` (null means axial), `r0_fm` 1.2, optional `r_rms_fm`, and `sign_known`. When `sign_known` is false, β₂ is drawn prolate by convention.
  - `sphere`: `r_rms_fm`.
  - `knot_preimage`: about 140–310 points on the clebsch knot tube, in model units. There is no fm scale.
- `counts` holds the tier counts over the poster's own cell set: ground states not marked `estimated_only`.

## Tiers

A model can be internally confirmed without being physically verified. The tiers keep those two apart.

| Tier | Badge | Meaning |
|---|---|---|
| confirmed | ✓ | A restart-confirmed model shape, or one unique by construction, on a `dev` cell. Its charge radius and every measured deformation observable match within tolerance. A deformed model also needs at least one deformation check. |
| estimate | ⚠ | The model shape exists and is internally confirmed: a restart-confirmed search, or Binyamin's published core plus a converged upstream orbital. But either it is not checked (no data, or custody withholds the data) or the check is mixed. |
| rough | ⚠ + blur | Any of: an OURS extension (ladder blocks); an unconfirmed single basin; a hand-picked or folded representative geometry; a route spread over 1 MeV; a model shape that **fails** every check it has; or a shape inferred only from measured deformation, with no continuum geometry. |
| unknown | ? | Nothing defensible. |

**Tolerances** (also in the JSON):

- Charge radius within 3 %.
- |ln(β₂ model / β₂ measured)| ≤ ln 1.5. This is the threshold preregistered for [cluster-rotor](../../../../nuclear/theory/results/cluster-rotor-prereg.md) on lane/nuclear.
- Sign: prolate vs oblate. Skipped when the model γ is within 30° ± 10°.
- A model |β₂| < 0.02 counts as spherical. A spherical model with measured B(E2) strength fails the size check. Doubly magic ¹⁶O is the case: its measured 2⁺ strength is not a static deformation.

The 3 % radius tolerance was chosen after the M05 audit's radius table was public, so it is not a blind test.

**Measured values:**

- β₂ comes from B(E2; 2⁺₁ → 0⁺) (ENSDF `b_e2_wu`, Raman convention, R₀ = 1.2 A^⅓). The sign comes from Q(2⁺₁), using Q₀ = −(7/2) Q_s. Both are used for even–even nuclei only.
- For measured-only odd cells, β₂ comes from the ground-state Q, assuming K = I.
- Radii are from `nuclides.csv`.

## Custody

Measured values are read only for **dev** cells, using the judge's split: lane/nuclear's frozen `lockbox.py`, then `holdout.py`.

- Lockbox and holdout cells keep their model shape, but nothing is compared with them. Their checks read `withheld`, so they cannot be confirmed.
- No measured-only shape is drawn for a lockbox or holdout cell.
- ⁴He (lockbox) and ²⁸Si (holdout) are estimates for this reason only.

## Sources

| Source | What it gives | Tier ceiling |
|---|---|---|
| alpha-shape-gen v4 checkpoints, 4–9 α (lane/nuclear `nuclear/theory/results/alpha-shape-gen-v4-*/checkpoint-08.json`) | restart-confirmed free-shape minima of M05's E_LOCV4 at `03af72a`: ¹⁶O … ³⁶Ar | confirmed |
| v4 ⁴⁰Ca (10 α) | upper bound only (`needs_more_starts`) | rough |
| v3 seeds, 13 and 14 α | lowest accepted endpoint; unresolved, and unfinished starts were lower | rough |
| M05 tournament (`candidate_architectures`, AST-loaded from the pinned file) | printed and audit-converged winners for the nine cores, as `alternatives` | (alternatives) |
| `amt_chart.csv`: M05 Stage 3A | Binyamin's own core ± 1 nucleon; drawn as the core plus a block | estimate if the core is confirmed and there is one route, else rough |
| `amt_chart.csv`: OURS-ladder-sph / -def | core ± small blocks | rough |
| `amt_chart.csv`: M04 Table 10, M03 | light nuclei. M04 mixes many hand-built configurations, so the drawn 1/2/3-α topology is folded to the model radius (r² = r_α² + ⟨R²⟩, r_α = 1.690 fm). A = 2, 3 are drawn as spheres. ⁴He is a single α, unique by construction | rough (⁴He: confirmable) |
| clebsch runs `20261208-011343` (Lagrangian form, ζ = 0.04) | knot steady states for A = 2–6. Only seed 0 holds its charge, and `-114827` is a replay of it, not a restart. Binding is off by about e⁴. The paper's T₀₀ energy holds no knot | rough; primary only for ⁵He |
| ENSDF levels / gammas / moments (dev only) | measured deformation, with no continuum geometry | rough |

## Result (lane/nuclear `ba1b004`, 3,340 cells)

| Tier | Cells |
|---|---:|
| confirmed | 1 (²⁴Mg) |
| estimate | 6 (⁴He, ¹⁵O, ²⁰Ne, ²⁸Si, ³²S, ³⁶Ar) |
| rough | 819: 641 measured-only, 151 OURS ladder, 22 upstream light/3A/3B cells, 4 search cores (¹⁶O fails its checks; ⁴⁰Ca, ⁵²Fe, ⁵⁶Ni are unconfirmed), 1 knot (⁵He) |
| unknown | 2,514 |

The JSON also holds a ladder record for ⁵⁹Ga, which the poster does not draw (`estimated_only`), so `counts_by_source` sums to 820.

Notes on individual cells:

- **²⁴Mg** is the only cell that passes everything:
  - radius −2.5 %
  - β₂ 0.52 vs 0.61
  - prolate, as measured
- **²⁰Ne, ³²S, ³⁶Ar:** the deformation checks pass, but the radius is 4–9 % small, so they are estimates.
- **¹⁶O** fails both its radius (−5 %) and the β₂ size check (the model's tetrahedron has no static quadrupole), so it is rough.
- **¹²C** passes every check, but the drawn triangle is our folding of M04's superposition, so it stays rough.
