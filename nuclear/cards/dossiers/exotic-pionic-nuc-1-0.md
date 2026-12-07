# exotic-pionic-nuc-1-0 — pionic hydrogen (π⁻p)

Draw 7 of [seed 20261218](../samples/draws-20261218.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 1.6e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Its 1s level is shifted by the strong interaction by about −7 eV (attractive) and broadened to about 1 eV. These numbers fix the πN scattering lengths that chiral perturbation theory predicts.**

## Observed and measured

Sigg et al. (PSI) measured the 3p → 1s X-ray line with a reflecting bent-crystal spectrometer ([PRL 75, 3245 (1995)](https://doi.org/10.1103/PhysRevLett.75.3245)):
- 🍌 ε₁ₛ = −7.127 ± 0.028 (stat) ± 0.036 (syst) eV ("attractive")
- 🍌 Γ₁ₛ = 0.97 ± 0.10 (stat) ± 0.05 (syst) eV
- 🍌 πN scattering lengths derived from them: a(π⁻p → π⁻p) = 0.0885 ± 0.0009 m_π⁻¹ and a(π⁻p → π⁰n) = −0.136 ± 0.010 m_π⁻¹

Later PSI experiments improved these numbers; not retrieved in this pass.

## Look away and look back

- **Within ps (inferred):** the π⁻ is absorbed by the proton from low orbits (π⁻p → π⁰n, or → γn). Free π⁻ decay is far slower.
- **1 s:** a neutron and photons (π⁰ → 2γ); the neutron later β-decays.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| 1s strong shift | 🍌 −7.127 ± 0.028 ± 0.036 eV | Sigg et al. 1995 |
| 1s width | 🍌 0.97 ± 0.10 ± 0.05 eV | Sigg et al. 1995 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. Turning shifts into scattering lengths needs isospin-breaking and electromagnetic corrections at the percent level. Those come from chiral EFT with low-energy constants that are themselves fitted (general; [exotic atoms](../notes/exotic-atoms.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

D. Sigg et al., PRL 75, 3245 (1995).
