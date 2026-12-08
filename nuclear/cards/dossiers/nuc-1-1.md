# nuc-1-1 — deuterium (²H)

Draw 14 of [seed 20261237](../samples/draws-20261237.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 8.8e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, and it is stable. The deuteron is the only bound two-nucleon system, held by 2.2246 MeV, with no bound excited states. Its charge radius from muonic deuterium is 7.5σ smaller than the older CODATA value, part of the proton-radius puzzle.**

## Observed?

Urey, 1932, Columbia: evaporation of liquid hydrogen to enrich the heavy isotope, then atomic spectroscopy, "A Hydrogen Isotope of Mass 2" (NSR 1932Ur01), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/1/2.pdf).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| binding energy (S_n = S_p) | 🍌 2224.5662 keV | Live Chart (AME2020) |
| mass excess | 🍌 13135.722895(15) keV | AME2020 |
| Jπ | 🍌 1⁺ | NUBASE2020 |
| μ | 🍌 +0.857438231 μN | ENSDF via [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=2h) |
| Q | 🍌 +0.0028578 b | ENSDF via Live Chart |
| charge radius | 🍌 2.1421(88) fm (compilation, Live Chart) | — |
| abundance | 🍌 0.0145(78) % | NUBASE2020 |

**The radius puzzle.** CREMA's muonic-deuterium value is "7.5σ smaller than the CODATA-2010 value" ([exotic-muonic-nuc-1-1](exotic-muonic-nuc-1-1.md)). A 2017 hydrogen 2S–4P measurement gave r_p = 0.8335(95) fm, "in good agreement with the µp value" (Beyer et al., [Science 358, 79 (2017)](https://doi.org/10.1126/science.aah6677)).

## Why conventional theory finds this hard / expensive

Subclass `dripline`. The deuteron is the textbook two-body problem, and modern NN potentials fit it exactly, so it is not hard *per se*. The sampler tags it `dripline` because it is at the edge of binding. Its quadrupole moment and radius are benchmarks: chiral-EFT calculations need two-body currents to reproduce Q (general, not fetched; [ab-initio methods](../notes/ab-initio-methods.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 1112.3 ± 2780.2 keV/nucleon | 🍌 1112.2831 keV/nucleon (AME2020) | Δ = +0 keV/nucleon = +0.0 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 1112.3 ± 4738.7 keV/nucleon | 🍌 1112.2831 keV/nucleon (AME2020) | Δ = +0 keV/nucleon = +0.0 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 1112.3 ± 4166.6 keV/nucleon | 🍌 1112.2831 keV/nucleon (AME2020) | Δ = +0 keV/nucleon = +0.0 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 1112.3 ± 2879.1 keV/nucleon | 🍌 1112.2831 keV/nucleon (AME2020) | Δ = +0 keV/nucleon = +0.0 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.208 ± 0.500 fm | 🍌 2.1421 ± 0.0088 fm | Δ = +0.07 fm (+3 %) |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.208 ± 0.229 fm | 🍌 2.1421 ± 0.0088 fm | Δ = +0.07 fm (+3 %) |

**Not a test on this nuclide:** `nuc-1-1` is one of the 11 nuclides whose own monograph energies define block-bond's inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N; [block-bond results](../../theory/results/block-bond.md)). Agreement here is built in.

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

Related card `atom-1-1` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 13.6022 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

H.C. Urey et al. (1932) via FRIB; A. Beyer et al., Science 358, 79 (2017); NUBASE2020 and its remarks; AME2020; IAEA Live Chart.
