# Representative isotopic composition

`isotopic_abundance` (%) on `atom-<Z>-<N>` cards is the IUPAC **representative isotopic composition**, as served by NIST SRD 144. It is the mole fraction of each isotope in commonly encountered terrestrial material, times 100. It is **not a universal constant**: natural materials vary. The uncertainty NIST prints "covers the range of probable variations of the materials as well as experimental errors". It is not a 1σ, so the cards keep it in the flag `range_unc=` and leave `unc` blank.

NUBASE2020 has its own copy of the abundances (`natural_abundance` on `nuc-` cards, see [natural-abundance](natural-abundance.md)). Its midpoint/uniform-variance convention gives a 1σ-like number. The two copies need not agree in edition or uncertainty meaning.

Source: J.S. Coursey, D.J. Schwab, J.J. Tsai, R.A. Dragoset, *Atomic Weights and Isotopic Compositions* (NIST Standard Reference Database 144). See [data/atomic/README.md](../data/atomic/README.md).
