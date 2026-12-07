# Exotic atoms

An **exotic atom** has an electron replaced by a heavier negative particle, or a nucleus replaced by something other than a nucleus. The orbit radius scales as 1/(reduced mass), so a muon (about 207 electron masses) orbits about 200 times closer than an electron. Hadrons (π⁻, K⁻, p̄, Σ⁻) orbit close enough to **feel the strong interaction** in their lowest orbits.

| Kind | Example card | What it measures |
|---|---|---|
| muonic atom (μ⁻ + nucleus) | [exotic-muonic-nuc-1-0](../dossiers/exotic-muonic-nuc-1-0.md) (μp) | nuclear charge radius via the Lamb shift and X-ray energies |
| hadronic atom (π⁻, K⁻) | [exotic-kaonic-nuc-2-2](../dossiers/exotic-kaonic-nuc-2-2.md) (kaonic ⁴He) | strong-interaction shift and width of the lowest levels |
| antiprotonic atom | antiprotonic helium (hand list) | p̄ mass and magnetic moment (CPT tests) |
| leptonic only | positronium (e⁺e⁻), muonium (μ⁺e⁻) | pure QED tests; no nucleus |

**How they form.** The negative particle is stopped in matter and captured into a high orbit with n ≈ √(m_X/m_e), roughly the orbit that overlaps the electron cloud. It cascades down by Auger emission (ejecting electrons) and then by X-rays. Hadrons are absorbed by the nucleus from the last orbits they reach. Muons either decay (τ ≈ 2.2 µs) or are captured by the nucleus (μ⁻ p → n ν), at a rate that grows with Z.

**Card-relevant results.**
- **Kaonic ⁴He 2p shift:** 🍌 0 ± 6 ± 2 eV (SIDDHARTA). This resolved the earlier "kaonic helium puzzle" ([PLB 681, 310 (2009)](https://doi.org/10.1016/j.physletb.2009.10.052)).
- **Muonic hydrogen Lamb shift:** 🍌 49 881.88(76) GHz (Pohl et al., [Nature 466, 213 (2010)](https://doi.org/10.1038/nature09250), as quoted in [arXiv:1203.0581](https://arxiv.org/abs/1203.0581)). It gave a proton radius smaller than electronic-hydrogen and scattering values of the time, the "proton radius puzzle". A follow-up measured several 2S–2P transitions ([Antognini et al., Science 339, 417 (2013)](https://doi.org/10.1126/science.1230016)).
- **Next goal:** the 1s hyperfine splitting of μp to 1 ppm by laser excitation (CREMA; [SciPost Phys. 13, 020 (2022)](https://arxiv.org/abs/2112.00138)).

**Why conventional theory finds these hard.** Bound-state QED with finite nuclear size and polarizability (two-photon exchange) is the limiting term for muonic atoms. A chiral-perturbation-theory evaluation of proton polarizability effects in the hyperfine splitting disagrees with data-driven evaluations ([Hagelstein et al., EPJC 83, 762 (2023)](https://doi.org/10.1140/epjc/s10052-023-11866-4)). For hadronic atoms, the K̄N interaction near threshold (the Λ(1405)) and multi-nucleon absorption are the open parts. See [hypernuclei](hypernuclei.md) for the strange sector.

**Card ids:** `exotic-<kind>-nuc-<Z>-<N>` embeds the nucleus ([schema.md](../schema.md)).
