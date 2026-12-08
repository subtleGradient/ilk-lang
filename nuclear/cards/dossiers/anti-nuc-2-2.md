# anti-nuc-2-2 — antihelium-4 (anti-α: 2 antiprotons + 2 antineutrons)

Draw 10 of [seed 20261214](../samples/draws-20261214.csv) · stratum `existence` · category `antimatter` · p(draw) ≈ 5.2e-3 (hole-boosted, B = 4)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. It is the heaviest antinucleus observed, found by STAR at RHIC in 2011. By CPT it is stable in vacuum, like ⁴He, but in matter it annihilates within nanoseconds.**

## Observed?

STAR (Au+Au collisions at RHIC) reported the observation of the antimatter helium-4 nucleus, "two antiprotons and two antineutrons (baryon number B = −4)", which "has not been observed previously" ([Nature 473, 353 (2011)](https://doi.org/10.1038/nature10079)). The event count was not in the part of the abstract I read; my earlier note of "18 events" in the sampler hand list is **not verified** here.

## Theoretically possible?

Yes. CPT makes it as bound as ⁴He: B/A = 🍌 7073.9156(2) keV, i.e. 28.30 MeV in total (AME2020 via `data/measured/properties.csv`). The yield falls steeply with each added antinucleon; STAR's measured reduction factor is in the paper and was not transcribed. See [antimatter production](../notes/antimatter-production.md).

## Look away and look back

- **In vacuum:** unchanged forever (CPT partner of stable ⁴He).
- **In any detector material:** annihilates within ns (inferred), into pions plus nuclear fragments.

## How to make one

Relativistic heavy-ion collisions (RHIC, LHC) via coalescence. A cosmic-ray origin would be a striking signal; AMS-02 candidate reports exist but were not verified here.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| identification (charge −2, mass 4) | 🍌 observed | STAR 2011 |
| yield relative to anti-³He | measured (not transcribed) | STAR 2011 |
| mass, binding | blank (no direct measurement found) | — |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

STAR, Nature 473, 353 (2011).
