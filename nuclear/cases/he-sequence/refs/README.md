# He-sequence ground-state thresholds

Source: Kramida, Ralchenko, Reader and NIST ASD Team, [Atomic Spectra Database](https://doi.org/10.18434/T4W30F), **v5.12**, accessed 2026-12-06. Both rows give the positive energy to remove **one** electron from 1s² ¹S₀, leaving the next ion in 1s ²S₁/₂. The parentheses in both raw records mark theoretical values; neither threshold is an independent experimental measurement.

| Ground-state channel | ASD energy (eV) | ASD uncertainty (eV) | Stored energy (cm⁻¹) | ASD uncertainty (cm⁻¹) |
|---|---:|---:|---:|---:|
| ⁷Li⁺ → ⁷Li²⁺ + e⁻ | 75.6400970 | 0.0000012 | 610078.5260 | 0.0097 |
| ⁹Be²⁺ → ⁹Be³⁺ + e⁻ | 153.896205 | 0.000004 | 1241256.601 | 0.031 |

**Isotopes and evaluation.** The ionization-energy CSV uses element names without mass numbers. ASD's [Li II levels](https://physics.nist.gov/cgi-bin/ASD/energy1.pl?spectrum=Li+II&units=0&format=0&output=0&page_size=500&multiplet_ordered=0&conf_out=on&term_out=on&level_out=on&unc_out=1&biblio=on) and [Be III levels](https://physics.nist.gov/cgi-bin/ASD/energy1.pl?spectrum=Be+III&units=0&format=0&output=0&page_size=500&multiplet_ordered=0&conf_out=on&term_out=on&level_out=on&unc_out=1&biblio=on) identify the bound-state data as ⁷Li and ⁹Be respectively and give the matching Drake limits. The level notes date Kramida’s preparation to October 2023 for v5.11 (released 5 December 2023), using the theoretical limits as anchors for experimental excited-state data. That procedure does not make the limits experimental. No isotope shift to another isotope or to infinite nuclear mass was applied here.

**Adjustment and uncertainty.** These are ASD's explicit absolute uncertainties. The [GSIE documentation](https://physics.nist.gov/PhysRefData/ASD/Html/iehelp.html#IEUNC) does not give a row-specific coverage factor or confidence level. ASD stores cm⁻¹; it combines any conversion-factor uncertainty in quadrature and rounds the converted output. The [release history](https://physics.nist.gov/PhysRefData/ASD/Html/verhist.shtml) identifies the v5.12 energy-conversion constants as the **2022 CODATA adjustment**. This dates the unit conversion, not Drake's atomic calculation. No additional adjustment made here; a row-specific reanalysis of the 1988 thresholds with newer nuclear parameters was not verified.

### Reproduce the raw exports

Hash the response body, retaining the NIST quoting, trailing commas and final LF. The live endpoint has no edition selector; use the snapshots if NIST changes the database.

| Raw response | Exact query | SHA-256 |
|---|---|---|
| [eV snapshot](asd-5.12-eV.csv) | [NIST CSV, units=1](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Li+II%2CBe+III&units=1&format=2&order=0&at_num_out=on&sp_name_out=on&level_out=on&e_out=0&unc_out=on&biblio=on) | `6c1214e1c555b93e81bbb4510c316c4a74ee07a17ad1875b814432ac778ea2a9` |
| [cm⁻¹ snapshot](asd-5.12-cm.csv) | [NIST CSV, units=0](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Li+II%2CBe+III&units=0&format=2&order=0&at_num_out=on&sp_name_out=on&level_out=on&e_out=0&unc_out=on&biblio=on) | `cf903515129206de51bed34b04febeaa72af143e78480ec5064c0a5967ce4eaf` |

### Theory references and cost

- **Theory underlying both thresholds:** ASD reference L10054 is G. W. F. Drake, [*Theoretical energies for the n = 1 and 2 states of the helium isoelectronic sequence up to Z = 100*](https://doi.org/10.1139/p88-100), *Can. J. Phys.* **66**, 586–611 (1988). It combines precision nonrelativistic variational calculations with relativistic and QED corrections. This is the source behind the ASD rows, not independent corroboration.
- **Independent nonrelativistic calculation:** H. Nakashima and H. Nakatsuji, [*Solving the Schrödinger equation for helium atom and its isoelectronic ions with the free iterative complement interaction (ICI) method*](https://doi.org/10.1063/1.2801981), *J. Chem. Phys.* **127**, 224104 (2007). The variational calculations cover Z = 1–10, including both ions. These are Schrödinger ground-state energies, not physical isotope-specific ionization thresholds. No per-ion CPU time, memory figure, or hardware benchmark was verified for either paper.
- **Conventional second-order coefficient:** for the signed ground-state total energy of the nonrelativistic point-Coulomb, infinite-nuclear-mass system, the Z⁰ coefficient in Hartree (order 1/Z² in the Z²-scaled energy) is **−0.1576664294691509410566793**. See J. C. López Vieyra and A. V. Turbiner, [*On 1/Z expansion for two-electron systems*, v3, Note added I](https://arxiv.org/html/1309.2707v3), quoting C. Schwartz's direct calculation (private communication, 22 September 2013). The earlier published series is J. D. Baker et al., [*Phys. Rev. A* **41**, 1247 (1990)](https://doi.org/10.1103/PhysRevA.41.1247). Note added II identifies **476 basis terms and 58-digit arithmetic** for Baker et al.'s expansion; that is a workload descriptor for the coefficient calculation, not a runtime for either ion's threshold.
