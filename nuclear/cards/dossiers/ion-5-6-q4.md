# ion-5-6-q4 — B⁴⁺ (boron-11 with 4 electrons removed; B V, hydrogen-like)

Draw 27 of [seed 20261254](../samples/draws-20261254.csv) · stratum `existence` · category `ion` · p(draw) ≈ 1.2e-4 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. H-like boron appears in fusion plasmas (boron is used for wall conditioning, general). NIST's ionization energy is a calculation: (340.2260225 ± 0.0000006) eV.**

## Facts

- **Ionization energies** ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)):

  | Ion | Sequence | Ground | Ionization energy | Ref |
  |---|---|---|---|---|
  | B IV | He-like | 1s² ¹S₀ | 🍊 (259.374379 ± 0.000009) eV | L10054 |
  | **B V (this ion)** | H-like | 1s ²S₁/₂ | 🍊 **(340.2260225 ± 0.0000006) eV** | L19200 |

- **Nucleus:** ¹¹B, stable (general).

## Measured properties

All blank (🍊 only).

See [highly charged ions](../notes/highly-charged-ions.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

| Machine | Value | Measured (or systematics) | Δ |
|---|---|---|---|
| hydrogenic-1s (Dirac point-nucleus formula with reduced mass, 0 fitted parameters) | 🍏 340.238777 eV | 🍊 340.2260225 ± 0.0000006 eV (NIST ASD, a QED calculation, not a measurement; element value) | Δ = +0.01275 eV (+37.5 ppm) |


Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NIST ASD (refs L10054, L19200).
