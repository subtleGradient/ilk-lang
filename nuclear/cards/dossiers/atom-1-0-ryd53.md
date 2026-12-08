# atom-1-0-ryd53 — hydrogen atom in a Rydberg state with n = 53

Draw 6 of [seed 20261206](../samples/draws-20261206.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 2.0e-5
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted. Where "Who / when" names an evaluation (NUBASE2020, ENSDF, AME2020), the value is the evaluators' adopted one; the underlying measurements were not traced unless a paper is named.

**Verdict: exists. Hydrogen Rydberg states this high are made in the lab and occur in interstellar ionized gas. Lifetime: microseconds to milliseconds depending on angular momentum, shortened further by blackbody radiation.**

## Is it real? Observed?

- **Lab:** the Merkt group (ETH Zürich) prepared hydrogen atoms in Rydberg–Stark states with n = 25–35, decelerated them, and trapped them electrostatically at about 150 mK. They followed the radiative and collisional decay for several milliseconds ([Seiler et al., J. Phys. B 49, 094006 (2016), arXiv:1704.03278](https://arxiv.org/abs/1704.03278)). I found no paper using n = 53 specifically in this pass, though the techniques work at higher n.
- **Space:** hydrogen radio recombination lines (Hnα: n+1 → n) come from ionized nebulae. The H53α line (n = 54 → 53) falls at about 42.95 GHz (computed below). I did **not** verify a specific published H53α detection in this pass.

## Theoretically possible?

Yes. It is an exact bound eigenstate of hydrogen. Conventional values from the Bohr/Schrödinger formula with reduced mass, using CODATA 2018 R∞ = 🍌 10 973 731.568 160(21) m⁻¹ and m_e/m_p = 1/1836.152 673 43 (our arithmetic, labelled *conventional*):

| Quantity | Value |
|---|---|
| binding energy R_H/n² | 🍎 39.0451 cm⁻¹ = 4.841 meV |
| transition 54 → 53 (H53α) | 🍎 42.952 GHz |
| transition 53 → 52 | 🍎 45.454 GHz |
| length scale n² a₀ (reduced-mass corrected) | 🍎 148.7 nm (the mean radius for low ℓ is about 1.5 times this) |

Fine-structure, Lamb-shift and hyperfine corrections are ignored; at this n they are far below the 4.8 meV binding energy.

## Look away and look back

- **1 ns:** still n = 53, at any ℓ.
- **1 s:** decayed. Rydberg radiative lifetimes scale as about n³ for low ℓ and n⁵ for circular states, and room-temperature blackbody radiation shortens them further. See [Rydberg atoms](../notes/rydberg-atoms.md); the scaling laws are textbook (T.F. Gallagher, *Rydberg Atoms*, CUP 1994). The atom cascades down to 1s, emitting a chain of microwave → IR → optical/UV photons. I found **no** specific measured lifetime for n = 53 hydrogen.
- **1 year:** a ground-state H atom, or H₂ if it met another H atom.
- **Fragility:** at 4.8 meV binding, a field of roughly F ≈ 1/(16 n⁴) atomic units ionizes it. That is about 40 V/cm at n = 53 (our arithmetic from the classical saddle-point formula). Stray fields and collisions matter.

## How to make one

Two-photon or three-photon laser excitation from a supersonic H beam (as in Seiler 2016). Charge exchange also works. In nature it forms by radiative recombination of protons and electrons in HII regions.

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| level energy, n = 53 | blank: no direct measurement found; conventional 39.0451 cm⁻¹ binding from R∞ (CODATA) | — |
| lifetime | blank for n = 53 | — |
| trapped-H Rydberg decay, n = 25–35 | ms timescale (values in paper) | Seiler 2016 |

## Open questions / why it's interesting

High-n hydrogen spectroscopy is a route to the Rydberg constant and the proton-radius question. The nucleus barely matters at n = 53, which makes it an almost purely QED/geometry card. See the review by [Biraben, EPJ ST 172, 109 (2009)](https://arxiv.org/abs/0809.2985).

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

- C. Seiler et al., J. Phys. B 49, 094006 (2016)
- CODATA 2018 recommended values (R∞, m_e/m_p, a₀)
- F. Biraben, EPJ Special Topics 172, 109 (2009)
