# Natural (isotopic) abundance

NUBASE2020 gives the isotopic abundance (`IS=`, in atom %) for stable and very long-lived nuclides. It takes the values from the IUPAC isotopic-composition compilation of Meija et al. (ref. [20] in NUBASE2020).

Some elements vary in composition in nature, and IUPAC gives an interval [a, b] for them. NUBASE prints the midpoint (a+b)/2 with σ² = (b−a)²/12, the variance of a uniform distribution. A large uncertainty such as ²⁰⁸Pb's 52.4 ± 7.0 % therefore reflects **natural variability**, not a poor measurement.

The uncertainty is printed ENSDF style, in units of the last digit: `IS=98.94 6` means 98.94 ± 0.06 %. The cards convert it to absolute %.

Abundances are measured by isotope-ratio mass spectrometry, calibrated with synthetic isotope mixtures to get "absolute" ratios. The atomic-data worker's `isotopic_abundance` rows on `atom-<Z>-<N>` cards come from NIST and CIAAW and may be from a different edition than the NUBASE copy.

Source: F.G. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties*, Chin. Phys. C 45, 030001 (2021), section 2.6.
