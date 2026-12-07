# nuc-8-8-L1 — oxygen-16, first excited 0⁺ state (6.049 MeV)

Draw 10 of [seed 20261207](../samples/draws-20261207.csv) · stratum **`expensive`** · subclass `cluster_state` · p(draw) ≈ 6.7e-3
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.
(Id per [schema.md](../schema.md): `-L1` is ENSDF adopted level 1; the sampler's first id was `nuc-8-8-x6049`.)

**Verdict: exists; well known since early nuclear spectroscopy. T½ = 🍌 67(5) ps. Because it is 0⁺ → 0⁺, it cannot emit a single γ ray and decays by e⁺e⁻ pair emission (E0). Lattice EFT pictures it as a square of four α clusters.**

## Observed?

Yes, a long-established state. The evaluated value is E* = 🍌 6049.4(10) keV, Jπ = 0⁺₂, T½ = 🍌 67(5) ps ([ENSDF via IAEA Live Chart levels](https://nds.iaea.org/relnsd/v1/data?fields=levels&nuclides=16o), evaluators Kelley, Tilley, Weller & Cheves, cut-off 1992-12-31). The first observation was not traced in this pass.

## Look away and look back

- **1 ps:** mostly still excited (T½ = 67 ps).
- **1 ns:** decayed to the ¹⁶O ground state by internal pair formation. 6049 keV is above the 1022 keV threshold. Internal conversion is negligible for this light, low-Z atom (generic).
- **1 s, 1 year:** stable ¹⁶O, with the positron annihilated into two 511 keV photons.

## How to make one

- **Inelastic scattering:** ¹⁶O(e,e′), (p,p′), (α,α′).
- **Reactions:** ¹⁵N(p,γ) or ¹²C(α,…) routes.
- **β decay:** ¹⁶N β⁻ populates ¹⁶O excited states. Feeding to the 0⁺₂ specifically was not checked.
- In stars it appears in helium burning: ¹²C(α,γ)¹⁶O proceeds through ¹⁶O structure, including the subthreshold states (generic).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| E* | 🍌 6049.4(10) keV | ENSDF (Live Chart) |
| T½ | 🍌 67(5) ps | ENSDF (Live Chart) |
| Jπ | 🍌 0⁺ | ENSDF |
| E0 strength ρ² | blank (not gathered) | — |
| next level | 🍌 3⁻ at 6129.89(4) keV, T½ 18.4(5) ps, μ = 1.668(12) μN | ENSDF (Live Chart) |

## Why conventional theory finds this hard / expensive

Subclass `cluster_state`.
- **Shell model:** the 0⁺₂ state is a 4-particle–4-hole excitation across the p–sd gap. In harmonic-oscillator-basis methods (no-core shell model), such states converge very slowly and need very large model spaces. This is a widely stated difficulty; I did not gather a specific source in this pass.
- **Lattice EFT** (Epelbaum et al.) reproduced the even-parity spectrum, EM properties and transition rates. In that calculation the ground state is "a tetrahedral configuration of alpha clusters" and the first excited 0⁺ has "a square configuration of alpha clusters" ([Epelbaum et al., PRL 112, 102501 (2014)](https://doi.org/10.1103/PhysRevLett.112.102501)). The same collaboration did the first ab initio Hoyle-state calculation ([PRL 106, 192501 (2011)](https://doi.org/10.1103/PhysRevLett.106.192501)). Both are supercomputer Monte Carlo calculations.
- This is a natural target for a geometric theory, since the conventional answer is literally geometric: tetrahedron versus square.

## Theory (Binyamin's asymmetric metric/continuum mechanics): not yet derived

> Placeholder; another worker owns this section. See [../../theory/](../../theory/).

## Sources

ENSDF evaluation of A = 16 (Tilley, Weller et al.) via the IAEA Live Chart API; E. Epelbaum et al., PRL 112, 102501 (2014) and PRL 106, 192501 (2011).
