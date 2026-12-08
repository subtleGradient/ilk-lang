# Ionization energy (NIST ASD)

The **ionization energy** (IE) of an atom or ion is the minimum energy needed to remove one electron. It takes the system from its ground level to the ground level of the next ion. On `atom-<Z>` cards, `ionization_energy[n]` is the n-th ionization: it belongs to the spectrum with charge n−1, so n = 1 is the neutral atom (for iron, Fe I). On `ion-<Z>-q<c>` cards, `ionization_energy[1]` is the ionization of that ion. It is the same number as `atom-<Z>:ionization_energy[c+1]` and is stored once; see [card-ids](card-ids.md) and the alias table.

NIST evaluates IEs from the limits of Rydberg series, from photoionization and other experiments, or by calculation. ASD prints the kind of value with brackets, and the cards keep the brackets in `raw`:

| ASD printing | meaning (ASD help) | card label |
|---|---|---|
| `7.9024681` | from evaluated experimental data | measured |
| `[5.4702]` | "interpolation, extrapolation, or other semi-empirical procedure relying on some known experimental values" | conventional, flag `semiempirical` |
| `(13.598434599702)` | "ab-initio calculation, or … otherwise not derived from evaluated experimental data" | conventional, flag `theoretical` |

Caveat: ASD's "theoretical" class includes QED-grade values for hydrogen-like and helium-like ions. These are more accurate than any experiment, yet our labels call them *conventional*, because they are not experimental. Compare `nuclear/data/refs.toml` for H and He.

ASD stores IEs in cm⁻¹. The eV values are ASD's conversion, which adds the conversion-factor uncertainty in quadrature. A blank ASD uncertainty means "not given". The cards leave `unc` blank and set the flag `unc_unknown`; we estimate nothing.

Source: A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team, NIST Atomic Spectra Database (ver. 5.12), 2024, doi:10.18434/T4W30F, ionization-energies form. Retrieval details: [data/atomic/README.md](../data/atomic/README.md).
