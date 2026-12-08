# ion-1-0-qm1 — H⁻ (hydride anion: one proton, two electrons)

Draw 4 of [seed 20261221](../samples/draws-20261221.csv) · stratum `existence` · category `anion` · p(draw) ≈ 3.0e-2 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. H⁻ is the simplest bound three-body Coulomb system with a single bound state (electron affinity 0.754 eV). It is the dominant source of visible opacity in the Sun's photosphere and the ion that most high-power proton accelerators actually accelerate.**

## Measured

- **Electron affinity of H:** 🍌 0.754195(19) eV, by threshold photodetachment (Lykke, Murray & Lineberger, [PRA 43, 6104 (1991)](https://doi.org/10.1103/PhysRevA.43.6104); via [Wikipedia, *Electron affinity (data page)*](https://en.wikipedia.org/wiki/Electron_affinity_(data_page)) (fetched 2026-12-06), which cites the primary paper given for this row).
- **For comparison (D⁻):** 🍌 0.75467(4) eV (same table).
- **Neutral H ionization energy:** 🍊 13.598434599702(12) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), ref HDEL). The extra electron is bound 18× more weakly than the first (our arithmetic).

## Look away and look back

- **In vacuum:** a bound anion in its ground state cannot decay on its own, so it lasts until it collides with something or absorbs a photon whose energy exceeds the electron affinity (general).
- **In a gas or plasma:** it loses the extra electron by collisional or photo-detachment (general).

## Why it matters (general knowledge, not fetched)

- **Solar opacity:** H⁻ bound–free and free–free absorption dominate the Sun's visible continuum.
- **Accelerators:** H⁻ beams are injected into proton rings by stripping both electrons in a foil (charge-exchange injection), e.g. at SNS, J-PARC and CERN's Linac4.
- **Theory:** H⁻ has only one bound state, a ¹S ground state. Its binding energy is one of the most precisely computed numbers in atomic three-body theory.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| electron affinity (¹H) | 🍌 0.754195(19) eV | Lykke et al. 1991 |
| electron affinity (²H) | 🍌 0.75467(4) eV | as tabulated in the data page |

See [negative ions](../notes/negative-ions.md).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this card. It is a negative ion (one electron more than the neutral atom), and electron affinities need the many-electron atomic pipeline, which is not built ([property map](../../theory/property-map.md)).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

K.R. Lykke, K.K. Murray & W.C. Lineberger, PRA 43, 6104 (1991), via the Wikipedia electron-affinity data page; NIST ASD.
