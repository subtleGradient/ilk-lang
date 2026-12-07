# exotic-lambda-nuc-1-1 — hypertriton (³ΛH: p + n + Λ)

Draw 3 of [seed 20261226](../samples/draws-20261226.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 2.2e-1 (boosted)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists. This is the lightest hypernucleus, and so weakly bound that the Λ orbits a deuteron at a large distance. The binding energy (0.1 to 0.4 MeV) and the lifetime (220 to 255 ps, against 262 ps for a free Λ) have been disputed for decades: the "hypertriton puzzle".**

## Measured

| Quantity | Value | Who / when |
|---|---|---|
| B_Λ ("standard", emulsion era) | 🍌 0.13 ± 0.05 MeV | as quoted in [PRC 102, 064002 (2020)](https://arxiv.org/abs/2007.10122) |
| B_Λ | 🍌 0.41 ± 0.12 ± 0.11 MeV | STAR, [Nature Phys. 16, 409 (2020)](https://doi.org/10.1038/s41567-020-0799-7), value as quoted in PRC 102, 064002 |
| B_Λ | 🍌 0.102 ± 0.063 ± 0.067 MeV | ALICE, [PRL 131, 102302 (2023)](https://doi.org/10.1103/PhysRevLett.131.102302) |
| lifetime τ | 🍌 221 ± 15 ± 19 ps | STAR, [PRL 128, 202301 (2022)](https://doi.org/10.1103/PhysRevLett.128.202301) |
| lifetime τ | 🍌 253 ± 11 ± 6 ps | ALICE 2023 |

- **ALICE's reading:** its values "are compatible with predictions from effective field theories and confirm that the ³ΛH structure is consistent with a weakly bound system".
- **Comparison:** the free Λ lifetime is Λ τ = 🍌 2.617(10) × 10⁻¹⁰ s ([PDG 2026](https://pdgapi.lbl.gov/summaries/S018T)), i.e. 262 ps.
- **Spread:** the STAR and ALICE binding energies differ by 1.6σ (our arithmetic, quadrature of all errors).

## Look away and look back

- **1 ns:** about 2 % remains (our arithmetic with the ALICE τ).
- **Decay products:** mesonic weak decays such as ³ΛH → ³He + π⁻ (the ALICE channel) or d + p + π⁻.

## How to make one

- **Emulsion era:** K⁻ absorption in emulsion (1950s; sampler status "observed 1950s", first paper not traced).
- **Today:** heavy-ion collisions at RHIC and the LHC, which also make the antihypertriton ([anti-lambda-nuc-1-1](anti-lambda-nuc-1-1.md)).

## Why theory finds this hard (not tagged expensive)

The ΛN interaction is poorly known: there is little scattering data. A binding of 0.1 MeV is a tiny difference between large kinetic and potential energies. Charge-symmetry-breaking effects and three-body ΛNN forces matter at this level ([hypernuclei](../notes/hypernuclei.md)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

STAR, Nature Phys. 16, 409 (2020) and PRL 128, 202301 (2022); ALICE, PRL 131, 102302 (2023); PRC 102, 064002 (2020); PDG 2026.
