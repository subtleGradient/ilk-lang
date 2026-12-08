# anti-lambda-nuc-1-1 — antihypertriton (antiproton + antineutron + anti-Λ)

Draw 6 of [seed 20261209](../samples/draws-20261209.csv) · stratum `existence` · category `antimatter` · p(draw) ≈ 2.6e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This was the first antimatter hypernucleus, observed by STAR at RHIC in 2010. It decays weakly in a few hundred picoseconds.**

## Observed?

STAR, in Au+Au collisions at RHIC, reported "70 ± 17 antihypertritons and 157 ± 30 hypertritons". The (anti)hypertriton yields were similar to (anti)³He, "suggesting an equilibrium in coordinate and momentum space populations of up, down, and strange quarks and antiquarks" ([STAR, Science 328, 58 (2010)](https://doi.org/10.1126/science.1183980)).

In 2024, STAR measured the lifetimes of both antihypertriton and antihyperhydrogen-4 and compared them with their matter partners, as a matter–antimatter symmetry test ([Nature 632, 1026 (2024)](https://doi.org/10.1038/s41586-024-07823-0)). The lifetime values are not in the abstract and were **not transcribed**.

## Theoretically possible?

Yes. CPT symmetry requires the same binding and lifetime as the hypertriton. The hypertriton is very weakly bound:
- B_Λ = 🍌 0.13 ± 0.05 MeV, described as the "standard value"
- STAR measured 🍌 0.41 ± 0.12 ± 0.11 MeV

(both as quoted in [PRC 102, 064002 (2020), arXiv:2007.10122](https://arxiv.org/abs/2007.10122)). See [hypernuclei](../notes/hypernuclei.md).

## Look away and look back

- **1 ns:** mostly decayed (if τ is close to the hypertriton's ~220 ps, about 1 % survives; our arithmetic using the STAR hypertriton value τ = 🍌 221 ± 15 ± 19 ps, [PRL 128, 202301 (2022)](https://doi.org/10.1103/PhysRevLett.128.202301)). Typical products are anti-³He + π⁺, or antideuteron + antiproton + π⁺. These are the charge-conjugate channels of the hypertriton decays.
- **In matter:** the antinuclear products annihilate within nanoseconds or less (inferred).
- **1 s:** pions decayed to muons, then to positrons and neutrinos. What remains is any surviving antinuclei (only in vacuum), photons and leptons.

## How to make one

Relativistic heavy-ion collisions (RHIC, LHC), which produce matter and antimatter in near-equal amounts at midrapidity. See [antimatter production](../notes/antimatter-production.md).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| first observation | 🍌 70 ± 17 candidates | STAR 2010 |
| lifetime | measured (STAR 2024), value not transcribed | STAR 2024 |
| B_Λ | blank for the antimatter state; CPT partner values above | — |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

STAR, Science 328, 58 (2010); STAR, Nature 632, 1026 (2024); STAR, PRL 128, 202301 (2022); PRC 102, 064002 (2020).
