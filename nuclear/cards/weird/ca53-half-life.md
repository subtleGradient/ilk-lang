# ⁵³Ca half-life: 90, 230 and 461 ms

Resolves [weird.md item 21](../samples/weird.md). Card: [nuc-20-33](../dossiers/nuc-20-33.md).

## Question

Three half-lives disagree, and weird.md said "the NUBASE source was not traced". Where does 461(90) ms come from, and is any of the three a transcription error?

## Sources

**ENSDF Adopted Levels** (Balraj Singh, cut-off 28-May-2021):

```
53CA  L 0           (1/2-)            461 MS    90
53CA2 L %B-=100$ %B-N=40 10 (1983La23)
53CA cL T$from (fragment)|b(2109|g) correlated decay curve (2010Cr02). Others:
53CA2cL 230 ms {I60} (2008Ma01, (fragment)|b correlated decay curve), 90 ms
53CA3cL {I15} (1983La23 from {+53}K -> {+53}Ca |b decay curve). Half-lives
53CA4cL are very different in the three studies. Value from 2010Cr02 is
53CA5cL adopted here due to (implants)|b|g correlated decay curves, with the
53CA6cL caveat that the lower measured half-lives in 2008Ma01 and 1983La23
53CA7cL correspond to the ground state activity and not a low-lying isomer
```

**NUBASE2020.** `461 ms 90 1/2-# 14 1983 B-=100;B-n=40 10`. The only remark is on %β⁻n ("83La23=40(10)% is a lower limit"). The ENSDF-year column is 14, and the half-life equals the ENSDF adopted value.

**2010Cr02.** H.L. Crawford et al., [PRC 82, 014311 (2010)](https://doi.org/10.1103/PhysRevC.82.014311), [arXiv:1007.0032](https://arxiv.org/abs/1007.0032), §III.A: "The data were fitted with a single exponential decay, and a half-life value of 461±90 ms was extracted. This value is higher than the value (230±60 ms) obtained previously by Mantica et al. … The required γ coincidence in the present result eliminates uncertainties arising from daughter decay and background contributions … However, as noted in Ref. [22], the possibility of a second β-decaying state in 53Ca cannot be excluded." The gate is on the 2109 keV γ ray in ⁵³Sc.

**2008Ma01.** P.F. Mantica et al., [PRC 77, 014313 (2008)](https://doi.org/10.1103/PhysRevC.77.014313), [arXiv:0801.0994](https://arxiv.org/abs/0801.0994): "T1/2 = 230 ± 60 ms, is significantly longer than the value 90 ± 15 ms reported in Ref. [22]". They refitted the 1983 β-delayed-neutron curve with fixed ⁵³Ca half-lives of 90 and 230 ms: "R² … 0.952 and 0.924 for the functions that used 53Ca half-life values of 90 ms and 230 ms, respectively. The difference in R² values between the two fits is not significant". They also note: "we cannot rule out that the longer half-life measured here could result from the presence of a second β-decaying state in 53Ca."

**1983La23.** Langevin et al.: 90(15) ms, from the ⁵³K → ⁵³Ca chain, with only β-delayed neutrons recorded. The value is as quoted by ENSDF and Mantica; the primary paper was not read.

Bookkeeping notes:

- The INSPIRE abstract of 2008Ma01 prints "230(6) ms". The paper body, Table I and the conclusion all say 230 ± 60 ms, so the INSPIRE string is a metadata typo. ENSDF and weird.md both have 60, which is correct.
- weird.md's paraphrase of the FRIB abstract ("found the longer one slightly better") reverses the paper. The higher R² (0.952) belongs to the **90 ms** fit, and the authors call the difference not significant.

## Verdict

**measurement**, high confidence. All three are genuine, independent measurements with increasingly selective gates: β-n from a parent chain, then implant-β, then implant-β-γ. Both evaluations adopt the most selective one. No transcription error was found. The evaluator and both later experiments leave open a second β-decaying state, which would make the spread physical rather than an error.

Our arithmetic: 461 vs 230 differs by 231 ± 108 ms (2.1σ), and 461 vs 90 by 371 ± 91 ms (4.1σ).

## What the card data should do

- Keep the NUBASE2020/ENSDF value 461(90) ms. Add flag `discrepant_measurements` and note: "others 230(60) ms (2008Ma01), 90(15) ms (1983La23); possible second β-decaying state (2008Ma01, 2010Cr02)".
- Fix the weird.md wording about "slightly better" (the sampler owns that file).
