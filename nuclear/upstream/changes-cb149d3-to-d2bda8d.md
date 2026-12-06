# Upstream changes: asymmetric-tensor cb149d3 → d2bda8d

| | |
|---|---|
| Upstream repo | https://github.com/lilalittle/asymmetric-tensor |
| Old revision | `cb149d3ba7d35b41749ba769be4ae56bf76b13db` (vendored at `repos/asymmetric-tensor/`) |
| New revision | `d2bda8d83b861568d0b79c8ab5d3c7d25769c766` (local ref `refs/upstream/asymmetric-tensor/main`; **not merged** into the working tree) |
| Date | 2026-12-06 |
| Method | Static reading of `git diff` / `git show` output. No upstream script was run. Arithmetic spot-checks only. |
| Provenance marking | "(my arithmetic)" = computed by me from numbers in the source. "(my knowledge)" = not in either revision. "Inference" = my reading, not stated by the source. Everything else is read from the cited file and line. |
| Companion | [`inventory-cb149d3.md`](inventory-cb149d3.md) in this directory (sections A–E referenced below as "inventory A", "inventory E12", etc.). |

**Commits in the range** (all 2026-12-06, 22:04–22:05 +0200)

| Commit | Subject |
|---|---|
| `7e0b170` | Create Cavitation Mechanics.tex |
| `a01538b` | Update Cheat Sheet - Condensed.tex |
| `90950ad` | Update Asymmetric Tensor Preprint.tex |
| `d2bda8d` | Update Nuclear Geometry.tex |

**Diffstat:** 4 files, 3872 insertions, 2920 deletions.
- `AsymmetricTensor/Asymmetric Tensor Preprint.tex`: 202 changed lines
- `Cavitation Mechanics/Cavitation Mechanics.tex`: new, 1387 lines
- `Continuum Mechanics/Cheat Sheet - Condensed.tex`: 3324 changed lines
- `Nuclear Geometry/Nuclear Geometry.tex`: 1879 changed lines

No Lean file, doc, test or Python script changed.

**Path shorthand** (paths are relative to the upstream root)
- `new:N` = `Nuclear Geometry/Nuclear Geometry.tex` at d2bda8d, line N
- `old:N` = the same file at cb149d3, line N
- `Cav:N` = `Cavitation Mechanics/Cavitation Mechanics.tex` at d2bda8d
- `CheatNew:N` / `CheatOld:N` = `Continuum Mechanics/Cheat Sheet - Condensed.tex` at d2bda8d / cb149d3
- `PreNew:N` = `AsymmetricTensor/Asymmetric Tensor Preprint.tex` at d2bda8d
- `M00`…`M04`, `temp.py` = the scripts in `Nuclear Geometry/` (identical in both revisions)

## 1. Bottom line

- **Monograph:** V3.3 (two parts, 18 sections, November 2026) became V3.4 (four parts, 16 sections, December 2026). The stated fit-parameter count dropped from "4 (Part I) / 2 (Part II)" to "2". Every A = 6–14 number changed. A = 1–5 numbers are essentially unchanged, but several are presented differently.
- **Scripts:** byte-identical. The runnable scripts still reproduce V3.3. The V3.4 headline numbers match only the docstring of `temp.py`, which does not run.
- **Roster items 1 and 3 now have routes**, in the rewritten cheat sheet: a Bohr-level 1→2 hydrogen transition energy and a closed-form helium ground-state and first-ionization energy. There is still no isotope-shift route (item 2).
- **Inventory trap E12 is mostly resolved:** κ_Hooke, r_e/3, "De = 3", G′(De=3) = 0.90 μ_s and the √α "rung" are now derived or stated in the cheat sheet and in Cavitation Mechanics. The step that turns them into G_M = (9/10)√α·ħc is still made only in the Nuclear Geometry monograph.
- **New trap:** the new Cavitation Mechanics file gives different "zero-parameter" values for the same single-nucleon and deuteron observables as the monograph in the same revision.

## 2. Python scripts

Confirmed unchanged. The git blob IDs of all six files in `Nuclear Geometry/` are identical at both revisions:

| File | Blob |
|---|---|
| `temp.py` | `5003691b` |
| `trefoil_00_build_step12_bank.py` | `bd10c93e` |
| `trefoil_01_part1_hadron_and_static_suite.py` | `9fe60fac` |
| `trefoil_02_static_cuts_and_scission_paths.py` | `1d8dfc86` |
| `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` | `8b1e2447` |
| `trefoil_04_part2_quantum_gcm_z3_to_z7.py` | `72ee3d71` |

**Which monograph version each script now corresponds to**

