# exotic-lambda-lambda-nuc-2-2 — double-Λ helium-6 (ΛΛ⁶He: 2 protons, 2 neutrons, 2 Λ hyperons), the "Nagara event"

Draw 10 of [seed 20261206](../samples/draws-20261206.csv) · stratum `existence` · category `hypernucleus` · tags `exotic_hyper` · p(draw) ≈ 3.7e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.
(Earlier sampler ids for this card were `exotic-hyp-LL-2-4` and `exotic-hyp-LL-2-2`. It now follows [schema.md](../schema.md): `exotic-<hyperons>-nuc-<Z>-<N>`, with the nucleon core embedded as a nuc id.)

**Verdict: exists. It rests on one uniquely identified emulsion event (KEK E373, 2001). It decays weakly, so its lifetime should be of order 10⁻¹⁰ s, but no lifetime has been measured.**

## Observed?

Yes. Takahashi et al. found a double-hyperfragment event in the KEK-PS E373 hybrid-emulsion experiment. They identified it uniquely as the sequential decay of ΛΛ⁶He produced by Ξ⁻ capture at rest. They obtained ΔB_ΛΛ = 🍌 1.01 ± 0.20 (+0.18 −0.11) MeV and concluded that "the Λ–Λ interaction is weakly attractive" ([Takahashi et al., PRL 87, 212502 (2001)](https://doi.org/10.1103/PhysRevLett.87.212502)).

**Revised values:** B_ΛΛ = 🍌 6.91 ± 0.16 MeV and ΔB_ΛΛ = 🍌 0.67 ± 0.17 MeV. The revision comes from a change in the PDG Ξ⁻ mass ([E373, Ahn et al., PRC 88, 014003 (2013)](https://doi.org/10.1103/PhysRevC.88.014003)). Here ΔB_ΛΛ is the binding beyond twice the single-Λ binding in ⁵ΛHe.

More double-Λ events have come from J-PARC E07, for example a ΛΛBe event ([Ekawa et al., PTEP 2019, 021D02](https://doi.org/10.1093/ptep/pty149)).

## Theoretically possible?

Yes, and it is the reference system for the ΛΛ interaction. A commonly drawn consequence: ΛΛ⁶He decays weakly rather than strongly, which constrains a deeply bound H-dibaryon (uuddss). If one existed below the ΛΛ threshold by more than B_ΛΛ, ΛΛ⁶He would fall apart strongly into H + ⁴He. I state this argument from general knowledge and did not re-check it in the cited papers. See [hypernuclei](../notes/hypernuclei.md).

## Look away and look back

- **1 ns:** almost certainly decayed. The free Λ has τ = 🍌 2.617(10) × 10⁻¹⁰ s ([PDG 2026 API](https://pdgapi.lbl.gov/summaries/S018T)), and light hypernuclei have similar lifetimes. The ΛΛ⁶He lifetime itself is **blank**. The Nagara event shows a sequential weak decay, first to a single-Λ hypernucleus, then to ordinary nuclei and pions (the specific daughters are in Takahashi 2001 and were not transcribed).
- **1 s, 1 year:** ordinary light nuclei (He, H isotopes), with pions turned into muons, electrons and neutrinos.

## How to make one

Ξ⁻ hyperons from (K⁻,K⁺) reactions are stopped in nuclear emulsion. Ξ⁻ capture on a light emulsion nucleus (C, N, O) converts Ξ⁻p into ΛΛ, and a ΛΛ hyperfragment is emitted. Emulsion scanning (now machine-learning assisted at J-PARC E07) finds the event topology.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| B_ΛΛ | 🍌 6.91 ± 0.16 MeV | Ahn et al. (E373) 2013 |
| ΔB_ΛΛ | 🍌 0.67 ± 0.17 MeV (2013); originally 1.01 ± 0.20 (+0.18 −0.11) MeV (2001) | Ahn et al. (E373) 2013; Takahashi 2001 |
| number of events | 1 (uniquely identified) | Takahashi et al. 2001 |
| lifetime | blank | — |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The ΛΛ interaction is known almost only from this single number. Lattice QCD (HAL QCD) and chiral EFT for S = −2 baryon–baryon interactions carry large uncertainties. Few-body calculations of ΛΛ⁶He need ΛN, ΛΛ and Ξ N–ΛΛ coupling inputs that are themselves poorly constrained. See the review by [A. Gal et al., RMP 88, 035004 (2016)](https://doi.org/10.1103/RevModPhys.88.035004). I read the abstract only and have no specific numerical claims from it.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

H. Takahashi et al., PRL 87, 212502 (2001); J.K. Ahn et al. (E373), PRC 88, 014003 (2013); H. Ekawa et al. (J-PARC E07), PTEP 2019, 021D02; PDG 2026 (Λ mean life); A. Gal et al., RMP 88, 035004 (2016).
