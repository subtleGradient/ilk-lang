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

## Theory (Binyamin's asymmetric metric/continuum mechanics): not yet derived

> Placeholder; another worker owns this section. See [../../theory/](../../theory/).

## Sources

L.W. Alvarez, Phys. Rev. 80, 519 (1950) via FRIB; NUBASE2020; AME2020; IAEA Live Chart (ENSDF); I. Tanihata et al., PRL 55, 2676 (1985).