| Script | Self-declared version | Correspondence at d2bda8d |
|---|---|---|
| `M00`, `M03` | "V3.3 Unified Monograph" | Their Part II content (A = 1–5) is numerically unchanged in V3.4 Part II. Still valid for both. |
| `M01` | "V3.3 … Part I" | Its A = 1 sections match V3.4 Part I. Its four-coupling static sector (A = 2 calibration, contact spectrum, static clusters, ¹¹Li) has no counterpart left in the V3.4 text. |
| `M02` | "V3.3 … Section 14.1" | No counterpart in V3.4. "Module 02" and W_cut are no longer mentioned. |
| `M04` `main()` | "V3.3 … Sections 18–19, December 2026" | Reproduces the **old** V3.3 tables for A = 4–14 (inventory B5, B6). |
| `M04` Section 19/20 runners | same file | Partly V3.4: they contain the mirror-moment B(M1) formula (`M04:3146-3148`), the ⁶Li "AMT_sqrt" B(E2) print (`M04:3567`), the coupled-K Hoyle print (`M04:3579`) and the hard-coded −56.574 ⁸Be energy (`M04:3575`). The docstring's ¹²C energy is −92.310, not the V3.4 value −92.288. |
| `temp.py` | "V3.4 Deductive Four-Part Monograph, Parts III–IV: Sections 12–14, December 2026" (`temp.py:6`) | Its docstring numbers match V3.4 (−92.288, 7.73, 18.9 eV, 7.466, 2119.8, 474.1 / 430.5, 3.628, −57.608, 716.7, −104.693, 4179.0). It is the only file containing ¹³C and ⁸Be-WKB code. It still fails to parse and still has the `sp7_b` NameError (inventory C). |
| "Module 05" | — | Referenced four times in V3.4 (`new:156, 1032, 1062, 1069`) as the super-nucleon Jacobi engine for Hoyle, halos and A = 16–208. No such file exists in the tree at d2bda8d. |

Two V3.4 headline numbers have no computing code that I could find in any script:
- The ¹²C 2⁺ energy 4272.5 keV. `temp.py` computes an "8-stage box" value and carries 4272.5 only as a literal annotation string, `"8-stage box (4272.5 15-st)"` (`temp.py:2450`).
- The ¹²C "extended 15-stage ring basis" energy −92.406 MeV (`new:1218`). No match in any script.

Inference: the pasted crash log at the end of `temp.py` shows that run died in stage 4 (Z = 6, 7), so the V3.4 ¹²C–¹⁴N numbers were not produced by the file in its vendored state.

## 3. Nuclear Geometry monograph

### 3.1 Version, structure and parameter count

| Item | cb149d3 | d2bda8d |
|---|---|---|
| Version label | "V3.3 Unified Monograph" (`old:3`) | "V3.4 Deductive Four-Part Monograph" (`new:3`) |
| Date | November 2026 (`old:68`) | December 2026 (`new:87`) |
| Subtitle | "Zero-Free-Parameter Hadron Structure … (A = 1–16)" (`old:65`) | "Hadron Geometry, Two-Parameter Compliance-Depletion Binding, Sealed Boundary Super-Nucleons, and the Two-Body Nuclear Ladder (A = 1–208)" (`new:84`) |
| Parts / sections | 2 parts, 18 sections | 4 parts, 16 sections |
| Parameter tiers | Four (`old:129-135`) | Five (`new:150-156`) |
| Stated fitted parameters | "0 (A=1); 4 (Pt. I) / 2 (Pt. II, G_B=0)" (`old:1143`) | "0 (A=1); 2 (A≥2: G_S, C_FB; G_B≡0)" (`new:1454`) |
| Calibration targets | Part I: E_d, Q_d, r_d, a_np. Part II: E_d, a_np. | E_d = −2.2246 MeV and a_np = −23.74 fm only (`new:155, 807`) |
| Stated A = 1 accuracy | "0.93%–7.57% fwd" (`old:1145`) | "0.27%–3.27%" (`new:1456`); "0.84%–3.27%" (`new:1438`) |
| Stated compute cost | "~20 min total across Modules 00–04 (1 CPU)" (`old:1153`) | "Seconds to minutes per nuclide on 1 CPU" (`new:1464`) |
| Script references | Full file names of Modules 00–04 (`old:129`) | "Module 00 / 03 / 04 / 05" only; Modules 01 and 02 are never named |

**Removed**
- The whole Part I static four-coupling sector (old Sections 10–12): the potential with g_S, g_M, g_B, c_FB; the deuteron calibration table; the 21-mode contact spectrum; relay and hinge tables; the flat-kinetic A = 2–4 ledger (³H −6.116, ³He −5.475, ⁴He −13.853); the static ⁴He pair ledger (−566.3490); the α-block table (⁸Be…¹⁶O); the 55-pair ¹¹Li ledger (−2409.2).
- The high-Q² form-factor table against Kelly, in which the forward model's G_E^p went negative.
- The four-variant proton-radius table. The "dressed" value 0.9090 fm no longer appears.
- The ΔT_drag operator and its variant numbers.
- The statements "deterministic, RNG-free" and the 16-state ⁵He threshold E_sub = −22.42.

