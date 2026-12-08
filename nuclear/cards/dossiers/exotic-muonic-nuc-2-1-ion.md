# exotic-muonic-nuc-2-1-ion — muonic helium-3 ion ((³He μ⁻)⁺)

Draw 1 of [seed 20261227](../samples/draws-20261227.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 3.6e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. CREMA measured three 2S–2P transitions by laser spectroscopy and extracted the helion (³He nucleus) charge radius, 1.97007(94) fm, which is 15 times more precise than electron scattering and agrees with it.**

## Measured

Schuhmann et al. (CREMA), "The helion charge radius from laser spectroscopy of muonic helium-3 ions" ([Science 388, adj2610 (2025)](https://doi.org/10.1126/science.adj2610); arXiv version quoted for the line values):

| Quantity | Value |
|---|---|
| Lamb shift E(2P₁/₂ − 2S₁/₂) | 🍌 1258.598(48)ᵉˣᵖ(3)ᵗʰᵉᵒ meV |
| 2P fine structure | 🍌 144.958(114) meV |
| 2S hyperfine splitting | 🍌 −166.495(104)ᵉˣᵖ(3)ᵗʰᵉᵒ meV |
| helion rms charge radius | 🍌 1.97007(94) fm |

Per the abstract, the radius is "in good agreement with the value from elastic electron scattering but a factor 15 more accurate". Compare the ⁴He ion: [exotic-muonic-nuc-2-2-ion](exotic-muonic-nuc-2-2-ion.md).

## Look away and look back

- **µs:** the muon decays (τ_μ = 🍌 2.1969811(22) µs, [PDG 2026](https://pdgapi.lbl.gov/summaries/S004T)), leaving bare ³He²⁺.

## Why theory finds this hard

The radius extraction needs nuclear polarizability (two-photon exchange) for a three-nucleon nucleus, computed ab initio. That is the dominant theory uncertainty ([exotic atoms](../notes/exotic-atoms.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

K. Schuhmann et al. (CREMA), Science 388, adj2610 (2025); PDG 2026.
