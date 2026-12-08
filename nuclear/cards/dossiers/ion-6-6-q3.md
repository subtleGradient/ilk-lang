# ion-6-6-q3 — C³⁺ (carbon-12 with 3 electrons removed; C IV, lithium-like)

Draw 11 of [seed 20261238](../samples/draws-20261238.csv) · stratum `existence` · category `ion` · p(draw) ≈ 6.8e-5 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists and is common: C IV absorption lines (1548/1551 Å doublet, general) trace hot gas in galaxies and quasar spectra. It is a lithium-like ion (1s²2s).**

## Facts

- **Ionization energies** ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)):

  | Ion | Sequence | Ground | Ionization energy | Ref |
  |---|---|---|---|---|
  | C III | Be-like | 2s² ¹S₀ | 🍌 47.88778(25) eV | L876c191 |
  | **C IV (this ion)** | Li-like | 1s²2s ²S₁/₂ | 🍌 **64.49352(19) eV** | L11667 |
  | C V | He-like | 1s² ¹S₀ | 🍊 (392.09056 ± 0.00004) eV | L21139 |

- **Nucleus:** ¹²C, stable (see the [Hoyle state](nuc-6-6-L2.md)).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| ionization energy | 🍌 64.49352(19) eV | NIST ASD L11667 |

See [highly charged ions](../notes/highly-charged-ions.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this card. hydrogenic-1s computes only the H-like ion (charge +5); this ion has 3 electrons. The theory's many-electron atomic pipeline is not built ([property map](../../theory/property-map.md)).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NIST ASD (refs L876c191, L11667, L21139).
