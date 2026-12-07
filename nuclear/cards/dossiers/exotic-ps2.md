# exotic-ps2 — dipositronium (Ps₂: two electrons + two positrons)

Draw 4 of [seed 20261218](../samples/draws-20261218.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 9.4e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is the first "molecule" made only of matter and antimatter leptons, with no nucleus at all. It was observed in 2007 by implanting intense positron bursts into porous silica.**

## Observed?

Cassidy & Mills report that "two Ps atoms may combine to form di-positronium (Ps₂), but this molecule has not been observed unambiguously: until now". They created it "when intense positron bursts are implanted into a thin film of porous silica … on the internal pore surfaces" ([Nature 449, 195 (2007)](https://doi.org/10.1038/nature06094)). They suggest a route toward a Bose–Einstein condensate of Ps₂ and "an annihilation γ-ray laser".

## Theoretically possible?

Yes. Its binding was predicted long before (Hylleraas & Ore, 1947, general knowledge). It is the four-body analogue of H₂ with all masses equal. Binding values were not transcribed.

## Look away and look back

- **< 1 ns:** annihilated. The constituent Ps atoms annihilate on ns timescales: para-Ps about 0.1 ns, ortho-Ps about 142 ns in vacuum, both standard values not re-fetched. In Ps₂ annihilation is faster still.
- **After:** 511 keV photons (two- or three-photon modes).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| observation | 🍌 yes | Cassidy & Mills 2007 |
| binding energy, lifetime | blank (not transcribed) | — |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. There is no heavy particle, so the Born–Oppenheimer approximation fails completely. It needs explicitly correlated four-body quantum mechanics plus QED annihilation terms. It is accurately solvable today (general), so this is a precision benchmark rather than an unsolved case. See [exotic atoms](../notes/exotic-atoms.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

D.B. Cassidy & A.P. Mills, Nature 449, 195 (2007).
