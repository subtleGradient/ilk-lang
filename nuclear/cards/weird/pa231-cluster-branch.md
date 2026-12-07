# ²³¹Pa cluster decay: ²⁴Ne branch 2.2× between experiments, and the single ²³F event

Partly resolves [weird.md item 2](../samples/weird.md). Card: [nuc-91-140](../dossiers/nuc-91-140.md).

## Question

Why do the two ²⁴Ne branching measurements differ by 2.2×, and how should the one ²³F event be read?

## Sources

**Price et al., "Emission of F-23 and Ne-24 in cluster radioactivity of Pa-231",** [PRC 46, 1939 (1992)](https://doi.org/10.1103/PhysRevC.46.1939). Full abstract via INSPIRE: "Using a track-recording phosphate glass detector with a standard deviation σZ=0.23 charge unit, we collected ∼2100 tracks … Of these, 1348 survived cuts … All but one of them are consistent with Ne24, and our measured branching ratio, B(Ne/α)=(13.4±1.7)×10−12, for an alpha-decay half-life for Pa231 of 3.28×104 yr. This value of B is a factor of 2.2 greater than was determined by Tretyakova et al., who observed 252 Ne decays. We identify one event as F23 … B(Ne/F)=1347−940+6440, the 1σ limits being governed by inverse Poisson statistics. Published models predict lower values of B(Ne/F), ranging from 3 to 400. Our event, if its 4σ deviation from Ne is regarded as sufficient evidence for F, would be the first example of emission of an odd-Z cluster…"

**ENSDF Adopted Levels** (Singh, Tuli, Browne, NDS 185, 560 (2022), cut-off 31-Aug-2022):

```
231PA  L 0.0          3/2-             32570 Y   130                        A
231PA2 L %A=100$ %SF LE 3E-10 (1952SE67)
231PA cL $%{+24}Ne/%|a=13.4|*10{+-12} {I17} track-recording glass detector used
231PA2cL by 1992Pr05. Others: 1985Sa40, 1986Tr10. %{+24}Ne/%{+23}F|?1347.  One
231PA3cL track identified by 1992Pr05 as probably {+23}F was observed,
231PA4cL %{+23}F/%|a=9.9|*10{+-15} (1995Ar33).
```

**NUBASE2020.** `IS=100;A=100;SF<3e-10;24Ne=13.4e-10 17;23F=9.9e-13`.

**NSR 1986Tr10.** S.P. Tretyakova, A. Sendulesku, V.L. Mikheev, Yu.S. Zamyatnin, I.A. Lebedev, B.F. Myasoedov, D. Kashegan, Yu.S. Korotkin (NSR spelling), Izv. Akad. Nauk SSSR Ser. Fiz. 50, 1925 (1986). "measured fragment energies, relative disintegration probabilities" for ²³⁰Th, ²³¹Pa, ²³³U, ²³⁷Np and ²⁴¹Am. We did **not** obtain the Tretyakova branching value itself (1985Sa40 / 1986Tr10 are not online in open form).

## Corrections to weird.md's framing

- The "4σ deviation" is the event's **charge** separation from Ne (σZ = 0.23), not a deviation from models.
- B(Ne/F) = 1347 is the *ratio of Ne to F*. Models predict 3–400, i.e. **more** F relative to Ne than was seen. So the single event means ²³F emission is **weaker** than every model predicts, not "above every model".
- 9.9 × 10⁻¹⁵ F/α equals 13.4 × 10⁻¹² / 1347 (our arithmetic: 9.95 × 10⁻¹⁵). The NUBASE and ENSDF ²³F branches are therefore just the single event, re-expressed via the Ne branch (through the 1995Ar33 review). They are not an independent measurement.

## Verdict

- **2.2× ²⁴Ne disagreement: measurement, unresolved.** Both evaluations adopt Price 1992 (1348 events, a charge-resolving glass detector) over Tretyakova (252 events). The implied Tretyakova value, about 6.1 × 10⁻¹², is our division of Price's number by 2.2, not a quoted figure. The cause, e.g. detection efficiency or the α-activity normalization in the older solid-state-track work, is not documented in what we could read.
- **²³F: measurement (one count) plus a framing error in weird.md.** Nothing is wrong in either database.

## What the card data should do

- Keep `branch[24Ne]` = 13.4(17) × 10⁻¹⁰ % (NUBASE2020), flag `discrepant_measurements`, and note "Tretyakova et al. ≈ 2.2× lower (252 events)".
- `branch[23F]` = 9.9 × 10⁻¹³ %: flag `single_event` and `derived_from_ratio`. Show it with Price's asymmetric Poisson limits, not as a precise value. NUBASE gives it no uncertainty.
- weird.md item 2 should say: "²³F seen less often than models predict (B(Ne/F) 1347 vs 3–400); the 4σ is the charge identification".
