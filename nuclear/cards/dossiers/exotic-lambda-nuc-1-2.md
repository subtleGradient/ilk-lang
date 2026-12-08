# exotic-lambda-nuc-1-2 — hyperhydrogen-4 (⁴ΛH: 1 proton, 2 neutrons, 1 Λ)

Draw 13 of [seed 20261206](../samples/draws-20261206.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 6.1e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.
(Earlier sampler ids were `exotic-hyp-L-1-3` and `exotic-hyp-L-1-2`; now in [schema.md](../schema.md) form.)

**Verdict: exists and is well measured. Lifetime τ = 🍌 218 ± 6 ± 13 ps, shorter than the free Λ's 261.7 ps. It is the anchor of the A = 4 charge-symmetry-breaking puzzle.**

## Observed?

Yes. It has been known since the emulsion era; the first observation was not traced in this pass. Modern measurements:
- **MAMI (A1), decay-pion spectroscopy:** a monochromatic π⁻ peak at p_π ≈ 133 MeV/c from stopped ⁴ΛH → ⁴He + π⁻, giving **B_Λ = 🍌 2.12 ± 0.01 (stat) ± 0.09 (syst) MeV** ([Esser et al., PRL 114, 232501 (2015)](https://doi.org/10.1103/PhysRevLett.114.232501)).
- **STAR, Au+Au at √s_NN = 3 GeV:** **B_Λ(⁴ΛH) = 🍌 2.24 ± 0.02 ± 0.04 MeV** and B_Λ(⁴ΛHe) = 🍌 2.39 ± 0.05 ± 0.05 MeV. The ground-state charge-symmetry breaking (CSB) is **🍌 0.15 ± 0.05 ± 0.04 MeV**; in the 1⁺ excited states it is **🍌 −0.17 ± 0.05 ± 0.04 MeV** ([STAR, arXiv:2606.06873 (2026)](https://arxiv.org/abs/2606.06873), preprint).
- **J-PARC E13:** ⁴ΛHe 1⁺→0⁺ γ-ray spacing of 🍌 1406 ± 2 ± 2 keV. Compared with ⁴ΛH, this shows CSB that is large in the 0⁺ state and vanishingly small in 1⁺, i.e. spin-dependent ([Yamamoto et al., PRL 115, 222501 (2015)](https://doi.org/10.1103/PhysRevLett.115.222501)).
- **Lifetime (STAR):** τ(⁴ΛH) = 🍌 218 ± 6 ± 13 ps, alongside τ(³ΛH) = 🍌 221 ± 15 ± 19 ps ([STAR, PRL 128, 202301 (2022)](https://doi.org/10.1103/PhysRevLett.128.202301)).
- **Antimatter partner:** antihyperhydrogen-4 (Λ̄ + p̄ + 2n̄) was observed by STAR, with 15.6 candidates over an estimated background of 6.4 ([Nature 632, 1026 (2024)](https://doi.org/10.1038/s41586-024-07823-0)).

## Look away and look back

- **1 ns:** τ = 218 ps, so e^(−1000/218) ≈ 1 % survives (our arithmetic). The rest has decayed weakly, for example to ⁴He + π⁻ (the MAMI signature) or other mesonic and non-mesonic channels. Branching ratios were not transcribed.
- **1 s:** the π⁻ has decayed (τ ≈ 26 ns) to μ⁻, and the μ⁻ to e⁻ + ν's (τ ≈ 2.2 µs). These are standard PDG values; only the Λ value was re-fetched for this card. What remains is ⁴He (or fragments) plus leptons.
- **1 year:** stable ⁴He (or p, d, t fragments from non-mesonic decay; t then β-decays with 12.32 y).

## How to make one

- (e,e′K⁺) on ⁹Be produces hyperfragments that stop in the target (MAMI).
- Heavy-ion collisions at a few GeV (STAR fixed target).
- (K⁻,π⁻) or (π⁺,K⁺) on ⁴He or Li targets; E13 used ⁴He(K⁻,π⁻) for the ⁴ΛHe mirror.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| B_Λ (0⁺) | 🍌 2.12 ± 0.01 ± 0.09 MeV (MAMI); 2.24 ± 0.02 ± 0.04 MeV (STAR) | Esser 2015; STAR 2026 |
| lifetime | 🍌 218 ± 6 ± 13 ps | STAR 2022 |
| CSB ΔB_Λ(0⁺) vs ⁴ΛHe | 🍌 0.15 ± 0.05 ± 0.04 MeV (STAR 2026); earlier compilation 230 ± 90 keV | STAR 2026; [Gazda & Gal, NPA 954, 161 (2016)](https://doi.org/10.1016/j.nuclphysa.2016.05.015) |
| CSB ΔB_Λ(1⁺) | 🍌 −0.17 ± 0.05 ± 0.04 MeV | STAR 2026 |
| Jπ | 0⁺ ground, 1⁺ excited | E13; STAR |

## Open questions / why it's interesting

- **CSB:** the Λ-binding difference between mirrors is about 150–230 keV, and it changes sign between the 0⁺ and 1⁺ states (STAR 2026). E13 instead found the 1⁺ CSB "vanishingly small". I gathered no sourced comparison with ordinary mirror nuclei. → [weird.md](../samples/weird.md)
- **Lifetime:** 218 ps is about 17 % below the free Λ (261.7 ± 1.0 ps, [PDG 2026](https://pdgapi.lbl.gov/summaries/S018T)). The related hypertriton "lifetime puzzle" (ALICE vs STAR) is discussed in [PLB 811, 135916 (2020), arXiv:2006.16718](https://arxiv.org/abs/2006.16718) (authors not transcribed).

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The ΛN interaction comes from a few hundred scattering events plus hypernuclear data. CSB enters via Λ–Σ⁰ mixing. Gazda & Gal's ab initio no-core shell model with leading-order chiral EFT YN forces plus a CSB Λ–Σ⁰ mixing vertex reproduced the 0⁺/1⁺ pattern ([PRL 116, 122501 (2016)](https://doi.org/10.1103/PhysRevLett.116.122501)). Results depend on the order of the chiral YN force, and ΛNN three-body forces are poorly constrained. The same three-body forces drive the neutron-star "hyperon puzzle" ([Lonardoni et al., PRL 114, 092301 (2015)](https://doi.org/10.1103/PhysRevLett.114.092301)).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

A. Esser et al. (A1), PRL 114, 232501 (2015); T.O. Yamamoto et al. (J-PARC E13), PRL 115, 222501 (2015); STAR, PRL 128, 202301 (2022); STAR, Nature 632, 1026 (2024); STAR, arXiv:2606.06873 (2026); D. Gazda & A. Gal, PRL 116, 122501 and NPA 954, 161 (2016); arXiv:2006.16718 = PLB 811, 135916 (2020); D. Lonardoni et al., PRL 114, 092301 (2015); PDG 2026.