**Added**
- Part III, Section 12: "sealed boundary super-nucleons" with immersion equations of state and a "box inertia" operator ΔT_box (radial and tangential parts, Helmholtz and Soldner variants) (`new:914-1090`).
- Part III, Section 13: U(N_q)-covariant 2B+3B+4B inclusion–exclusion, rank-3 minors, a "non-circular spectroscopy" theorem (`new:1095-1171`).
- Part IV, Section 14: new Z = 3–7 ledger, a ⁸Be Born–Oppenheimer potential and WKB width, ¹³C, a hyperspherical-Jacobi Hoyle state, a 10-row cleavage table (`new:1189-1341`).
- Part IV, Section 15: a "two-body particle/hole ladder" to A = 208, with ¹¹Li and ⁵⁶Fe as qualitative corollaries (`new:1346-1426`). No energies are computed there.

### 3.2 Changed numerical claims

Classes are those of the inventory legend. "→" separates old and new values. Experimental values are the source's own.

**A = 1 and mesons**

| Claim | Old → new | New line | Classification impact |
|---|---|---|---|
| Headline μ_p, μ_n | Circular torus +2.9814 (+6.75%), −1.7683 (−7.57%) → table now adds a column at η̄ = ∓√α: **+2.8192 (+0.94%), −1.9260 (+0.68%)** | `new:548, 561-562` | Same numbers as the old "Mach limit" side check (inventory B1). They are now the headline and are called "parameter-free … derived from 3D free-boundary traction balance in Subsection 8.3". That subsection gives η̄_p* = −0.1000 "≈ −√α" and η̄_n* = +0.0787 "≈ +√α" (`new:659`), which are the values fitted to experimental μ_p, μ_n (`M01:2432-2433`). √α = 0.08542, so the fitted values differ from it by 17% and 8% (my arithmetic). Class stays PRED (ansatz); the word "derived" is not backed by a derivation in the text. |
| μ_p − μ_n with ovalization | — → +4.7452 (+0.84%) | `new:563` | New. |
| μ_p + μ_n; μ_p/μ_n headline | +1.2131 (+37.9%); −1.6860 (+15.5%) → +0.8932 (+1.52%); −1.4638 (+0.27%) | `new:564-565` | Same change of headline as above. The +37.9% and +15.5% residuals are no longer printed. |
| r_E(p) forward | 0.8195 (four variants shown) → 0.8195, shown as 0.7189 + 0.1006 | `new:522, 605` | Value unchanged. The competing "dressed" 0.9090 is gone, so the variant selection noted in the inventory is no longer visible. |
| r_M(n) forward | 0.7215 (−7.50%) → 0.7215, residual not printed; table points to 0.7802 "on Γ_n*" | `new:608` | Unchanged value. |
| O_np | 0.97127 → 0.97127, now compared to \|V_ud\| = 0.97373 (−0.25%) | `new:622` | Comparison value made explicit. |
| Inverse-fit table | "Full A=1 Model" → "Full A=1 Closure"; new row G_E^p*(4 GeV²) = +0.0117 vs +0.0117 | `new:670-683` | Fitted values unchanged (still FIT). |
| U_Hooke(r_e/3) = 137.150 MeV | "fixes the pion mass and Yukawa scale", compared to 138.04 → "fixes the Yukawa range", no comparison | `new:325` | No longer offered as a pion-mass result in the monograph. The cheat sheet still compares it (section 5.1). |
| Pion masses and radius | 140.05 / 136.00 / 0.669 → unchanged; moved from Part II into Part I and Tier 2 | `new:388-394` | Unchanged. |
| g_A/g_V, ΔU_EM, ⟨r²⟩_n, r_M(p), shells, L_p, L_n | unchanged | `new:592, 617, 628` | — |

**A = 2**

| Claim | Old → new | New line | Classification impact |
|---|---|---|---|
| Fit set | g_S, g_M, g_B, c_FB (+ G_S, C_FB) → G_S = 144.80, C_FB = +41.61 only | `new:155, 807, 878` | Four-parameter fit removed from the text. |
| Deuteron Q_d | +0.2858, "Calibrated A=2" (fit target 0.2859) → "bare Q_d = +0.2858 fm²", listed among what the two-parameter eigenstate "predicts" | `new:861` | **FIT → presented as PRED with no stated change of derivation.** In the scripts, 0.2858 is printed by `M01`'s four-parameter fit (`M01:1280`). `M00` prints its own two-parameter Q_d (`M00:546-547`); its value is not known without running. |
| Deuteron P_D | 5.04% (Part I model) → 5.04% (attributed to the two-parameter model) | `new:861, 880` | Same provenance question as Q_d. |
| μ_d | +0.8511 "with empirical μ_p,n; +1.1592 with model" → +0.8511 (−0.74%), no qualifier | `new:861, 880` | The disclosure that 0.8511 uses the empirical nucleon moments was dropped. 0.8511 = 0.879804 − 1.5·(0.379804)·0.0504 (my arithmetic), i.e. empirical moments with P_D = 5.04%. |
| r_E(d) | 2.208 vs 2.128 → 2.208, no comparison value | `new:861` | Unchanged value. Elsewhere the new text gives the vacuum quasi-deuteron radius as "r_d(0) = 2.128 fm" (`new:986`), which is the experimental value, not the model's. |
| a_nn, a_pp | −21.1, −18.3 → unchanged; residuals now printed (+11.6%, +5.8%) | `new:882` | — |
| η_D/S = 0.0233 (−9%); Part I r_0s 3.11; a_nn −28.5; a_pp −38.0; r_d 2.128 calibrated | present → removed | — | Removed along with Part I. |
| r_0s, E_virt, σ_th, ³P phases, Q_d^SRG, f²/4π, G_M | unchanged | `new:802-807` | — |

