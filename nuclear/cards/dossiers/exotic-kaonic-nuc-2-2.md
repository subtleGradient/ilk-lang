# exotic-kaonic-nuc-2-2 — kaonic helium-4 (K⁻ bound to an α particle, plus electrons)

Draw 7 of [seed 20261207](../samples/draws-20261207.csv) · stratum `existence` · category `exotic_atom` · tags `exotic_hyper` · p(draw) ≈ 3.9e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.

**Verdict: exists; made routinely by stopping K⁻ in helium. It lives only as long as the K⁻ cascades down: it is absorbed by the nucleus from the low-lying (2p/1s) orbits, far sooner than the free K⁻ lifetime of 12.4 ns.**

## Observed?

Yes. Kaonic X-ray spectroscopy:
- **KEK-PS E570** measured the 3d → 2p transition. SIDDHARTA (DAΦNE e⁺e⁻ collider, K⁻ from φ decays, silicon drift detectors, gaseous target) then found a strong-interaction shift of the 2p level of **🍌 0 ± 6 (stat) ± 2 (syst) eV**, confirming E570 ([SIDDHARTA, PLB 681, 310 (2009)](https://doi.org/10.1016/j.physletb.2009.10.052)).
- **Kaonic ³He** 2p shift: 🍌 −2 ± 2 ± 4 eV ([SIDDHARTA, PLB 697, 199 (2011)](https://doi.org/10.1016/j.physletb.2011.02.001)).
- SIDDHARTA-2 now uses kaonic ⁴He to characterise its setup for kaonic deuterium ([Sgaramella et al., Condens. Matter 9, 16 (2024)](https://doi.org/10.3390/condmat9010016)).

## The resolved puzzle

Earlier (1970s–80s) liquid-helium experiments reported a large 2p shift, of order −40 eV. This was the "kaonic helium puzzle", which E570 and SIDDHARTA resolved in favour of about 0 eV. The old values come from my memory of the review literature and were **not re-checked**. → [weird.md](../samples/weird.md) (historical).

## Look away and look back

- **Formation:** K⁻ is captured into a high orbit (n ~ 25, since √(m_K/m_e) ≈ 31; rough reasoning), sheds electrons by Auger emission, then cascades by X-rays.
- **1 ns:** almost certainly absorbed by the nucleus. Absorption from 2p is fast, but the 2p width is only a few eV or less, so the atomic lifetime is set by the cascade. No total atomic lifetime was found. Absorption K⁻ + (NN) → Λ/Σ + N + π… gives hyperfragments, Λ/Σ hyperons, pions and nucleons.
- **1 µs:** hyperons have decayed (Λ τ = 🍌 2.617(10) × 10⁻¹⁰ s, [PDG 2026](https://pdgapi.lbl.gov/summaries/S018T)); pions → muons → electrons. What remains is light nuclei (p, d, t, ³He), electrons and neutrinos.
- Free K⁻ mean life: 🍌 (1.2380 ± 0.0020) × 10⁻⁸ s ([PDG 2026](https://pdgapi.lbl.gov/summaries/S010T)). It is irrelevant in practice, because absorption wins.

## How to make one

Stop low-energy K⁻ in a helium gas or liquid target. Sources are φ → K⁺K⁻ at DAΦNE, or separated kaon beams at KEK/J-PARC.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| 2p strong-interaction shift (⁴He) | 🍌 0 ± 6 ± 2 eV | SIDDHARTA 2009 |
| 2p width | blank (not transcribed) | — |
| 2p shift (³He) | 🍌 −2 ± 2 ± 4 eV | SIDDHARTA 2011 |
| K⁻ mean life (free) | 🍌 12.380(20) ns | PDG 2026 |

## Why conventional theory finds this hard / expensive

Tag `exotic_hyper`. The K̄N interaction is dominated by the Λ(1405) resonance near threshold. Optical potentials fitted to kaonic atoms come in "shallow" (chiral) and "deep" (phenomenological) families, and both fit X-ray data. Multi-nucleon absorption is not well constrained. See [A. Gal et al., RMP 88, 035004 (2016)](https://doi.org/10.1103/RevModPhys.88.035004) (abstract only consulted). Kaonic deuterium, the clean K⁻d case, is still unmeasured; that is what SIDDHARTA-2 is for.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

SIDDHARTA, PLB 681, 310 (2009) and PLB 697, 199 (2011); F. Sgaramella et al., Condens. Matter 9, 16 (2024); PDG 2026 (K±, Λ mean lives); A. Gal et al., RMP 88, 035004 (2016).
