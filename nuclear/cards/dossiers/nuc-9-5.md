# nuc-9-5 — fluorine-14 (¹⁴F)

Draw 28 of [seed 20261253](../samples/draws-20261253.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 6.1e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists only as a proton-unbound resonance (T½ = 500 ys; Live Chart width 910 keV), first observed in 2010.**

## Observed?

From the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/9/14.pdf), verbatim: "In 2010, Goldberg et al. reported the discovery of 14 F in “First observation of 14 F” (2010Go16). A secondary 31 MeV/u 13 O beam produced by in-flight separation at the Texas A&M University Cyclotron was used to bombard a methane gas target. Proton-unbound states of 14 F were populated by elastic scattering on hydrogen. “The ground state and several low-lying excited states in 14 F were observed and spin/parity assignments were made.” Adapted from …"

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| T½ | 🍌 500(60) ys | NUBASE2020 |
| width | 🍌 910(100) keV (exported as "half-life" in keV) | [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=14f) |
| Jπ | 🍌 2⁻ | NUBASE2020 |
| S_p | 🍌 −1560 keV | Live Chart |
| mass excess | 🍌 31960(40) keV | AME2020 |

- **Siblings:** [¹²F](nuc-9-3.md) (not observed), [¹³F](https://www.nndc.bnl.gov/discovery/abstracts/9/13.pdf) (2021).

## Why conventional theory finds this hard / expensive

Subclass `dripline`. As a proton-unbound light nucleus, ¹⁴F's resonance energies benchmark no-core shell model plus continuum calculations ([drip lines](../notes/drip-lines.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 5222.3 ± 397.2 keV/nucleon | 🍌 5285.2091 keV/nucleon (AME2020) | Δ = -63 keV/nucleon = -0.9 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 6007.0 ± 677.0 keV/nucleon | 🍌 5285.2091 keV/nucleon (AME2020) | Δ = +722 keV/nucleon = +10.1 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 5902.5 ± 589.8 keV/nucleon | 🍌 5285.2091 keV/nucleon (AME2020) | Δ = +617 keV/nucleon = +8.6 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 5895.2 ± 479.5 keV/nucleon | 🍌 5285.2091 keV/nucleon (AME2020) | Δ = +610 keV/nucleon = +8.5 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 3.409 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 3.214 ± 0.343 fm | no measured radius | — |

Known failure modes ([block-bond results](../../theory/results/block-bond.md)):

- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 "does not beat conventional systematics anywhere that counts".
- **This card's A band (2-19).** BB-0 rms 6.6 MeV, mean +1.1 MeV over 93 measured nuclides.
- **Odd-even bookkeeping.** Block bookkeeping (t blocks, lone n/p) produces a large spurious odd-even staggering.
- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.
- **Shells.** No shell effects are modelled; errors exceed shell energies.

Block-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):

- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.
- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.
- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.
- **±.** v2's band is a cross-fold q68 of |ΔB| per A band ("other H fold"), not calibrated on this card.

Related card `ion-9-5-q8` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 1103.21 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

V.Z. Goldberg et al. (2010) via FRIB; NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
