# exotic-muonic-nuc-2-2-ion — muonic helium-4 ion ((⁴He μ⁻)⁺)

Draw 6 of [seed 20261219](../samples/draws-20261219.csv) · stratum **`expensive`** · subclass `exotic_hyper` · p(draw) ≈ 1.9e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. CREMA measured its 2S–2P transitions by laser spectroscopy (2021) and obtained an α-particle charge radius five times more precise than electron scattering.**

## Observed and measured

Krauth et al.: "The 2S–2P transitions in muonic helium-4 ions are measured using laser spectroscopy and used to obtain an α-particle charge-radius value five times more precise than that from electron scattering" ([Nature 589, 527 (2021)](https://doi.org/10.1038/s41586-021-03183-1)). The numerical radius was not in the retrieved abstract, so it is **not transcribed**.

For comparison, the card deck's ⁴He charge radius is 🍌 1.6755(28) fm (Angeli & Marinova 2013 compilation, via `data/measured/properties.csv`), which predates the 2021 muonic value.

## Look away and look back

- **µs scale:** the muon decays (τ_μ = 🍌 2.1969811(22) µs, [PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)) or, rarely, is captured. The He nucleus is left as He⁺ or He²⁺ and picks up electrons.

## How to make one

Stop μ⁻ from the PSI low-energy muon beam in low-pressure helium gas; a fraction forms long-lived 2S states (general; same technique as [muonic hydrogen](exotic-muonic-nuc-1-0.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| 2S–2P transitions | 🍌 measured (values not transcribed) | Krauth et al. 2021 |
| α charge radius (muonic) | 🍌 measured, 5× better than e-scattering (value not transcribed) | Krauth et al. 2021 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The radius extraction needs the α particle's nuclear polarizability (two-photon exchange), computed ab initio from nuclear forces. That theory term limits the precision. The α particle is light enough for exact few-body methods, so this is a precision benchmark for ab initio theory ([ab-initio methods](../notes/ab-initio-methods.md); [exotic atoms](../notes/exotic-atoms.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

J.J. Krauth et al. (CREMA), Nature 589, 527 (2021); PDG 2026; Angeli & Marinova 2013 via the measured layer.
