# Standard atomic weight (CIAAW)

The **standard atomic weight** of an element is the mean relative atomic mass of the element in normal terrestrial materials, weighted by isotopic composition. CIAAW (the IUPAC Commission on Isotopic Abundances and Atomic Weights) publishes it in one of two forms:

- **value(u)**: for example `55.845(2)`. Normal materials lie within value ± u "with great certitude". **u is not a 1σ**, so the cards put it in the flag `ciaaw_unc=` and leave `unc` blank.
- **interval [a, b]**: used for elements whose composition varies measurably in nature (H, Li, B, C, N, O, Mg, Si, S, Cl, Ar, Br, Tl, Pb). There is no single standard value. The cards give `atomic_weight[interval_lower]` and `atomic_weight[interval_upper]` and no midpoint.

`atomic_weight[abridged]` is CIAAW's abridged table: one value to five significant digits, with an uncertainty, for practical use.

Elements with no stable isotope and no characteristic terrestrial composition have no standard atomic weight. CIAAW prints "—" for them, and the cards have no row.

CIAAW notes `g` (geologically exceptional specimens), `m` (modified isotopic composition in commercial material) and `r` (range in normal material limits the precision) are kept as `ciaaw_notes=`.

Source: CIAAW standard atomic weights table (ciaaw.org), based on T. Prohaska et al., *Standard atomic weights of the elements 2021*, Pure Appl. Chem. 94, 573 (2022), with the 2024 revisions for Gd, Lu and Zr. See [data/atomic/README.md](../data/atomic/README.md).
