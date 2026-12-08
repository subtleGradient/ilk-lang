# ²⁴⁰Pu SF branch: 5.796 vs 5.769 × 10⁻⁶ %

Resolves [weird.md item 22](../samples/weird.md). Card: [nuc-94-146](../dossiers/nuc-94-146.md).

## Question

NUBASE2020 gives %SF = 5.796(39) × 10⁻⁶. The Live Chart (ENSDF) gives 5.769(39) × 10⁻⁶. The uncertainty is identical and the last two digits are swapped. Is this two evaluations or one number copied two ways?

## Sources (fetched 2026-12-06/07)

| source | exact text | cites |
|---|---|---|
| NUBASE2020, Kondev et al., [Chin. Phys. C 45, 030001 (2021)](https://doi.org/10.1088/1674-1137/abddae), Table I row for ²⁴⁰Pu (PDF from AMDC) | `6.561 ky 0.007 … 08 18Be29 D … α=100;SF=5.796e-6 39;` | **18Be29** in the decay-mode reference column |
| NUBASE2020 remark | `240 Pu D : also %SF=5.632(0.062)e-6 from T1/2(SF)=116.5(1.3) Gy in 13Sa65` | 2013Sa65 |
| NUBASE2020 ASCII `nubase_4.mas20.txt` (our `build/raw/`) | `A=100;SF=5.796e-6 39;34Si<1.3e-11` | — |
| ENSDF Adopted Levels, C. Morse, NDS 206, 359 (2025), cut-off 27-Sep-2024 (NNDC ENSDF text) | `240PU2 L %A=100$%SF=5.769E-6 39` | comment: `%SF$From 2018Be29.  Other: 5.92|*10{+-6} {I54} (1999Ka70).` |
| NSR key 2018Be29 | G. Bélier, J. Aupiais, G. Sibbens, A. Moens, D. Vanleeuw, "High-precision spontaneous fission branching-ratio measurements for ²⁴⁰,²⁴²Pu and ²⁵²Cf isotopes", [Phys. Rev. C 98, 034612 (2018)](https://doi.org/10.1103/PhysRevC.98.034612) | — |
| DDEP/LNHB Pu-240 tables (older evaluation) | "spontaneous fission with branching fraction … (5,7 (2)E-06 %)"; recommended T½(SF) = 1.15(2)·10¹¹ y | — |

The ENSDF list of T½(SF) measurements is: 1.165×10¹¹ y 13 (2013Sa65, 2013Sa68), 1.16 (2) (1991Iv01), 1.12 (2) (1989Dy01), 1.17 (3) (1988SeZY), 1.15 (3) (1984An25), 1.15 (3) (1981Bu16), 1.000 (25) (1967Fi13), 1.45 (2) (1963Ma50), 1.340 (15) (1962Wa13), 1.2 (1959Mi90).

The Bélier et al. abstract (INSPIRE, HAL hal-01897179) gives no numbers. The full text is behind an APS browser challenge, and HAL has no PDF. **We did not see the number printed in 2018Be29.**

Our arithmetic, with T½ = 6561 y: 5.769e-6 % implies T½(SF) = 1.1373 × 10¹¹ y, and 5.796e-6 % implies 1.1320 × 10¹¹ y. Both are plausible, so arithmetic cannot pick between them.

## Verdict

**transcription.** Confidence is high that this is one measured value copied two ways. Which copy is right is **unresolved**.

- Both evaluations cite the same single source (18Be29 / 2018Be29), with the same uncertainty of 39 in the last digits. Neither averages it with anything: ENSDF lists 1999Ka70 only as "Other", and NUBASE gives 13Sa65 only as "also".
- Two copies of one value cannot differ in two transposed digits unless one of them is a typo.
- Deciding which one needs Table/abstract of PRC 98, 034612 (or the authors).

## What the card data should do

- Keep showing one value, but add flag `transcription_conflict` to `nuc-94-146 branch[SF]`. Its note should say: "NUBASE2020 5.796(39)e-6 and ENSDF-2025 5.769(39)e-6 both cite Bélier 2018 (PRC 98 034612); one is a digit transposition; not checked against the paper."
- Until the paper is read, prefer neither, and keep the current NUBASE2020 value so the source stays consistent across the card. The 0.47 % difference is about 0.7σ, so no plotted conclusion depends on it.
- Whoever has APS access should read 2018Be29 and close this out.
