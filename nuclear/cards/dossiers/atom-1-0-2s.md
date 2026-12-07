# atom-1-0-2s — hydrogen in the metastable 2S state

Draw 4 of [seed 20261233](../samples/draws-20261233.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 1.7e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. The 2S state of hydrogen cannot decay to 1S by a single photon, so in free space it lives about 1/8 s (two-photon decay). The 1S–2S two-photon line is the most precisely measured transition in hydrogen, known to 4 × 10⁻¹⁵, and anchors the Rydberg constant and the proton-radius discussion.**

## Measured

- **1S–2S frequency (hyperfine centroid):** f = 🍌 2 466 061 413 187 035(10) Hz, from two-photon spectroscopy on a 5.8 K atomic beam, referenced to a Cs fountain (Parthey et al., [PRL 107, 203001 (2011)](https://doi.org/10.1103/PhysRevLett.107.203001)).
- **Remeasurement via a remote clock:** f = 🍌 2 466 061 413 187 018(11) Hz, through a 920 km fiber link, "confirming our previous measurement" (Matveev et al., [PRL 110, 230801 (2013)](https://doi.org/10.1103/PhysRevLett.110.230801)). The two differ by 17 Hz = 1.1σ (our arithmetic).
- **2S lifetime:** about 0.12 s, theoretical two-photon rate ≈ 8.2 s⁻¹ (general textbook value; not fetched).

## Look away and look back

- **0.1 s:** about 44 % remain in free space (our arithmetic with τ = 0.122 s, an approximate value).
- **Electric fields:** even weak fields mix 2S with 2P (1.6 ns) and quench it within ns. This field-quenching is used to detect 2S atoms.

## How to make one

Two-photon 243 nm excitation from 1S, or electron impact. Antihydrogen 1S–2S has been measured by ALPHA (general; see [antihydrogen](anti-hydrogen.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| f(1S–2S) | 🍌 2 466 061 413 187 035(10) Hz | Parthey et al. 2011 |
| f(1S–2S) | 🍌 2 466 061 413 187 018(11) Hz | Matveev et al. 2013 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

C.G. Parthey et al., PRL 107, 203001 (2011); A. Matveev et al., PRL 110, 230801 (2013).
