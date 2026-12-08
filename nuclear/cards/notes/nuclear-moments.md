# Nuclear moments: magnetic dipole μ and electric quadrupole Q

A nucleus with spin I ≥ 1/2 has a **magnetic dipole moment μ** (unit: nuclear magneton μN). With I ≥ 1 it also has a **spectroscopic electric quadrupole moment Q** (unit: barn, 1 b = 100 fm²). Q > 0 means prolate (cigar-like) in the laboratory frame, Q < 0 oblate. Spin-0 states (all even-even ground states) have neither.

**How they are measured.**

| Method | Typical use |
|---|---|
| atomic hyperfine structure by laser spectroscopy (collinear, in-source, resonance ionization) | radioactive ground states and long-lived isomers. Gives μ and Q together with the change in charge radius ([charge radius](charge-radius.md)) |
| NMR / atomic-beam magnetic resonance, β-NMR | stable and β-emitting nuclei |
| time-differential perturbed angular distributions (TDPAD), g-factor methods | short-lived isomers (ns–µs) |
| muonic X-rays, Mössbauer, Coulomb excitation | special cases; Coulomb excitation gives Q of excited states via reorientation |

Q always depends on a calculated electric field gradient at the nucleus, so changes in atomic or molecular theory can rescale whole sets of Q values.

**On the cards.** Values come from ENSDF via the IAEA Live Chart (`magnetic_dipole`, `electric_quadrupole`; [ensdf-livechart](ensdf-livechart.md)). Examples:

| Card | Moments |
|---|---|
| [¹⁹⁸Pb 12⁺ isomer](../dossiers/nuc-82-116.md) | μ = 🍌 −1.86(2) μN, Q = 🍌 +0.75(5) b |
| [²⁴²Am](../dossiers/nuc-95-147-m2.md) ground state | μ = 🍌 +0.3854(17) μN, Q = 🍌 −2.44(3) b |
| [⁹⁴Rb](../dossiers/nuc-37-57.md) | μ = 🍌 +1.4981(18) μN |
| [⁸B](../dossiers/nuc-5-3.md) | μ = 🍌 +1.0355(3) μN |

**What the numbers say.** μ of an odd-A nucleus is dominated by the odd nucleon's orbit and spin. The Schmidt limits are the single-particle extremes (🍎 single-particle shell model). Real values sit between them because of core polarisation and meson-exchange currents. Large |Q| means deformation. Isomer moments test orbit assignments directly, but they are blank for most isomers on these cards (e.g. ⁹³ᵐTc, ¹⁵⁵ᵐGd).

**Theory status here.** A theory machine `odd-block-moment` (rank 5 in [machines.md](../../theory/machines.md)) is specified but not built, so there are no 🍏 moments yet.

Related: [spin-parity](spin-parity.md), [isomers and states](isomers-and-states.md).