**A = 3–5**

| Claim | Old → new | New line | Classification impact |
|---|---|---|---|
| ³H, ³He | −8.117, −7.346; r_E 1.821, 2.006 → unchanged. New decomposition: −4.41 − 3.71 and −3.78 − 3.57 | `new:862, 886-888` | Unchanged. The old flat-kinetic values −6.116 and −5.475 are gone. |
| Mirror split | +769.2 keV → unchanged | `new:862, 890` | — |
| ⁴He CG | −25.951, 1.646 fm → unchanged. Shown as −13.80 − 12.15 | `new:863` | The base was −13.853 in V3.3. |
| ⁴He LOCV | −28.242 (and a stray −28.262) → **−28.243** | `new:863, 892, 1243` | 1 keV change with no stated reason; the −28.262 inconsistency (inventory E11) is gone. |
| ⁵He | +0.40 → unchanged, shown as −7.29 + 7.69; now also a cleavage-table row −0.400 vs −0.798 | `new:864, 1287` | The subspace threshold is no longer disclosed. |

**A = 6–14 ground states** (`new:1243-1263`; old values from `old:1539-1557`)

The stated derivation changed for all of these: the old multi-width GCM with one kinetic operator was replaced by the "covariant inclusion–exclusion + ΔT_box" Hamiltonian.

| Nuclide | E old → new / exp (MeV) | r_E old → new / exp (fm) |
|---|---|---|
| ⁶Li | −30.50 → **−31.468** / −31.995 | 2.629 → 2.663 / 2.589 |
| ⁷Li | −37.47 → **−38.451** / −39.245 | 2.468 → 2.540 / 2.444 |
| ⁷Be | −35.63 → **−36.693** / −37.600 | 2.601 → 2.706 / 2.647 |
| ⁸Be | −55.60 → **−56.574** (Soldner; Helmholtz −56.23) / −56.500 | 3.223 → 3.180 |
| ⁹Be | −55.62 → **−57.608** / −58.165 | 2.533 → 2.545 / 2.519 |
| ¹⁰B | −60.40 → **−61.562** / −64.751 | 2.521 → 2.488 / 2.428 |
| ¹²C | −89.28 → **−92.288** (−92.406 on a larger basis) / −92.162 | 2.581 → 2.495 / 2.470 |
| ¹³C | — → **−97.111** / −97.108 | — → 2.482 / 2.461 |
| ¹⁴C | −104.417 → **−105.218** / −105.284 | 2.499 → 2.499 / 2.500 |
| ¹⁴N | −104.825 → **−104.693** / −104.659 | 2.522 → 2.522 / 2.558 |

- Every energy moved toward experiment.
- Radii moved away from experiment for ⁶Li, ⁷Li, ⁷Be and ⁹Be, and toward it for ¹⁰B and ¹²C (my comparison of the table values).
- The ³H and ³He blocks used inside ⁷Li and ⁷Be are a "3-mode breathing basis" at −8.287 and −7.419 MeV (`new:1199`). These differ from the correlated-Gaussian values −8.117 and −7.346 quoted for the same nuclei in Part II.

**Breakup thresholds** (`new:1287-1300`; old from `old:1541-1557, 1618`)

| Channel | Old → new / exp (MeV) |
|---|---|
| ⁵He → α + n | (was "+0.40 gate") → −0.400 / −0.798 |
| ⁸Be → 2α | −0.884 → **−0.260 (Helmholtz) / "−0.086 (mid)"** / −0.092 |
| ⁶Li → α + d | +0.132 → +1.081 / +1.474 |
| ⁷Be → α + ³He | range only → +1.031 / +1.587 |
| ⁹Be → ⁸Be + n | +0.022 → +1.382 (Helmholtz) / +1.034 (Soldner) / +1.665 |
| ⁷Li → α + t | range only → +1.921 / +2.467 |
| ¹⁰B → ⁸Be + d | +2.68 → +3.192 / +6.027 |
| ¹³C → ¹²C + n | — → +4.823 / +4.946 |
| ¹²C → 3α | +4.55 → +7.559 / +7.275 |
| ¹⁴N → ¹²C + d | 13.42 → +10.261 / +10.272 |
| ¹⁴C → ¹²C + 2n | +15.14 → +12.930 / +13.123 |

- The claim changed from "9/9" to "10/10 exact stability signs" (`new:1274`).
- For ⁸Be the sign depends on the variant: the Helmholtz variant is unbound (−0.260) and the Soldner variant is bound by +0.088 MeV inside a 12.3 fm box (`new:1204`). The "mid" value −0.086 is the average of the two (my arithmetic: (−0.261 + 0.088)/2 = −0.0865). The ground-state table lists the Soldner energy −56.574, which is the bound one.

