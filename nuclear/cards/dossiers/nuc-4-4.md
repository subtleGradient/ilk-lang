# nuc-4-4 — beryllium-8 ground state (⁸Be, the two-α resonance)

Draw 7 of [seed 20261223](../samples/draws-20261223.csv) · stratum **`expensive`** · subclass `cluster_state` · p(draw) ≈ 3.6e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, as an unbound resonance 92 keV above two α particles. It lives 82 attoseconds. Because ⁸Be falls apart, stars must make carbon through the three-α process via the Hoyle state ([nuc-6-6-L2](nuc-6-6-L2.md)). Its excited states also hosted the X17 anomaly claim (2016), which MEG II did not confirm (2025).**

## Observed?

Cockcroft & Walton, 1932, Cavendish: p + ⁷Li gave α particles, suggesting "the lithium isotope of mass 7 occasionally captures a proton and the resulting nucleus of mass 8 breaks into" two α (NSR 1932Co02), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/4/8.pdf).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 81.9(3.7) as | NUBASE2020 |
| Γ | 🍌 5.57(25) eV | ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=8be) |
| Q_α (2α − ⁸Be) | 🍌 91.84 keV (our arithmetic from AME2020; Live Chart 91.8399) | AME2020 |
| 2⁺₁ | 🍌 3030(10) keV, Γ = 1513(15) keV | ENSDF |
| 4⁺₁ | 🍌 11350(150) keV, Γ ≈ 3.5 MeV | ENSDF |
| 2⁺ isospin-mixed doublet | 🍌 16626(3) and 16922(3) keV | ENSDF |

## X17

