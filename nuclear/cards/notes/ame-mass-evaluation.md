# How the AME masses are obtained

**Source:** M. Wang, W.J. Huang, F.G. Kondev, G. Audi, S. Naimi, *The AME 2020 atomic mass evaluation (II)*, Chin. Phys. C 45, 030003 (2021); W.J. Huang et al., *(I)*, Chin. Phys. C 45, 030002 (2021). Files `mass_1.mas20.txt`, `rct1.mas20.txt` and `rct2_1.mas20.txt` come from the IAEA AMDC mirror and are pinned by SHA-256 in `build/measured.py`.

The Atomic Mass Evaluation does not simply copy mass measurements. It collects every experimental datum that constrains masses and adjusts them all together by least squares. The data come in two kinds:

- **direct mass measurements**: Penning traps (see [penning-trap-mass](penning-trap-mass.md)), storage rings and multi-reflection time-of-flight spectrometers. These measure an ion's mass relative to a reference ion.
- **energy relations between nuclides**: reaction Q-values such as (n,γ), (p,γ), (p,n) and (d,p), and decay energies from α, β and proton emission. Each one ties the mass of one nuclide to the masses of others.

Together these form a network. An adjusted mass can rest mostly on a direct measurement, mostly on a chain of Q-values, or on both. So **"measured" on a card means "derived from experimental data by the AME evaluators"**, not "someone weighed this nuclide".

What the tables give:

- **Mass excess** Δ = (M − A·u)c² in keV. M is the **neutral atomic** mass (electrons included), and u is 1/12 of the mass of a ¹²C atom, so ¹²C has Δ = 0 exactly, by definition.
- **Atomic mass** in micro-u. The file prints the integer part separately: `12 000000.0` means 12 000 000 µu.
- **Uncertainties** are one standard deviation.
- **`#`**: the value is not derived purely from experimental data. It is estimated at least partly from the *Trends from the Mass Surface* (TMS), the smooth systematics of the mass surface. See [extrapolated](extrapolated.md). Cards label these values **conventional**.

The cards take separation energies and Q-values from the `rct` files, not by subtracting two masses. AME computes the `rct` values from the adjusted masses *including the correlations between them*, and plain subtraction would overstate the uncertainty when two masses are correlated. See [separation-energies](separation-energies.md) and [q-values](q-values.md).
