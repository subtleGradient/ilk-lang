# Atomic energy levels (NIST ASD)

`atomic_level_energy[k]` is the energy of the k-th level of the **neutral atom** above its ground level, in ASD order. k = 1 is the ground level, at 0. `atomic_level_designation[k]` gives the level's configuration, term and J in ASD notation. At most the five lowest levels per atom are included.

The unit is cm⁻¹, the wavenumber. 1 cm⁻¹ corresponds to 1.239 841 984… × 10⁻⁴ eV, exact in the 2019 SI because h, c and e are exact. The values are kept in cm⁻¹ as ASD stores them.

Bracket conventions are the same as for ionization energies ([nist-asd-ionization-energy](nist-asd-ionization-energy.md)). ASD prints `+x` on a level that belongs to a system with an unknown offset from the ground level. The parser stops at such a level, so every k counts up from the ground state (data/atomic `parse_errors.csv` lists where it stopped).

Source: NIST Atomic Spectra Database (ver. 5.12), energy-levels form, doi:10.18434/T4W30F.