- **The claim:** Krasznahorkay et al. saw an e⁺e⁻ angular-correlation excess in the 18.15 MeV 1⁺ → g.s. transition at >5σ. They suggested "a neutral isoscalar particle with a mass of 16.70±0.35(stat)±0.5(syst) MeV/c²" ([PRL 116, 042501 (2016)](https://doi.org/10.1103/PhysRevLett.116.042501)).
- **The non-confirmation:** MEG II at PSI (2023 data, 1080 keV protons) found "no significant signal" and set branching limits R₁₇.₆ < 1.8 × 10⁻⁶ and R₁₈.₁ < 1.2 × 10⁻⁵ at 90 % CL for masses 16.5–17.1 MeV ([EPJC 85, 763 (2025)](https://doi.org/10.1140/epjc/s10052-025-14345-0)).

## Why conventional theory finds this hard / expensive

Subclass `cluster_state`.
- **Ab initio:** GFMC with Argonne v18 + Urbana IX gives a ⁸Be ground state "within 2 MeV of the experimental resonance" (Wiringa et al., [PRC 62, 014001 (2000)](https://doi.org/10.1103/PhysRevC.62.014001)).
- **The fine-tuning:** getting a 92 keV resonance (not 2 MeV) is a famous fine-tuning problem. Lattice EFT links it to the Hoyle state ([alpha clustering](../notes/alpha-clustering.md); [ab-initio methods](../notes/ab-initio-methods.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| alpha-gas 0⁺ (n = 2, s-wave Numerov on V_BO; 0 fitted parameters) | 🍏 E_R = +248.8 keV, Γ = 12.5 keV | 🍌 E_R = Q_α = +91.84 keV above 2α (AME2020); Γ = 5.57(25) eV (ENSDF) | Δ = +157 keV (calibration, not scored) |
| block-bond BB-0 (0 fitted parameters) | 🍏 7361.4 ± 695.1 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +299 keV/nucleon = +2.4 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7351.7 ± 1184.7 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +289 keV/nucleon = +2.3 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 7382.4 ± 1041.6 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +320 keV/nucleon = +2.6 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 7268.2 ± 719.8 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +206 keV/nucleon = +1.6 MeV total |
| alpha-bond (N = Z α-conjugate only) | 🍏 7361.4 ± 97.6 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +299 keV/nucleon = +2.4 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.696 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.580 ± 0.343 fm | no measured radius | — |
| alpha-bond radius | 🍏 2.696 ± 0.513 fm | no measured radius | — |
| cluster-rotor E(2⁺₁) (rigid α rotor, prereg primary; 0 fitted parameters) | 🍏 3553 ± 1830 keV | 🍌 3030 keV (ENSDF, the machine's comparator) | x = +0.17, grade **hit** |
| cluster-rotor B(E2; 2⁺₁→0⁺) | 🍏 20.6 ± 18.1 e²fm⁴ (multiplicative error) | no measured B(E2) | not graded (no measured value) |

**Not a test on this state:** `nuc-4-4` is an alpha-gas **calibration** case (A ≤ 12), seen before the preregistration was frozen ([alpha-gas-prereg.md](../../theory/results/alpha-gas-prereg.md) §3). Agreement here is not a prediction.

Alpha-gas notes ([alpha-gas results](../../theory/results/alpha-gas.md)):

- **Model.** Point α bosons with the theory's pairwise 2α potential V_BO ("text" anchor, A-AG-2); no 3α force (A-AG-3).
- **Chart-wide verdict.** ¹²C reproduced (+0.372 vs +0.379 MeV, calibration). Held out: ¹⁶O consistent, ²⁰Ne miss, ²⁴Mg miss or consistent-with-σ≈2 MeV; no hits under either rule. For n ≥ 5 the pairwise attraction pulls the gas state *below* the nα threshold, opposite to every candidate and conventional α-boson model.
- **⁸Be.** The model gives +249 keV and Γ = 12.5 keV against +91.84 keV and 5.57 eV; the results file notes this matches the monograph's own statement that the static ⁸Be is unbound by about 0.26 MeV.

**Calibration nuclide:** `nuc-4-4` (A = 8) is inside alpha-bond's calibration split (A ≤ 28); its alpha-bond uncertainty band was set on these nuclides.

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Block-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):

- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.
- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.
- **This card is in v2's one success region.** α-conjugate N = Z nuclei up to ⁴⁰Ca come within +0.3 to +5.3 MeV of experiment with zero fitted parameters (v1: −0.2 to −6.2).
- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.
- **±.** v2's band is a cross-fold q68 of |ΔB| per A band ("other H fold"), not calibrated on this card.

Cluster-rotor notes ([cluster-rotor results](../../theory/results/cluster-rotor.md)):

- **Verdict (preregistered test fails).** Held-out (A ≥ 32): 3 of 11 B(E2) hit or near (rule: at least half), median |ln ratio| 1.02 against 0.56–0.71 for the FRDM2012, HFB-24 and BSkG3 β₂ tables; 0 of 16 E(2⁺) hit or near. It works only where cluster physics is known to work (⁸Be/¹²C energies; ²⁰Ne/²⁴Mg/⁶⁸Se B(E2)).
- **Grades** are the results file's per-nucleus grades for the preregistered primary variant (raw FCC geometry, lowest allowed 2⁺): B(E2) hit |ln r| ≤ ln 1.5, near ≤ ln 3; E(2⁺) hit |x| ≤ 0.20, near ≤ 0.50; a predicted zero or missing 2⁺ against a measured one is "miss (absent)".
- **Calibration half:** this nucleus (A ≤ 28) is in the error-model calibration set, so its ± band was set partly on it. The predicted value itself used no E2 data.


Related card `ion-4-4-q3` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 217.723 eV; see the machine notes in [machines.md](../../theory/machines.md).

<!-- theory-notes:begin -->
With the as-coded "ng15" potential instead of the preregistered "text" anchor, ⁸Be comes out *bound* by 177 keV ([alpha-gas results](../../theory/results/alpha-gas.md) §4). The anchor choice (A-AG-2) is the open question for the theory's author: which curve is V_BO?
<!-- theory-notes:end -->

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

J.D. Cockcroft & E.T.S. Walton (1932) via FRIB; R.B. Wiringa et al., PRC 62, 014001 (2000); A.J. Krasznahorkay et al., PRL 116, 042501 (2016); MEG II, EPJC 85, 763 (2025); NUBASE2020; AME2020; ENSDF via IAEA Live Chart.
