# nuc-8-6 — oxygen-14 (¹⁴O)

Draw 19 of [seed 20261245](../samples/draws-20261245.csv) · stratum `existence` · category `nuclide_known` · p(draw) ≈ 1.2e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. ¹⁴O (T½ = 70.6 s, β⁺) is one of the superallowed 0⁺→0⁺ Fermi emitters used to test CKM unitarity (general). The two evaluated half-lives differ in the last digit, 70.621(11) s vs 70.606(18) s.**

## Observed?

From the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/8/14.pdf), verbatim: "The first observation of 14 O was reported by Sherr et al. in 1949: “Radioactivity of C10 and O14 ” (1949Sh25). Nitrogen gas and nitrogen compounds were bombarded by 17 MeV protons from the Princeton cyclotron. Radioactive gases from the target were collected and chemically separated. 14 O was formed in the (p,n) charge-exchange reaction and positrons and γ-rays were detected. “A new activity, O14 , has been produced from N14 by a (p,n) reaction and is …"

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 70.621(11) s (NUBASE2020) vs 🍌 70.606(18) s (ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=14o)) | evaluations, 0.7σ apart |
| Jπ | 🍌 0⁺ | NUBASE2020 |
| Q_EC | 🍌 5144.364 keV | Live Chart |
| S_p | 🍌 4627 keV | Live Chart |
| mass excess | 🍌 8007.781(25) keV | AME2020 |
| ENSDF age | "ens 01" | NUBASE2020 |

## Look away and look back

- **10 min:** 0.3 % remains (our arithmetic).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 7141.4 ± 397.2 keV/nucleon | 🍌 7052.2783 keV/nucleon (AME2020) | Δ = +89 keV/nucleon = +1.2 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 7134.3 ± 677.0 keV/nucleon | 🍌 7052.2783 keV/nucleon (AME2020) | Δ = +82 keV/nucleon = +1.1 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 7162.1 ± 589.8 keV/nucleon | 🍌 7052.2783 keV/nucleon (AME2020) | Δ = +110 keV/nucleon = +1.5 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 6649.3 ± 479.5 keV/nucleon | 🍌 7052.2783 keV/nucleon (AME2020) | Δ = -403 keV/nucleon = -5.6 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.180 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 3.043 ± 0.343 fm | no measured radius | — |

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Block-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):

- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.
- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.
- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.
- **±.** v2's band is a cross-fold q68 of |ΔB| per A band ("other H fold"), not calibrated on this card.

Related card `ion-8-6-q7` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 871.474 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

R. Sherr et al. (1949) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
