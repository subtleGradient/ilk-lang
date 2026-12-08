# nuc-5-3 — boron-8 (⁸B)

Draw 1 of [seed 20261210](../samples/draws-20261210.csv) · stratum **`expensive`** · subclass `halo` · p(draw) ≈ 3.5e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. T½ ≈ 770 ms, decaying by β⁺ to ⁸Be, which immediately splits into two α particles. Its last proton is bound by only 136 keV, making it the textbook proton-halo candidate. It is the source of the high-energy solar neutrinos.**

## Observed?

Alvarez, 1950, at Berkeley: a 32 MeV proton beam on a proportional counter filled with ¹⁰BF₃, detecting delayed α emitters. He found ⁸B and ²⁰Na and gave ⁸B's half-life as 0.65 ± 0.1 s (NSR 1950Al57; Phys. Rev. 80, 519), per the [FRIB abstract](https://www.nndc.bnl.gov/discovery/abstracts/5/8.pdf).

## Look away and look back

The decay is β⁺ 100 % to ⁸Be (2⁺ excited states), which breaks up as β⁺α 100 % ([NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt)). The ⁸Be ground state itself lives 🍌 81.9(3.7) as.
- **1 ns:** ⁸B.
- **1 s:** 41 % remains (our arithmetic). The rest is two α particles, a positron and a neutrino per decay.
- **1 year:** helium.

## How to make one

¹⁰B(p,³He), ⁶Li(³He,n) and similar reactions; the discovery used protons on ¹⁰B. In the Sun, ⁷Be + p → ⁸B + γ; that is the "⁸B neutrino" branch of the pp chain (standard solar model, 🍎 SSM; no number quoted here).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| half-life | 🍌 771.9(9) ms (NUBASE2020) vs 🍌 770(3) ms (ENSDF, Tilley et al., cut-off 2004) | evaluations |
| Jπ | 🍌 2⁺ | NUBASE2020 |
| S_p | 🍌 136.4(1.0) keV | [Live Chart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=8b) / AME2020 |
| μ | 🍌 +1.0355(3) μN | ENSDF via Live Chart |
| Q | 🍌 +0.0643(14) b | ENSDF via Live Chart |
| Q_EC | 🍌 17979.9(1.0) keV | Live Chart |
| isobaric analog state (T = 2) | 🍌 10624(8) keV, determined from a reaction Q-value | NUBASE2020 |

## Why conventional theory finds this hard / expensive

Subclass `halo`.
- **S_p = 136 keV** with a Coulomb barrier means the proton tail is less extended than a neutron halo would be. Whether ⁸B is a "true" halo depends on the radius observable you choose.
- **Ab initio reach.** Ab initio methods (NCSM with continuum, GFMC) handle A = 8, but the ⁷Be(p,γ)⁸B astrophysical S-factor at solar energies needs continuum coupling and extrapolation, and it is a long-standing precision target. General statements; no specific calculation gathered.
- The first halo evidence came from interaction radii of light nuclei ([Tanihata et al., PRL 55, 2676 (1985)](https://doi.org/10.1103/PhysRevLett.55.2676)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| block-bond BB-0 (0 fitted parameters) | 🍏 4616.2 ± 695.1 keV/nucleon | 🍌 4717.1551 keV/nucleon (AME2020) | Δ = -101 keV/nucleon = -0.8 MeV total |
| block-bond BB-fit (9 contact energies refit to AME masses) | 🍍 5551.2 ± 1184.7 keV/nucleon | 🍌 4717.1551 keV/nucleon (AME2020) | Δ = +834 keV/nucleon = +6.7 MeV total |
| block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters) | 🍏 4814.5 ± 1041.6 keV/nucleon | 🍌 4717.1551 keV/nucleon (AME2020) | Δ = +97 keV/nucleon = +0.8 MeV total |
| block-bond v2 BB2-fit (5 scale factors, cross-fold) | 🍍 5229.1 ± 719.8 keV/nucleon | 🍌 4717.1551 keV/nucleon (AME2020) | Δ = +512 keV/nucleon = +4.1 MeV total |
| block-bond radius (0 fitted parameters) | 🍏 2.945 ± 0.500 fm | no measured radius | — |
| block-bond v2 radius (0 fitted parameters) | 🍏 2.829 ± 0.343 fm | no measured radius | — |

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

Related card `ion-5-3-q4` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of 340.232 eV; see the machine notes in [machines.md](../../theory/machines.md).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

L.W. Alvarez, Phys. Rev. 80, 519 (1950) via FRIB; NUBASE2020; AME2020; IAEA Live Chart (ENSDF); I. Tanihata et al., PRL 55, 2676 (1985).
