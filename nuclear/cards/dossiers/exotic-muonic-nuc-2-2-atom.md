# exotic-muonic-nuc-2-2-atom — muonic helium atom (⁴He μ⁻ e⁻)

Draw 9 of [seed 20261219](../samples/draws-20261219.csv) · stratum **`expensive`** · subclass `exotic_hyper` · p(draw) ≈ 1.1e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is a neutral atom in which the muon sits so close to the nucleus that the (⁴He μ⁻)⁺ core acts like a heavy isotope of hydrogen, sometimes called "heavy muonium". Its ground-state hyperfine splitting (about 4.46 GHz) is a precision QED observable.**

## Measured and calculated

- Krutov & Martynenko calculated vacuum-polarisation and nuclear-structure corrections and obtained ΔE^hfs = 🍎 4464.539 MHz, "in agreement with the experimental data" ([PRA 78, 032513 (2008), arXiv:0712.1915](https://arxiv.org/abs/0712.1915); model: QED perturbation theory for the three-body system).
- The experimental values the paper refers to, and more recent measurements (the sampler hand list says "observed (2021 HFS)"), were **not retrieved** in this pass, so they are not transcribed.

## Look away and look back

- **µs:** the muon decays (τ_μ = 🍌 2.1969811(22) µs, [PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)), leaving He⁺ plus the electron, i.e. a normal He⁺/He system.

## How to make one

Stop μ⁻ in helium gas with a small admixture that donates an electron to the (He μ)⁺ ion (general).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| ground-state HFS (theory) | 🍎 4464.539 MHz | Krutov & Martynenko 2008 |
| ground-state HFS (experiment) | measured (values not retrieved) | — |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. It is a three-body Coulomb problem with two very different masses (μ and e) plus QED and nuclear-structure corrections. The comparison with experiment tests the muon magnetic moment and bound-state QED ([exotic atoms](../notes/exotic-atoms.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

A.A. Krutov & A.P. Martynenko, PRA 78, 032513 (2008); PDG 2026.