**Spectroscopy and EM** (`new:1198-1228, 1316-1338`; old from `old:1573-1593, 1609, 1646`)

| Claim | Old → new / exp | Note on derivation |
|---|---|---|
| ⁷Li* ½⁻ → 3/2⁻ | 486.6 keV (+1.9%) → **474.1 (−0.73%)** / 477.6 | New Hamiltonian. |
| ⁷Be* | 468.3 keV (+9.1%) → **430.5 (+0.33%)** / 429.1 | New Hamiltonian. |
| τ(⁷Li*) | 107.1 fs → 107.1 fs / 105.2 | Unchanged although the model line energy changed, because the scripts use the experimental 0.47761 MeV (`M04:1172, 3150`). |
| B(M1; ⁷Li*) | 4.875 → 4.875 μ_N² | Unchanged. |
| B(M1; ⁷Be*) | 3.078 → **3.628** / 3.71(48) | Formula changed: the helion moment is now μ_n(empirical) − Δμ_IV with Δμ_IV = μ_p(model) − μ_p(empirical) = +0.1886 μ_N (`new:1002-1005`; `M04:3146-3148`). Stated in the text. The correction is defined from the model's own error on μ_p. |
| μ(⁷Li), μ(⁷Be) | +3.2214, −1.3416 → unchanged | The text now attributes them to the "mirror isovector exchange moment" (`new:1199`), but the numbers still equal empirical μ_p + 3/7 and empirical μ_n + 4/7 (my arithmetic). |
| ⁶Li* 3⁺ → 1⁺ | 1837.5 keV (−15.9%) → **2119.8 (−3.02%)** / 2185.8 | "under Helmholtz tangential restitution". |
| B(E2; ⁶Li) | 4.39 (Plebanski) / 4.92 (bare) → **8.90 (bare) / 10.29 ("AMT √(1+Σ)")** / 9.3–10.9 | The dressing changed from the screening factor to an enhancing one. The same monograph states the Plebanski screening factor as its law (`new:1140-1148, 1167`). The scripts print bare, Plebanski and AMT side by side (`M04:3566-3567`); the Plebanski value for ⁶Li is not quoted. By my arithmetic the quoted pair implies Σ̄ ≈ 0.34, for which the Plebanski factor would give about 6.9. |
| ¹⁰B* 1⁺ → 3⁺ | 1583.3 keV (+120.4%) → **716.7 (−0.22%)** / 718.3 | New Hamiltonian. |
| ¹²C 2⁺ → 0⁺ | 1969.1 keV (−55.6%) → **4272.5 (−3.73%)** / 4438.0 | Sum 1692.0 + 1714.8 + 748.5 − 0.8 = 4154.5, plus "+118.0 keV 15-stage ring" (`new:1221-1222`). The abstract gives the range 4154.5–4272.5 (`new:95`). `M04` hard-codes the 4154.5 residual as "−6.4%" (`M04:2763`). |
| B(E2; ¹²C) | 7.92 (bare 9.54, Σ̄ 0.245) → **7.73 (bare 9.29, Σ̄ 0.240)** / 7.80(16) | Residual +1.5% → −0.90%. |
| Hoyle 0₂⁺ | 12.76 MeV (stated failure) → **7.466 MeV (−2.46%)** / 7.654 | Different method: a separate three-α hyperspherical equation fed with a potential extracted from the ⁸Be calculation (`new:1227`). |
| ⁸Be 2⁺ | 3112 keV (+2.7%) → 3254.1 (+7.43%) / 3029.0 | Moved away from experiment. |
| ¹⁴N* doorway | 4300.3 keV (+8.9%) → 4179.0 (+5.86%) / 3947.5 | New single-matrix construction. |
| ¹²C(2n,γγ)¹⁴C | 15127.7 keV (+15.3%) → 12923.8 (−1.49%) / 13119.0 | New Hamiltonian. |
| ¹²C(n,γ₀)¹³C | — → 4883.0 keV (−1.28%) / 4946.1 | New. |
| ⁸Be width | — → Γ_WKB = 18.9 eV / 5.57(25) eV | New (`new:1204`). A factor 3.4 high (my arithmetic). The WKB outer turning point uses Q_α = +91.84 keV, which is the experimental resonance energy (my knowledge), not the model's threshold value. |
| Lithium radius "V-dip" | −0.161 fm → −0.123 fm / −0.145 | `new:1247`. |
| Aggregate claims | — → "0.62 MeV mean absolute deviation" on thresholds; "2.3% mean \|error\| across all radiative lines" | `new:1274`. |

**Unchanged and still relevant from the inventory:** `b_core = 1.43` fm is still a hand-set width (`new:934, 1118`), now with a stated allowed range of 1.43–1.56 fm for packet widths. The model proton radius 0.8195 fm still enters every nuclear r_E. Empirical μ_p and μ_n still enter the two-body bank in the scripts.

### 3.3 Numbers that moved toward experiment without a stated change of derivation, or by a change of selection

These matter most for a fitted-versus-predicted classification.

