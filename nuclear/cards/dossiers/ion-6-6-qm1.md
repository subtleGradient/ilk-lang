# ion-6-6-qm1 — C⁻ (carbon-12 anion)

Draw 2 of [seed 20261221](../samples/draws-20261221.csv) · stratum `existence` · category `anion` · p(draw) ≈ 3.0e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Carbon binds an extra electron by 1.262 eV (2p³ ⁴S₃/₂). Its electron affinity is measured to about 1 µeV, precise enough that the ¹²C–¹³C isotope shift of the electron affinity has been resolved.**

## Measured

From photodetachment microscopy (Bresteau, Drag & Blondel, [PRA 93, 013414 (2016)](https://doi.org/10.1103/PhysRevA.93.013414); via [Wikipedia, *Electron affinity (data page)*](https://en.wikipedia.org/wiki/Electron_affinity_(data_page)) (fetched 2026-12-06), which cites the primary paper given for this row):
- **¹²C:** 🍌 1.2621226(11) eV
- **¹³C:** 🍌 1.2621136(12) eV
- **Isotope shift:** ¹³C − ¹²C = −9.0(1.6) µeV (our arithmetic; uncertainties added in quadrature).

The C⁻ ground configuration is 2p³ ⁴S (general). Its half-filled p shell is why carbon binds strongly while its neighbour nitrogen does not bind at all (EA 🍋 −0.07 eV, Bratsch & Lagowski 1986, same table).

## Look away and look back

- **In vacuum:** a bound anion in its ground state cannot decay on its own, so it lasts until it collides with something or absorbs a photon whose energy exceeds the electron affinity (general).
- **In a gas or plasma:** it loses the extra electron by collisional or photo-detachment (general).

## How it's used

C⁻ is the standard injected ion in tandem accelerators and accelerator mass spectrometry (¹⁴C dating). Its isobar ¹⁴N⁻ does not form a bound anion, so the nitrogen background is suppressed at the ion source (general knowledge, not fetched).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| EA (¹²C) | 🍌 1.2621226(11) eV | Bresteau et al. 2016 |
| EA (¹³C) | 🍌 1.2621136(12) eV | Bresteau et al. 2016 |
| EA (N, for contrast) | 🍋 −0.07 eV (no bound anion) | Bratsch & Lagowski 1986 |

See [negative ions](../notes/negative-ions.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this card. It is a negative ion (one electron more than the neutral atom), and electron affinities need the many-electron atomic pipeline, which is not built ([property map](../../theory/property-map.md)).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

D. Bresteau, C. Drag & C. Blondel, PRA 93, 013414 (2016); S.G. Bratsch & J.J. Lagowski, Polyhedron 5, 1763 (1986); both via the Wikipedia electron-affinity data page.
