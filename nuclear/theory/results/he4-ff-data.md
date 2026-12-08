# ⁴He elastic charge form factor: experimental transcription

The [reference CSV](../../cards/data/reference/he4-ff-frosch1967.csv) records 21 measured
elastic charge form-factor magnitudes and the corresponding plotted error bars. The data are
R. F. Frosch, J. S. McCarthy, R. E. Rand and M. R. Yearian,
[Phys. Rev. **160**, 874–879 (1967)](https://doi.org/10.1103/PhysRev.160.874).
We did not obtain the original full text. These values come from published replots:

- A. Camsonne et al., [arXiv:1309.5297v1](https://arxiv.org/abs/1309.5297v1)
  (20 September 2013; journal edition [Phys. Rev. Lett. **112**, 132503 (2014)](https://doi.org/10.1103/PhysRevLett.112.132503)),
  p. 3, Figs. 1–2. Its legend combines the Frosch and
  [McCarthy, Sick & Whitney (1977)](https://doi.org/10.1103/PhysRevC.15.1396) data under
  “Stanford.” In both vector figures the first sequence of Stanford squares covers nominal
  0.5–20 fm⁻²; it matches the Frosch squares in the independent scan below. We use this sequence
  throughout, rather than mixing experiments or including Camsonne's own higher-\(Q^2\) points.
- R. G. Arnold et al., [SLAC-PUB-2093 (March 1978), Fig. 3](https://inspirehep.net/files/ee1b094e229a463a3302e984bc3cb3e2)
  (journal edition [Phys. Rev. Lett. **40**, 1429 (1978)](https://doi.org/10.1103/PhysRevLett.40.1429)).
  The scan on PDF page 15 labels the open squares “Frosch et al.” and separately identifies
  the SLAC measurements. Its plot confirms the sequence, including the overlapping \(Q^2=8.0\)
  and 8.1 points, the falling first lobe, and the heights around the second maximum.
  It shows additional squares near the dip that are absent from Camsonne's sequence. We use
  Camsonne's readable vector bars for the scored rows and this scan as a cross-check.

## Extraction and uncertainty

We fetched the sources on 2026-12-07. SHA-256 values:

| File | SHA-256 |
|---|---|
| [Camsonne preprint PDF](https://arxiv.org/pdf/1309.5297v1) | `dac8055d84e6fb4c5c36e2243a3eca5975adf4a209f766d893cedb2899c10c92` |
| `he4fcmecprl.pdf` (Fig. 1, from the [arXiv source bundle](https://arxiv.org/src/1309.5297v1)) | `b24bcc1777a13b4cf399ae7b6f2dcc1a33659d45f9042df269b578fb8bc2463c` |
| `he4fciaprl.pdf` (Fig. 2, same source bundle) | `43bfa87116da1bcdc488920c5969024f78644fca5ea9c603a0867514738cab6d` |
| Arnold scan | `a448a626f127963116827115ed787238eb7386060d88261ee98ec69f57e9106e7` |

After `qpdf --qdf --object-streams=disable`, the original rotated plots have a frame
`54 ≤ x ≤ 486`, `9 ≤ y ≤ 549` in PDF points. The horizontal error line immediately precedes
each `-7.2 -7.2 re` square, whose center is offset by (−3.6, −3.6) pt from its starting
corner. In each figure the sequence begins immediately after the frame path and ends before
the axis ticks. Invert the axes as \(Q^2=80(549-y)/540\) fm⁻² and \(|F|=10^{(x-486)/72}\);
round \(Q^2\) to the nearest 0.1 fm⁻² to remove vector-coordinate quantization. This gives
identical centers and interval endpoints from both figures. We checked the source against
renders of Camsonne p. 3 (210 dpi) and the Arnold scan p. 15 (180 dpi). The coordinates in
the CSV allow an independent check of the inversion; the decimal places support that check
and do not imply original measurement precision. The vector drawing uses 0.12-pt increments,
about 0.018 fm⁻² and 0.38% in \(|F|\) per increment.

Camsonne describes the plotted error bars as total uncertainty (statistical and systematic in
quadrature); no per-row decomposition or covariance is available from the replot. Both bar
endpoints are carried through the logarithmic axis inversion. The single symmetric error
for descriptive pulls and resolution cuts is half the full bar in linear \(|F|\).

The row list (fm⁻²) is **0.5**, 1, 1.5, 2, 3, 4, 5, 6, 7, 8, 8.1, 8.5, 9, 9.5, 11, 12,
13.5, 15, 16, 18, 20. The 0.5 row is archival; the 20 rows \(1\le Q^2\le20\) cover the first
lobe, the dip and the second lobe. There is no measured zero-valued row in this CSV.
