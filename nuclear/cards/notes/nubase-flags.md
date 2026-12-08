# NUBASE2020 bookkeeping fields

- `ensdf_year`: year of the ENSDF archival file NUBASE consulted for the nuclide. NUBASE prints two digits; the cards expand 50–99 to 19xx and 00–49 to 20xx. A blank in NUBASE means no ENSDF information was available.
- `nubase_existence_code`: `EU` (existence under discussion) or `RN` (reported non-existent). When existence is strongly doubted or disproved, NUBASE prints `non-exist` instead of a mass excess and excitation energy. The cards keep that text as `mass_excess_status` or `excitation_energy_status`.
- `order_uncertain` / `order_reversed`: see [isomers-and-states](isomers-and-states.md).

Source: F.G. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties*, Chin. Phys. C 45, 030001 (2021), Explanation of Table I.
