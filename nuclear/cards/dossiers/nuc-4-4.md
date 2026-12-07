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
| block-bond BB-0 (0 fitted parameters) | 🍏 7361.4 ± 695.1 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +299 keV/nucleon = +2.4 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7351.7 ± 1184.7 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +289 keV/nucleon = +2.3 MeV total |
| alpha-bond (N = Z α-conjugate only) | 🍏 7361.4 ± 97.6 keV/nucleon | 🍌 7062.4356 keV/nucleon (AME2020) | Δ = +299 keV/nucleon = +2.4 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.696 ± 0.500 fm | no measured radius | — |
| alpha-bond radius | 🍏 2.696 ± 0.513 fm | no measured radius | — |

**Calibration nuclide:** `nuc-4-4` (A = 8) is inside alpha-bond's calibration split (A ≤ 28); its alpha-bond uncertainty band was set on these nuclides.

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Related card `ion-4-4-q3` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 217.723 eV; see the machine notes in [machines.md](../../theory/machines.md).

<!-- theory-notes:begin -->
**Alpha-gas calibration case.** ⁸Be is one of the two calibration cases that machine #2 `alpha-gas-0plus` saw before its preregistration was frozen ([alpha-gas preregistration](../../theory/results/alpha-gas-prereg.md), §3):
- **Measured:** E_R = 🍌 +91.84 keV, Γ = 🍌 5.57 eV.
- **"text" V_BO convention (Numerov, s-wave):** E_R = +249 keV, Γ = 12.5 keV.
- **"ng15" convention:** the state comes out *bound* by 177 keV.

These numbers appear in prose only, not as 🍏 card values, because they are calibration, not prediction. No *committed* alpha-gas JSON exists (status 2026-12-07: outputs exist in `data/derived/` but are uncommitted work in progress in another session, with no results write-up yet, so they are not shown here).
<!-- theory-notes:end -->

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

J.D. Cockcroft & E.T.S. Walton (1932) via FRIB; R.B. Wiringa et al., PRC 62, 014001 (2000); A.J. Krasznahorkay et al., PRL 116, 042501 (2016); MEG II, EPJC 85, 763 (2025); NUBASE2020; AME2020; ENSDF via IAEA Live Chart.
