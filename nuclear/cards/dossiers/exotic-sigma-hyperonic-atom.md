# exotic-sigma-hyperonic-atom — Σ⁻ hyperonic atoms (a Σ⁻ orbiting a nucleus)

Draw 7 of [seed 20261214](../samples/draws-20261214.csv) · stratum `existence` · category `exotic_atom` · p(draw) ≈ 4.6e-3 (hole-boosted, B = 4)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.
(Generic card: the nucleus is unspecified. A specific atom would be `exotic-sigma-nuc-<Z>-<N>` per [schema.md](../schema.md).)

**Verdict: exists. Σ⁻ atoms form when Σ⁻ hyperons stop in matter. Their X-ray lines have been measured, including by crystal spectrometer. They live at most as long as the Σ⁻ (τ = 🍌 1.479(11) × 10⁻¹⁰ s, [PDG 2026](https://pdgapi.lbl.gov/summaries/S020T)) and are usually ended sooner by nuclear absorption in the lowest orbits.**

## Observed?

Yes. Σ⁻ atomic X-rays are a classic hadronic-atom observable. The INSPIRE record "First measurement of the X-ray emission of Σ⁻ atoms by means of a crystal diffraction spectrometer" is by Gurev, Denisov et al. (JETP Lett. 57, 400 (1993)). I did not read it, so no numbers are given. Earlier measurements with semiconductor detectors exist (general; not traced).

## What they measure

The strong-interaction shifts and widths of the lowest observable Σ⁻ orbits give the Σ–nucleus optical potential. Its sign and size, and whether Σ hyperons are bound in nuclei, are long-standing questions. They are reviewed in [A. Gal et al., RMP 88, 035004 (2016)](https://doi.org/10.1103/RevModPhys.88.035004) (abstract only consulted, so no specific claim is taken from it). See [exotic atoms](../notes/exotic-atoms.md).

## Look away and look back

- **< 1 ns:** cascade by Auger electrons and X-rays, then absorption on the nucleus (Σ⁻p → Λn conversion) or Σ⁻ decay (Σ⁻ → nπ⁻).
- **1 ns:** the products: Λ hyperfragments, nucleons, pions.
- **1 s:** light nuclei, nucleons and leptons.

## How to make one

K⁻ absorption at rest (K⁻p → Σ⁻π⁺) produces slow Σ⁻ in the target, which stop and are captured.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| X-ray energies, shifts, widths | measured (values not transcribed) | Gurev et al. 1993 and earlier |
| Σ⁻ mean life | 🍌 1.479(11) × 10⁻¹⁰ s | PDG 2026 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The ΣN interaction has strong isospin and spin dependence plus Σ–Λ conversion. Optical-potential fits to Σ⁻ atoms are ambiguous between attractive and repulsive interior potentials, and Σ hypernuclear states are mostly unbound (general, per the review literature; not verified here).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

INSPIRE: M.P. Gurev et al., JETP Lett. 57, 400 (1993); A. Gal et al., RMP 88, 035004 (2016).
