# Highly charged ions (HCI)

An ion card `ion-<Z>-<N>-q<c>` is the nucleus (Z,N) with Z − c electrons. Its atomic properties depend mainly on the **number of electrons**, so ions with the same electron count form an **isoelectronic sequence**. NIST ASD names each sequence after the neutral atom with that electron count: Sr X is "Cu-like", Bi XXX is "Xe-like".

**Ionization energies** come from [NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html) ([nist-asd-ionization-energy](nist-asd-ionization-energy.md)). The brackets in ASD carry the provenance:

| ASD print | Fruit | Example from cards |
|---|---|---|
| plain | 🍌 | Sr X: 177.30 ± 0.06 eV |
| `[ ]` | 🍋 | Sr IX: [158.33 ± 0.25] eV |
| `( )` | 🍊 | Bi XXX: (1060 ± 50) eV; Nd VII: (99 ± 5) eV; Dy XI: (192 ± 10) eV; Ce XXI: (579 ± 4) eV |

Most mid-charge-state ions of heavy elements have only 🍊 theoretical values. Those charge states are a large measurement gap.

**Orbital reordering.** As charge grows, the order in which electrons are removed changes. NIST's ground configurations for Xe-like Nd⁶⁺ (4f²5p⁴) and Xe-like Bi²⁹⁺ (4d¹⁰4f⁸), and the 4f⁸ configuration of Dy¹⁰⁺, show 4f binding more tightly than 5p and 5s. These configurations are theoretical, so they are 🍊. Level crossings like these are where HCI optical-clock proposals look; that is general context, with no specific proposal verified.

**How they are made.**
- **EBIT/EBIS:** a dense electron beam strips ions trapped in its space charge. The highest charge reached is set by the electron energy relative to the ionization energy.
- **ECR ion sources.**
- **Foil or gas stripping** of fast beams.
- **Laser-produced plasmas.**
- **Storage rings** (e.g. GSI ESR) keep bare or few-electron heavy ions for days. Bare ¹⁶³Dy⁶⁶⁺ there undergoes bound-state β⁻ decay with T½ = 🍌 47 ± 5 d, although neutral ¹⁶³Dy is stable ([Jung et al., PRL 69, 2164 (1992)](https://doi.org/10.1103/PhysRevLett.69.2164)). Ionization can change nuclear decay.

**Lifetime of an ion card.** The nucleus decays as usual (unless, as above, ionization changes it). The *ion* survives until it captures electrons by charge exchange. That depends on vacuum pressure and is not a property of the ion alone.
