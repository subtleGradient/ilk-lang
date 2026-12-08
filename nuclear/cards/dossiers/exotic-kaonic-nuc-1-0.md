# exotic-kaonic-nuc-1-0 — kaonic hydrogen (K⁻p)

Draw 2 of [seed 20261220](../samples/draws-20261220.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 5.4e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Its 1s level is pushed up by about 283 eV (a repulsive-looking shift) and broadened by about 541 eV. These are the key low-energy constraints on the K̄N interaction and the Λ(1405).**

## Observed and measured

SIDDHARTA at DAΦNE (Frascati) measured the K-series X-rays with silicon drift detectors ([PLB 704, 113 (2011), arXiv:1105.3090](https://arxiv.org/abs/1105.3090)):
- ε₁ₛ = 🍌 −283 ± 36 (stat) ± 6 (syst) eV
- Γ₁ₛ = 🍌 541 ± 89 (stat) ± 22 (syst) eV

"The most precise values of the strong-interaction energy-level shift and width of the 1s atomic state."

## Look away and look back

- **< ps (inferred):** the K⁻ is absorbed by the proton from low orbits, K⁻p → Σπ, Λπ (via the Λ(1405) region).
- **~0.1 ns:** hyperons decay (Λ τ = 🍌 2.617(10) × 10⁻¹⁰ s, [PDG 2026](https://pdgapi.lbl.gov/summaries/S018T)) into nucleons and pions.

## How to make one

Stop low-energy K⁻ from φ → K⁺K⁻ (DAΦNE) in hydrogen gas.

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The K̄N interaction near threshold is dominated by the Λ(1405) resonance, which chiral unitary models describe as a two-pole structure. The shift and width fix the scattering length that these models must reproduce. The kaonic **deuterium** measurement (SIDDHARTA-2, in progress; [kaonic ⁴He card](exotic-kaonic-nuc-2-2.md)) is needed to separate isospin channels ([exotic atoms](../notes/exotic-atoms.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| 1s shift | 🍌 −283 ± 36 ± 6 eV | SIDDHARTA 2011 |
| 1s width | 🍌 541 ± 89 ± 22 eV | SIDDHARTA 2011 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

M. Bazzi et al. (SIDDHARTA), PLB 704, 113 (2011); PDG 2026.
