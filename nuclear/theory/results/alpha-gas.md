# Machine #2 `alpha-gas-0plus`: results

Dilute nα 0⁺ ("Hoyle-analogue") states for n = 2–7 from the theory's own 2α potential.
Preregistration: [alpha-gas-prereg.md](alpha-gas-prereg.md), commit **990ec1a**, frozen
before any n ≥ 4 run or lookup. Spec: [machines.md, machine #2](../machines.md). Code:
[`alpha_gas_vbo.py`](../machines/alpha_gas_vbo.py) (V_BO table),
[`alpha_gas.py`](../machines/alpha_gas.py) (solver; sha256 `ecba3459…` unchanged since the
prereg), [`alpha_gas_collect.py`](../machines/alpha_gas_collect.py) (selection, error model,
JSON). Raw runs: [`alpha-gas-work/`](alpha-gas-work/).

## Bottom line

1. **¹²C Hoyle (calibration, no free parameter): +0.372 MeV above the 3α threshold vs
   +0.379 measured.** With the AME threshold, E_x = 7.646 MeV vs 7.654. That is closer
   than NG's own 7.466. The anchor-convention sensitivity is ±0.19 MeV, so the 7 keV agreement
   is partly luck.
2. **NG's 7.466 MeV is not a property of his potential.** We reproduce it exactly
   (−84.8219 MeV → 7.4661 MeV). Four recipe choices move it by 0.5–1.3 MeV each: the 12.5 fm
   box, a non-symmetric K = 2 channel weighted ×3, a curve shifted 0.464 MeV/pair deeper
   than the V_BO the text states, and a literal ground energy. In a large box the as-coded
   potential has no state at NG's energy (table below).
3. **Held out (n = 4–7): the theory's V_BO, used pairwise, fails the n-trend.**
   - ¹⁶O: the lowest quasi-bound 4α 0⁺ lies at +0.25 ± 0.36 MeV, against +0.66 for the
     15.097 MeV 0⁺₆ candidate. That is "consistent" under the prereg tolerance, not a hit.
   - ²⁰Ne, ²⁴Mg, ²⁸Si: the gas state sinks below the nα threshold (−0.02, −0.40,
     −0.85 MeV). The candidates and conventional α-boson models instead rise to +2 to +5 MeV.
   - Cause: the attraction is pairwise only and grows as n(n−1)/2, with no 3α repulsion
     ([A27](../assumptions.md#a27), A-AG-3). The preregistered selection rule does no better
     (§4).
4. **⁸Be: +249 keV (Γ = 12.5 keV) vs +91.84 keV (Γ = 5.57 eV).** This matches NG's own
   statement that the static "Helmholtz" ⁸Be is unbound by 0.26 MeV (L1204).

## 1. V_BO(R), recomputed (A-AG-1, A-AG-2)

**Run.** `alpha_gas_vbo.py` imports the pinned Module 04 file **unmodified**, as a library
(sha256 `7ab92882…`, upstream `d2bda8d`). It evaluates the per-point body of
`run_section20_covariant_closure` (M04 L3122–3171): J = 0-projected 2α "dumbbell" energy with
the covariant IE kernel, plus the box and Gordon terms, minus 2E_α. The mesh is 591 points,
0.5–30 fm, step 0.05 fm. Host `tosh` (i7-7700K, Python 3.12.16, NumPy 2.5.5),
2026-12-07T03:45Z, 309 s. E_α = −28.24325 MeV.

**Checks.**
- The 15 upstream mesh points match an independent 15-point run to all printed digits.
- J = 0 β quadrature, 16+16 vs 32+32 nodes: < 2 keV for R ≤ 12.42 fm, but up to 0.11 MeV
  beyond 16 fm.
- Beyond ~13 fm the kernel energy is not 1/R. It bumps up to +6.55 MeV at 19 fm and then
  decays, because the kernel's Coulomb is a sum-of-Gaussians fit (`VCoul_erf`).

**Which curve NG states vs which he uses.**

| R (fm) | NG L1204 states | e(R) − c, c = e(12.42) − 4αħc/12.42 = 5.0964 ("text") | e(R) − e(12.42) (M04 as coded, "ng15") |
|---:|---:|---:|---:|
| 1.50 | +9.14 | +9.140 | +8.676 |
| 4.20 | −2.405 (called the minimum) | −2.409 (true minimum −2.573 at 3.90) | −2.873 |
| 6.0 | 0 | −0.061 | −0.525 |
| 10.50 | +0.486 (crest) | +0.482 (crest at 10.7) | +0.018 |
| > 12.42 | Coulomb tail implied | bare 4αħc/R | **0** |

So the text's V_BO is the kernel curve **joined to bare Coulomb at 12.42 fm**. M04's Hoyle
solve (L3172) instead subtracts e(12.42), which still contains 0.464 MeV of Coulomb. Its
potential is therefore 0.464 MeV deeper per pair at every R, with no Coulomb tail.
We use "text" (preregistered); "ng15" is a reported variant.

**For reuse (block-bond v2 etc.):** [`cards/data/derived/alpha-gas-vbo-curve.json`](../../cards/data/derived/alpha-gas-vbo-curve.json).
- **Format:** `rows` = `[R_fm, V_MeV, e_raw_MeV]`, with V = e_raw − c and c = 5.09642 MeV.
- **Validity:**
  - 0.5 ≤ R ≤ 12.42 fm: use V.
  - R > 12.42 fm: use 4αħc/R = 5.7598/R MeV. The raw values there are kept for audit only;
    they are not physics.
  - R < 0.5 fm: not computed. We hold V(0.5) = +9.77 MeV constant. Note that the core is
    **soft**: the maximum is +10.1 MeV at 1.0 fm.
- **Interpolation:** linear on 0.05 fm is adequate.
- **Build:** the file has no `machine` key, so `build.py` skips it ("skip … 'machine'").

## 2. NG's Hoyle number, decomposed (n = 3, M04 recipe)

Our replica (`ng_replica`, same FD grid and channels) reproduces his E(0⁺₂) = −84.8219 MeV
and 7.4661 MeV. In the same box, his own model's lowest 0⁺ lies only 1.699 MeV below the 3α
threshold. The *internal* excitation is therefore 1.607 MeV. The 7.466 comes from the literal
−92.288 MeV ground energy (M04 L3203), which belongs to a different calculation.

| Potential | Box | Channel weights | lowest, 2nd eigenvalue (MeV vs 3α) | "Ex" with −92.288 |
|---|---:|---|---|---:|
| ng15 | 12.5 | ×3 all K (as coded) | −1.699, **−0.092** | **7.466** |
| ng15 | 40 | ×3 all K | −1.708, −0.634 | 6.925 |
| ng15 | 12.5 | symmetric f_k f_k′ | −0.805, +1.038 | 8.596 |
| ng15 | 40 | symmetric f_k f_k′ | −0.828, −0.026 | 7.532 |
| text | 12.5 | ×3 all K | −0.482, +1.186 | 8.744 |

The ×3 recipe keeps a K = 2 channel. No L = 0 state of three identical bosons lives there:
f₂² = 0, which our Monte Carlo confirms. That channel adds about 0.9 MeV of spurious
binding. In the 40 fm box the second state is a discretized-continuum level, not a
resonance. With the correct weights and a large box, the as-coded potential gives one bound
3α state (−0.88 MeV at K ≤ 12) plus a near-threshold extended state (−0.056 MeV, rms ρ 22 fm).
Neither is a sub-barrier resonance, because there is no Coulomb tail.

## 3. Method as run (prereg §2)

- **Equations.** PHEM coupled hyperradial equations for n point α bosons. Channels K ≤ 0, 6,
  12, 20. The f_k² were checked by Monte Carlo (n = 3, 4, 5, 7; ≤ 0.01).
- **Radial solve.** Sine DVR with h = 0.15 fm. Resonances come from a CAP (Riss–Meyer
  stationary point over 18 η), cross-checked by box stabilization at 40/50/60 fm.
- **Batch.** Host `tosh`, 2026-12-07 04:15–05:33Z, 78 min wall, five n in parallel. The cost
  is almost all dense complex diagonalization at K ≤ 20. A real solve takes seconds.
- **Calibration-stage bug, found and fixed before the prereg.** The DVR kinetic matrix was
  doubled. The replica disagreed with the DVR, and a particle-in-a-box test confirmed the
  factor. The fix predates the prereg hash, and the buggy draft is in 3ca3dc8.

## 4. Results

Energies are in MeV relative to the nα threshold (E_thr). σ is the preregistered
√(Δ₁₂C² + σ_K² + σ_conv²), with Δ₁₂C = −0.0076 MeV.

**Lowest quasi-bound 0⁺ (deviation D1; this is what goes on the cards):**

| Nucleus | E_thr, K≤0 / 6 / 12 / 20 | σ_K | σ_conv | σ | Γ | α-centre rms (fm) | size ⊕ r_E(α) (fm) | E_x (AME thr) |
|---|---|---:|---:|---:|---|---:|---:|---:|
| ⁸Be (n=2) | +0.249 (s-wave, exact in 1D) | — | — | — | 12.5 keV | — | — | 0.249 |
| ¹²C | 0.913 / 0.442 / 0.380 / **0.372** | 0.008 | 0.186 | 0.187 | ≈ 20 eV (CAP, unvalidated) | 3.87 | 4.23 | **7.646** |
| ¹⁶O | 1.581 / 0.601 / 0.281 / **0.252** | 0.029 | 0.363 | 0.364 | < 1 eV | 3.88 | 4.23 | 14.689 |
| ²⁰Ne | 2.279 / 0.784 / 0.042 / **−0.020** | 0.062 | 0.573 | 0.577 | bound in model | 3.90 | 4.25 | 19.147 |
| ²⁴Mg | 3.016 / 0.969 / −0.292 / **−0.397** | 0.105 | 0.813 | 0.820 | bound in model | 3.94 | 4.28 | 28.086 |
| ²⁸Si | 3.797 / 1.144 / −0.683 / **−0.845** | 0.162 | 1.077 | 1.089 | bound in model | 3.97 | 4.32 | 37.622 |

- **Grid check (h = 0.10 vs 0.15 fm, K ≤ 12):** ¹²C 0.37999 vs 0.37999; ²⁸Si −0.68321
  vs −0.68321.
- **K convergence:** the last step (K 12 → 20) moves ≤ 0.16 MeV and is shrinking, so the
  lowest state is converged under the prereg's 0.10 MeV flag for n ≤ 5 and marginal for
  n = 6, 7.
- **Size:** it barely grows with n (3.9 fm α-centre rms). These are **not dilute** in the
  Yamada–Schuck sense, whose radii rise to 5.2 fm.

**Preregistered rule, applied literally (largest inner rms below the K = 0 barrier):**

| Nucleus | E_thr | Γ | σ | Converged? |
|---|---:|---:|---:|---|
| ¹²C | 0.372 | — | 0.187 | yes (same state as D1) |
| ¹⁶O | 1.364 | 0.78 MeV | 0.555 | **no**: σ_K = 0.47, and the rule picks different states at different K |
| ²⁰Ne | 2.549 | 1.92 MeV | 0.808 | **no**: σ_K = 0.47 |
| ²⁴Mg | 2.594 | 1.66 MeV | 1.942 | **no**: σ_K = 1.67 |
| ²⁸Si | 2.139 | 1.07 MeV | 4.161 | **no**: σ_K = 3.48; h = 0.10 gives 3.04 vs 5.62 at K ≤ 12 |

For n ≥ 4 these picks are broad CAP pseudo-resonances: discretized higher-K continuum with
c-norm inner fraction > 0.5. The prereg rule had no width cut. That is why D1 exists (§6).

**Other narrow states** (the 1-node "breathing" excitation of the D1 state, Γ < 0.15 MeV):

| Nucleus | E_thr | Γ |
|---|---:|---:|
| ²⁰Ne | +1.703 | 31 keV |
| ²⁴Mg | +1.736 | 122 keV |
| ²⁸Si | +1.555 | 8.5 keV |

Also listed in [collect.out](alpha-gas-work/collect.out) (post hoc, not scored).

**As-coded potential (ng15, K ≤ 12), lowest states:**

| Nucleus | E_thr |
|---|---:|
| ¹²C | −0.88 |
| ¹⁶O | −2.13 |
| ²⁰Ne | −3.81 |
| ²⁴Mg | −5.88 |
| ²⁸Si | −8.30 |

Everything is overbound and nothing is gas-like; ⁸Be is bound by 177 keV.

## 5. Comparison with measurement and conventional models

Measured E_thr = E_x − S_nα, using AME2020 thresholds (prereg §1).

| Nucleus | Measured candidate (E_x → E_thr) | Status | D1 pred. | Prereg-rule pred. | Conventional (verified) |
|---|---|---|---|---|---|
| ⁸Be | g.s. 0⁺, E_R = +91.84 keV, Γ = 5.57(25) eV (ENSDF, Tilley 2004) | established | +249 keV, Γ 12.5 keV | same | Yamada–Schuck 2α potential is **fitted** to 92 keV |
| ¹²C | 0⁺₂ 7.6541 MeV → **+0.379**, Γ 9.3(9) eV (ENSDF, Kelley 2017) | established | **+0.372** (cal.) | same | Lattice EFT: −85(3) MeV total vs −84.51 exp (Epelbaum+, PRL 106, 192501 (2011)). Yamada–Schuck point-α Hill–Wheeler: −0.01 (PRC 69, 024309 (2004), Table V) |
| ¹⁶O | 0⁺₆ 15.097(5) MeV → **+0.660**, Γ 166(30) keV (ENSDF, Tilley et al. evaluation, cut-off 1992) | **disputed as condensate.** Funaki+ 4α OCM puts their condensate 0⁺₆ "about 2 MeV above" threshold, R ≈ 5 fm (PRL 101, 082502 (2008)). Barbui+ see a 4α structure near 15.2 MeV (PRC 98, 044601 (2018)). Bishop+ find no evidence that the 15.1 decays via the Hoyle state (PRC 100, 034320 (2019)) | +0.252 ± 0.364: Δ = −0.41, **consistent** | +1.364 ± 0.555 (unconverged): Δ = +0.70, **consistent** | Yamada–Schuck +0.11 (rms 3.90 fm). Funaki OCM ≈ +2 |
| ²⁰Ne | 23.6 → **+4.43** (primary, first named); 21.8 → +2.63; 21.2 → +2.03 (Adachi+, PLB 819, 136411 (2021)). Not in the ENSDF evaluation (1998 cut-off) | **tentative** candidates (coincidence with ¹⁶O condensate candidate) | −0.020 ± 0.577: **miss** (all three) | +2.55 ± 0.81: **miss** vs primary (Δ = −1.89); would hit 21.2/21.8 | Yamada–Schuck +1.11 (rms 4.20) |
| ²⁴Mg | 33.3 → **+4.82** (Fujikawa+, PLB 2023, 138384, ¹²C+¹²C → ¹²C(0⁺₂)+¹²C); ~34 MeV peak in 4α events (Barbui+ 2018) | **tentative**. Bishop+ 2019 saw no new states up to ²⁴Mg | −0.397 ± 0.820: **miss** | +2.59 ± 1.94 (unconverged): Δ = −2.22, **consistent** | Yamada–Schuck +3.13 (rms 4.69) |
| ²⁸Si | none found (arXiv and OpenAlex search, 2026-12-07) | no candidate | −0.845 ± 1.089 | +2.14 ± 4.16 | Yamada–Schuck +5.58 (rms 5.24) |

**Scores (prereg §4).**
- **Prereg-literal:** ¹⁶O consistent (unconverged), ²⁰Ne miss, ²⁴Mg consistent (σ ≈ 2 MeV,
  unconverged), ²⁸Si unscorable.
- **D1:** ¹⁶O consistent, ²⁰Ne miss, ²⁴Mg miss.
- **Hits:** none, under either rule.

Unverified and so not cited: THSR numbers for n ≥ 4, AMD/FMD 0⁺ energies, and the lattice
¹⁶O condensate-state energy. The ¹⁶O lattice paper (PRL 112, 102501 (2014)) is cited only
for structure.

**Where a confident prediction would matter.** The disputed ¹⁶O 0⁺₆ and the tentative
²⁰Ne/²⁴Mg candidates. Here the theory's pairwise V_BO says ¹⁶O sits closer to threshold than
OCM (+0.25 vs ≈ +2) and near Yamada–Schuck (+0.11). For n ≥ 5 its states lie *below*
threshold, opposite in sign to every candidate and model. That is a sharp, falsifiable
statement, and the tentative data already disfavour it.

## 6. Deviations from the prereg

- **D1 (selection rule).** The card value is the lowest quasi-bound 0⁺ state, not the
  preregistered largest-rms state.
  - **Why:** the prereg rule had no width cut. For n ≥ 4 it selects broad (Γ ≈ 0.8–1.9 MeV)
    continuum pseudo-states that are K- and grid-unconverged.
  - **What is kept:** both are reported and scored, and the derived JSON keeps the prereg
    values per card (`prereg_rule_*`).
  - **Why this choice:** in a point-α model with a shallow local V_BO there is no compact
    Pauli ground state, so the lowest 0⁺ *is* the all-α-in-one-orbit state. This matches the
    Yamada–Schuck GP/Hill–Wheeler identification.
  - **Cost:** chosen after seeing n ≥ 4 output. D1 scores no better than the prereg rule.
- **Measured E_thr for ¹²C.** The prereg wrote 0.3795 (7.6542). ENSDF gives 7.6541 → 0.3794.
  Negligible.
- No code change after the prereg (solver hash unchanged). `alpha_gas_collect.py` was written
  after the prereg; it only post-processes.

## 7. Assumptions (A-AG-n; theory-wide ones in [assumptions.md](../assumptions.md))

| Id | Going with | Alternatives | Rework impact |
|---|---|---|---|
| A-AG-1 | V_BO = M04's own kernel, imported unmodified; we change only the mesh | Reimplement the Slater/GCM engine (~1000 lines) | None if the kernel is what NG means. A reimplementation would add our errors, not test his |
| A-AG-2 | "text" anchor: join to bare Coulomb at 12.42 fm (reproduces L1204) | "ng15" as coded; anchor at 10.5 fm | ng15 lowers the lowest state by 1.3–7.6 MeV (n = 3–7, K ≤ 12). Anchor choice: σ_conv = 0.19–1.08 MeV. **Second most important.** Q for Binyamin: which curve is V_BO? |
| A-AG-3 | Point α bosons; pairwise V_BO only; no 3α/4α terms, no spectator dressing (extends A27) | NG's spectator-dressed V_αα(R; Σ_spec) and 3B/4B inclusion–exclusion (NG L958–962, L1110); a Yamada–Schuck-style 3α repulsion | **Most important.** It drives the n ≥ 5 collapse below threshold. A repulsive 3α term of Yamada–Schuck size (+0.1 to +0.8 MeV for n = 3–7, their Table II) would push these states up toward the candidates. Rework: add a 3-body hyperradial term; minutes |
| A-AG-4 | PHEM: s-wave pair correlations, l = 0 potential harmonics, K ≤ 20 | Full symmetric HH with l > 0 pairs; correlated Gaussians/SVM | K tail ≤ 0.16 MeV for the D1 state. Missing l > 0 pair components would most likely lower energies further (variational direction unknown for PHEM) |
| A-AG-5 | Selection rule as preregistered, plus D1 | Width-cut rule; node-count rule (NG's "index 1") | §4–§6 |
| A-AG-6 | M_α = 2M_p + 2M_n + E_α(theory) | Measured M_α | ~0.01% in ħ²/2M; negligible |
| A-AG-7 | E_x uses the measured AME nα threshold, because the model has no bound compact ground state (n = 3, 4) and, for n ≥ 5, its lowest state *is* the gas state | NG's literal −92.288 for ¹²C (gives 7.930); machine #1 ground energies | Only the E_x file depends on it. The threshold-relative file is purely derived |
| A-AG-8 | V(R < 0.5 fm) = V(0.5); the core is soft (~10 MeV) | A hard core | Small for dilute states. Relevant to the overbinding at large n |

## 8. Outputs

- [`cards/data/derived/alpha-gas-0plus.json`](../../cards/data/derived/alpha-gas-0plus.json):
  `alpha_condensate_0plus_energy[above_nalpha_threshold]`, keV, label `derived`, zero fitted
  parameters.
  - Cards: nuc-4-4 (⁸Be, calibration), nuc-6-6 (calibration), nuc-8-8 … nuc-14-14
    (held-out).
  - Extras per card: width, radii, σ parts, prereg-rule values.
- [`cards/data/derived/alpha-gas-0plus-ex.json`](../../cards/data/derived/alpha-gas-0plus-ex.json):
  `alpha_condensate_0plus_energy[excitation]`. Same values plus the AME threshold (A-AG-7).
- [`cards/data/derived/alpha-gas-vbo-curve.json`](../../cards/data/derived/alpha-gas-vbo-curve.json):
  the V_BO curve (§1).

**Reproduce:**

```sh
python3 alpha_gas_vbo.py --m04 "<repo>/repos/asymmetric-tensor/Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py" --out vbo_dense.json --rmin 0.5 --rmax 30 --dr 0.05  # tosh, 5 min
bash alpha-gas-work/runall.sh            # tosh, 78 min (main + variants)
python3 -B nuclear/theory/machines/alpha_gas_collect.py   # local, stdlib
```
