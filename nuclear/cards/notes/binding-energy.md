# Binding energy per nucleon (AME convention)

The cards take B/A in keV from the AME2020 `BINDING ENERGY/A` column. AME computes it from **atomic** mass excesses:

B = Z·Δ(¹H) + N·Δ(n) − Δ(Z,N),   B/A = B / A.

We checked this against the file for ⁴He, ⁵⁶Fe, ²⁰⁸Pb and ²³⁸U: the formula reproduces the tabulated column to its last printed digit.

The formula uses neutral-atom masses: Z hydrogen atoms against one atom with Z electrons. The difference in total **electron binding energy** therefore stays inside B; AME does not remove it. For heavy atoms that difference is some hundreds of keV in total. It is small next to B, but it matters in precision comparisons. A theory that predicts *nuclear* binding must account for it before a z-score means anything.

Uncertainties are 1σ from AME. `#` means estimated from systematics (see [extrapolated](extrapolated.md)). AME prints B/A = 0 for n and ¹H, and the cards omit those two rows.

Source: M. Wang et al., *The AME 2020 atomic mass evaluation (II)*, Chin. Phys. C 45, 030003 (2021).
