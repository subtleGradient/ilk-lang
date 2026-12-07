# ion-2-2-qm1-4p — He⁻ in the metastable 1s2s2p ⁴P state

Draw 1 of [seed 20261229](../samples/draws-20261229.csv) · stratum `existence` · category `anion` · p(draw) ≈ 5.5e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, but only as a metastable state. He⁻ has no bound ground state ([ion-2-2-qm1](ion-2-2-qm1.md)). The quartet 1s2s2p ⁴P state is bound relative to excited He 1s2s ³S, and spin selection rules slow its autodetachment to hundreds of µs.**

## Measured

- **⁴P₅/₂ lifetime:** 🍌 365 ± 3 µs (Pedersen et al., ELISA electrostatic storage ring, [PRA 64, 012503 (2001)](https://doi.org/10.1103/PhysRevA.64.012503)).
- **Average of ⁴P₁/₂ and ⁴P₃/₂:** 🍌 11.1 ± 0.3 µs (same paper).
  - The abstract says the result is "6% longer than the lifetime recently reported utilizing an electrostatic ion trap" (Wolf et al., PRA 59, 267 (1999)).
  - Cooling the ring below −50 °C reduces photodetachment by blackbody radiation.
- **Binding energy** relative to He(1s2s ³S): not fetched.

## Look away and look back

- **100 µs:** 76 % of the J = 5/2 ions remain (our arithmetic).
- **10 ms:** gone, by autodetachment to He + e⁻.

## How to make one

Charge exchange of a He⁺ beam in alkali vapour (He⁺ → He 2³S → He⁻ ⁴P; general).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| ⁴P₅/₂ lifetime | 🍌 365(3) µs | Pedersen et al. 2001 |
| ⁴P₁/₂,₃/₂ mean lifetime | 🍌 11.1(3) µs | Pedersen et al. 2001 |

See [negative ions](../notes/negative-ions.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this card. It is a negative ion (one electron more than the neutral atom), and electron affinities need the many-electron atomic pipeline, which is not built ([property map](../../theory/property-map.md)).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

U.V. Pedersen et al., PRA 64, 012503 (2001).