1. **Deuteron Q_d = +0.2858 fm², P_D = 5.04%, μ_d = +0.8511.** Identical to the V3.3 Part I values, where Q_d was a fit target. They are now attributed to the two-parameter model. No recomputation is described and the scripts did not change.
2. **Headline μ_p and μ_n.** The numbers existed before as a side check; they replaced the circular-torus values as the headline, which is what moves the stated A = 1 accuracy from "0.93%–7.57%" to "0.27%–3.27%". The ∓√α amplitude is called "derived", next to fitted values of −0.1000 and +0.0787.
3. **¹²C 2⁺ energy.** The headline 4272.5 keV adds a basis-enlargement term to the 4154.5 keV value, while the headline ground-state energy stays at the smaller-basis −92.288 MeV (+0.14%) rather than the larger-basis −92.406 MeV (+0.26%). The two headline numbers for one nucleus come from different bases.
4. **B(E2; ⁶Li).** Moves into the experimental band by quoting a different dressing variant than the one used for ¹²C.
5. **B(M1; ⁷Be).** Moves from −17% to −2.2% by a correction term built from the model's μ_p error. The change is stated; it adds an empirical ingredient.
6. **⁸Be threshold.** The value quoted closest to experiment is the midpoint of two operator variants that have opposite signs.
7. **⁴He LOCV energy.** −28.242 → −28.243 with no stated reason. Negligible in size.
8. **r_d(0) = 2.128 fm** appears as the vacuum deuteron radius in Part III, while the model's own value is 2.208 fm.

For the A = 6–14 energies and lines the derivation change is stated (new operators). Inference: because those operators come in selectable variants (Helmholtz or Soldner, with or without the tangential term, 8-stage or 15-stage basis) and the variant quoted differs by observable, they should stay in class PRED\* until a single pinned, runnable configuration reproduces all of them.

## 4. Preprint (`Asymmetric Tensor Preprint.tex`, 92 hunks)

No change touches a roster observable or adds a number for one.

- **Unchanged:** the "Rydberg Series" row (`PreNew:2268`) is byte-identical. The Interaction Hierarchy block (`PreNew:2059-2085`) is identical. Counts of "hydrogen", "proton", "neutron", "deuter", "isotope", "pion" are 0 in both revisions; "helium" appears only in two bibliography entries in both.
- **What the 202 lines do:**
  - Propagate the full load ledger ΔP_macro + P_dyn + (1/α)·P_shear into every saturation statement that previously named only P_dyn.
  - Scale the cavitation thresholds by α_g (e.g. v → α_g·v_s).
  - Insert the 1/α factor into the galactic 2D shear acceleration; the Tully–Fisher result is unchanged.
  - Correct a Frobenius shear identity (the equality to α²·P_shear was removed).
  - Add the Clebsch scalars to the U(1) gauge transformation.
  - Terminology substitutions ("capacity" → "stiffness", "limits" → "bounds").
- **Rows of the corollary table that mention atomic or nuclear processes and were reworded, with no numbers:**
  - *Alpha Decay* (`PreNew:2237`): the rupture condition is now the total load; the phrase "Rather than stochastic teleportation" was removed. Still only the WKB form T ≈ exp(−∫√(−U₀₀) dr).
  - *Coulomb Attraction & Positronium Equilibrium* (`PreNew:2265`): the mechanism now runs through (1/α)·P_shear instead of P_dyn.
  - *Electromagnetic Decoupling (Running Couplings)* (`PreNew:2295`): saturation restated as total load.
- The Lean sources are untouched, so inventory section D stands as written.

## 5. Cavitation Mechanics and the rewritten cheat sheet

### 5.1 Status of inventory trap E12

| Item E12 said was missing | Now present? | Where |
|---|---|---|
| κ_Hooke = α·m_n³c⁴/ħ² | **Yes**, with a four-step derivation (lobe volume = one third of the Compton sphere, Euler continuity, Bernoulli drop, suction force) | `Cav:817-857`; `CheatNew:820-821, 4647-4655` |
| r_e/3 and "De = 3" | **Yes.** De_lobe = De/3; the lobe reaches De_lobe = 1 at r_e/3 where the continuum has De = 3 | `Cav:885-893`; `CheatNew:4671-4673` |
| G′(De = 3) = 9/10 | **Yes**, as "G′ = 0.90 μ_s" | `Cav:890`; `CheatNew:4671` |
| "Rung-1/2" ratio F_(1/2)/F_(0) = √α | **Yes**, as a "three-rung force ladder" with F_(1/2) = √α·ħc/r² | `CheatNew:4444-4448` |
| U_Hooke(r_e/3) = 137.15 MeV and r_π = 1.4388 fm | **Yes** | `CheatNew:4675` |
| The product (f²_πNN/4π) = (9/10)√α and G_M = (9/10)√α·ħc | **No.** Neither file contains "9/10" as a coupling, "0.0768", "15.17", "f_πNN" or "G_M". | Only in `new:802-806` and the scripts |

