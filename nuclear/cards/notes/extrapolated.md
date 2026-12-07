# "Extrapolated" / `#` values in AME and NUBASE

AME2020 marks with `#` every value that is **not derived purely from experimental data**; in the mass files the `#` takes the place of the decimal point. These masses are estimated from the *Trends from the Mass Surface* (TMS). The evaluators extend the smooth behaviour of the mass surface and of its differences, such as separation energies, from measured neighbours into regions without data. Many of these nuclides have never been observed. Others have been observed but have no mass measurement.

NUBASE2020 uses the same `#` for every non-experimental quantity: excitation energies, half-lives, spins and parities, and branchings. Its paper calls the method *Trends in Neighboring Nuclei* (TNN). It also warns that TNN can fail where nuclear structure changes, for example with deformation or shape changes.

On the cards:

- such values are labelled **conventional** and carry the flag `estimated`; the map draws them with an orange outline;
- they are **not** measurements and **not** our theory's output. They are an evaluator's systematic estimate with an evaluator-assigned uncertainty;
- a derived value compared with a conventional one tests the theory against systematics, not against experiment.

Sources: AME2020 (Wang et al., Chin. Phys. C 45, 030003 (2021)) and the format header of `mass_1.mas20.txt` ("# in a place of decimal point : estimated (non-experimental) value"); F.G. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties*, Chin. Phys. C 45, 030001 (2021), section 3.1.
