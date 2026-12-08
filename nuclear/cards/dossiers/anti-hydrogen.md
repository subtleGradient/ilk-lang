# anti-hydrogen — antihydrogen atom (antiproton + positron)

Draw 8 of [seed 20261217](../samples/draws-20261217.csv) · stratum `existence` · category `antimatter` · p(draw) ≈ 7.4e-3 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. Cold antihydrogen has been made since 2002 and trapped since 2010. Its 1S–2S transition has been measured and matches hydrogen, and in 2023 ALPHA observed it falling under gravity.**

## Observed and measured

- **First cold antihydrogen:** "Production and detection of cold anti-hydrogen atoms", ATHENA ([Amoretti et al., Nature 419, 456 (2002)](https://doi.org/10.1038/nature01096)).
- **1S–2S spectroscopy:** ALPHA, "Characterization of the 1S–2S transition in antihydrogen" ([Ahmadi et al., Nature 557, 71 (2018)](https://doi.org/10.1038/s41586-018-0017-2)). The measured frequency and its agreement with hydrogen are in the paper but were not in the abstract I retrieved, so they are **not transcribed**.
- **Gravity:** "Observation of the effect of gravity on the motion of antimatter" ([ALPHA, Anderson et al., Nature 621, 716 (2023)](https://doi.org/10.1038/s41586-023-06527-1)). Numerical results not transcribed.

## Theoretically possible?

Yes. CPT requires the same spectrum as hydrogen: H I ionization energy 🍊 13.598434599702(12) eV (NIST ASD, a QED calculation; via `data/measured/properties.csv`). The theory side's hydrogenic-1s machine gives 🍏 13.5984683 eV for the ¹H atom card `atom-1-0` ([machines](../../theory/machines.md)).

## Look away and look back

- **In a magnetic trap (ALPHA):** held for minutes or longer. Ground-state antihydrogen is stable.
- **On touching the trap wall:** annihilates. The antiproton gives pions; the positron gives 511 keV photons.

## How to make one

Mix cold antiprotons (CERN AD/ELENA) with positrons in nested Penning traps, then capture the low-field-seeking atoms in a magnetic-minimum trap (general). See [antimatter production](../notes/antimatter-production.md).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| 1S–2S frequency | measured (value not transcribed) | ALPHA 2018 |
| gravitational acceleration | measured (not transcribed) | ALPHA 2023 |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

M. Amoretti et al., Nature 419, 456 (2002); M. Ahmadi et al., Nature 557, 71 (2018); E.K. Anderson et al., Nature 621, 716 (2023).