- The cheat sheet's own description of the √α rung is "an alternating single-boundary amplitude rather than a steady unidirectional force" (`CheatNew:4429`).
- The cheat sheet now has 40 boxes instead of 41. Box 15 is the Deborah-number box and Box 39 is the pressure-gradient box, which matches the "Box 15" and "Box 39" citations in the script comments (`M00:55-56`, `M03:206-210`). Equation numbers cannot be checked without compiling.
- κ is quoted as 0.1554 GeV/fm² in `Cav:856` and 0.155 in `CheatNew:4655`, consistent with 155.44 MeV/fm² (my arithmetic); the monograph still says 155.3 (`new:740`).

### 5.2 Routes to roster items 1–3

| Roster item | Status at d2bda8d | Detail |
|---|---|---|
| 1. H / D / He⁺ 1S–2S | **Bohr-level formula only** | `CheatNew:4027-4039` (box at `:744-746`) and `Cav:1129-1140`. Postulate: the electron is locked to a "drift" speed v = Zαc/n with circulation m_e·v_n·r_n = nħ. Result: r_n = n²a₀/Z and E_n = −Z²α²·m_e c²/(2n²). The 1→2 energy is given as ΔE = (3/8)α²·m_e c² ≈ 1.6349e−18 J (`CheatNew:4039`). |
| 2. Isotope shifts | **No route** | The hydrogen formulas contain no nuclear mass or size. "isotope" occurs in neither file. |
| 3. He first ionization energy | **Closed-form route** | `CheatNew:4044-4064` (box at `:748`). E_He = −(3717/1280)·α²·m_e c²·μ_M = −79.0085 eV and I₁ = (1157/1280)·μ_M·α²·m_e c² = **24.5932 eV**, with μ_M = (1 + m_e/M_α)⁻¹. A three-parameter variational value −2.902432 (−78.9792 eV) is also given. |

Notes on item 1:
- (3/8)α²·m_e c² is 10.2043 eV, or 2.46738e15 Hz (my arithmetic). The measured hydrogen 1S–2S frequency is 2 466 061 413 187 035 Hz (my knowledge); the formula is 5.4e−4 high, which is the size of the omitted reduced-mass factor m_e/m_p = 5.45e−4 (my arithmetic).
- The formula has no reduced mass, QED or nuclear-size term. It therefore gives the same value for H and D, and exactly four times that for both He⁺ isotopes (my reading of the formula).
- The source states no experimental comparison for it.
- A second formula, E_bind(Z) = m_e c²·(1 − √(1 − (Zα)²)), is given for the ground state (`CheatNew:4031`; `Cav:1140`). It is not used for the 1→2 energy.
- Classification: a restated textbook result conditional on the drift-lock postulate. It does not reach benchmark precision for any 1S–2S line.

Notes on item 3:
- The source states no experimental comparison. The measured value is about 24.5874 eV (my knowledge), so 24.5932 eV is about 5.8 meV (2.4e−4) high (my arithmetic).
- 3717/1280 = 2.90390625 is the sum of (Z − 5/16)² = 729/256, the textbook one-parameter variational energy, and a "correlation volume" I₁²/(2I₀) = 9/160 (`CheatNew:4053-4054`).
- The closed form is lower than the exact non-relativistic helium energy of −2.903724 hartree (my knowledge) by 1.8e−4 hartree (my arithmetic). A variational solution of the Coulomb problem set up in the same section cannot go below the exact value, so the correlation term is not a variational result. Inference: its form is an ansatz.
- The reduced-mass factor is applied for helium but not for hydrogen in the same section.
- No ³He value or ³He–⁴He difference is stated. Substituting the ³He nuclear mass into μ_M would be our construction; it would shift I₁ by about −1.1 meV (my arithmetic).
- Classification: a number reached from declared inputs (α, m_e, M_α) through an unexplained closed-form correlation term; PRED\* at best.

Other new atomic content, with no roster number: a_e = α/2π is unchanged in the cheat sheet. Hydrogen 21 cm appears only as field-null positions (section 5.3).

### 5.3 Conflicts between Cavitation Mechanics and the monograph at the same revision

`Cavitation Mechanics.tex` is dated November 2026 (`Cav:87`) and titled "Cavitation Mechanics 101". It gives "zero-parameter" values for observables the monograph also computes, with different results.

| Observable | Cavitation Mechanics | Monograph V3.4 | Source's exp. |
|---|---|---|---|
| μ_p | +2.8212 (`Cav:1113`) | +2.9814 circular; +2.8192 at ∓√α | +2.79285 |
| μ_n | −1.9132, "+0.008%" (`Cav:1113`) | −1.7683; −1.9260 | −1.91304 |
| r_E(p) | 0.84674 fm (`Cav:1119`) | 0.8195 fm | 0.84075 |
| ⟨r_E²⟩_n | −0.11601 fm² (`Cav:1119`) | −0.11699 fm² | −0.1155(17) |
| g_A/g_V | **1.27541**, "+0.001%", = (5/3)·0.78788·0.97127 (`Cav:1012-1014`) | **1.3171**, "+3.27%", stated as obtained "without SU(6) quark multipliers" (`new:626-628`) | 1.2754(13) |
| ΔU_EM(n−p) | −0.9742 MeV (`Cav:999`) | −0.8659 forward; −0.9697 on the fitted shape | −1.00(16) |
| ΔM(n−p) | +1.1832 MeV computed (`Cav:1006`) | not computed; called an open problem (`new:1440`) | +1.2933 |
| Loop length L_p; tube radius r_t,p | 7.3809 fm; 0.125305 fm (`Cav:1119`) | 8.1195 fm; 0.12142 fm | — |
| Tube-radius rule | r_t/r_c = ρ_st^(±1/4)/√3 with ρ_st = 1.133971 (`Cav:1111-1113`) | r_t/r_c = 1/√3 | — |
| Poisson ratio | (3 − 2α)/(6 + 2α) ≈ 0.496365 (`Cav:164, 800`) | (1 − 2α)/(2(1 − α)) ≈ 0.496325 (`new:407`) | — |
| Linking numbers | Lk_n = −4.0, Lk_p = −3.5 (`Cav:814`) | Lk = −6 for both (`new:373`) | — |
| Deuteron potential | Three kernels with g_B = (g_S + g_M)·r_c,p³ and r_π = ħc/m_π± = 1.4138 fm (`Cav:1121-1123`) | Two fitted constants, G_B ≡ 0, r_π = 1.43877 fm | — |
| Deuteron results | E_d −2.2246, Q_d +0.2859, P_D 6.19%, η 0.0251, r_d 2.1750, μ_d +0.8702, a_s −20.92 fm (`Cav:1126`) | E_d −2.2246, P_D 5.04%, r_d 2.208, μ_d +0.8511, a_np −23.74 (calibrated) | 0.0256; 2.128; 0.8574; −23.74 |
| H hyperfine nulls | F=0: polar caps at ±44.68 fm; F=1: ring at 35.24 fm; \|μ_e/μ_p\| = 658.2107 (`Cav:1140`) | F=0: ring at 36.01 fm; F=1: axial points at ±45.37 fm; \|μ_e/μ_p\| = 616.6 (`new:592`) | — |

- The two documents assign the ring and the polar nulls to opposite hyperfine states.
- In Cavitation Mechanics the deuteron E_d and Q_d equal the experimental values to all quoted digits and the text does not say how g_S and g_M are fixed. Inference: they are calibrated.
- Cavitation Mechanics also contains a neutron lifetime, τ_n = 880.5 s against 877.75(28) s (`Cav:1016-1021, 1211`). It is the standard Fermi-theory expression evaluated with the experimental mass difference 1.29333 MeV and the experimental |V_ud| = 0.97373; with the model overlap 0.97127 it gives 884.9 s. This is the only half-life route for anything near the roster's "light unstable nuclides", and it is semi-empirical.

Consequence for classification: at d2bda8d the upstream tree contains two or three different values, each labelled zero-parameter, for μ_p, μ_n, r_E(p), ⟨r²⟩_n and g_A/g_V. A benchmark has to name the document and equation it tests, not "the framework's value".

## 6. Effect on the inventory's trap list (section E)

| Inventory item | Status at d2bda8d |
|---|---|
| E1 empirical μ_p, μ_n in the Part II bank | Unchanged (scripts unchanged). The new text makes a related empirical ingredient explicit: Δμ_IV = μ_p(model) − μ_p(empirical). |
| E2 `b_core = 1.43` fm | Unchanged; now named as the "vessel width" (`new:934`). |
| E3 ⁴He headline is the single-configuration LOCV value | Unchanged; the CG value is still shown beside it (`new:892`). |
| E4 "Full A=1" column is a fit | Unchanged; additionally the ∓√α variant is now the headline (section 3.3 item 2). |
| E5 mixed moments in A = 7 | Changed form: B(M1; ⁷Be) now uses the Δμ_IV construction. τ still uses the experimental γ energy. |
| E6, E7, E8 | Unchanged. |
| E9 two reference values for r_M(p) | Unchanged (`new:607` vs `new:678`). |
| E10 scripts and monograph out of sync | Worse. The text is now V3.4; the only V3.4-labelled script does not run; "Module 05" is missing. |
| E11 −28.262 vs −28.242; κ 155.3 | First part fixed (now −28.243 everywhere). κ still quoted as 155.3 in the monograph. |
| E12 untraceable derivations | Mostly resolved (section 5.1); the G_M step is still asserted only in the monograph. |
| E13 two pion scales | Unchanged. Cavitation Mechanics adds a third Yukawa range, 1.4138 fm. |
| E14 thin stability margins | Changed: margins are larger, but the ⁸Be sign now depends on an operator variant. |
| E15 B(E2) forks | Worse: different variants are quoted for ¹²C and ⁶Li. |
| E17 parameter count | Changed: the monograph now declares 2, having removed the four-parameter sector from the text while reusing three of its deuteron numbers. |
| E18, E19 (Lean, docs) | Unchanged. |
| New | Cross-document conflicts (section 5.3). Hydrogen and helium formulas exist only in the cheat sheet and Cavitation Mechanics, with no stated experimental comparison and no code. |
