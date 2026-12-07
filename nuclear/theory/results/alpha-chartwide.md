# Chart-wide M05 Stage 4A α half-lives

[Preregistration](alpha-chartwide-prereg.md) · [Task](../../../.tasks/task-nuclear-calc-alpha-chartwide.md) ·
[Raw predictions](alpha-chartwide-run.csv) · [Run receipt](alpha-chartwide-run.json) ·
[Score and lockbox IDs](alpha-chartwide-score.json)

**PASS on the preregistered gate.** Over 184 even–even emitters, M05's RMS error
is **0.676 dex**, versus **2.164 dex** for Viola–Seaborg and **0.750 dex** for Royer.
M05 returns a finite prediction for all 637 non-demo emitters. Of these, 622 have
a numeric evaluated α partial half-life; the other 15 establish an α branch
without a numeric target.

| Subset | Forecast | Scored | M05 RMS / median abs. | Viola–Seaborg RMS / median abs. | Royer RMS / median abs. |
| --- | ---: | ---: | ---: | ---: | ---: |
| All | 637 | 622 | 1.222 / 0.861 | 1.409 / 0.563 | 0.748 / 0.294 |
| Even Z, even N | 185 | 184 | **0.676 / 0.527** | 2.164 / 0.898 | 0.750 / 0.227 |
| Odd A (combined) | 312 | 304 | 1.249 / 0.921 | 0.898 / 0.489 | 0.717 / 0.332 |
| Even Z, odd N | 174 | 169 | 1.258 / 0.944 | 0.816 / 0.442 | 0.709 / 0.340 |
| Odd Z, even N | 138 | 135 | 1.238 / 0.889 | 0.992 / 0.557 | 0.728 / 0.307 |
| Odd Z, odd N | 140 | 134 | 1.663 / 1.250 | 0.976 / 0.548 | 0.810 / 0.304 |

All errors are in log₁₀ seconds. Each model has the same scored roster. Royer
has the lowest median absolute error in every subset and the lowest overall
RMS. Both conventional formulas beat M05 on the odd-A and odd–odd subsets.

**Post hoc influence check.** For ⁸Be, a light extrapolation of the published
heavy-emitter formulas, the signed errors are −1.02 dex (M05), −24.80
(Viola–Seaborg), and +8.43 (Royer). Removing that single card from the even–even
roster gives RMSs of 0.674, 1.162, and 0.421 dex, respectively. The
Viola–Seaborg win survives; the Royer ranking reverses. The registered score
retains ⁸Be.

## Interpretation

These are predictions of α partial half-lives conditional on measured Qα, using
the unchanged Stage 4A WKB function with the preregistered `G` assignment. The
target uses AME2020 and NUBASE2020 as frozen in the [comparator table](../../cards/data/comparators/alpha_decay.csv).
The published conventional formulas have parity corrections and were fitted
historically; the even–even gate avoids comparing them on odd-particle hindrance
that Stage 4A omits. The public evaluated data make this a test of a frozen model
beyond its examples.

## Reproduction and lockbox

- Preregistration `c9ce0e2` → raw predictions `95e3f69` → this score. The
  [prediction driver](../machines/alpha_chartwide_run.py) matched all five exposed
  upstream half-lives at their printed precision before evaluating the chart.
- Run: `ilk-python -B nuclear/theory/machines/alpha_chartwide_run.py` via
  `tools/ilk-remote cake --lane alpha-wide`, with OpenBLAS and OMP each set to
  one thread. Cake (M4, Python 3.14.10, NumPy 2.5.4, SciPy 1.18.1):
  25.94 s wall, 147.05 MiB peak RSS. The remote lane was removed after fetch.
- Score: `python3 -B nuclear/theory/machines/alpha_chartwide_score.py`. A
  byte-identical scoring repeat on gold took 0.22 s and 25.31 MiB peak RSS.
- [`lockbox.py`](../../gap-loop/lockbox.py) returned 726 IDs, matching the frozen
  list hash. Of these, 108 overlap the forecast and 105 enter the scores.
  The [score JSON](alpha-chartwide-score.json) lists each overlapping ID;
  the opening is in the [gap-loop ledger](../../gap-loop/README.md#lockbox-openings).

## For Binyamin

Using M05's original Stage 4A α kernel with measured Qα and a frozen extension
of its typed `G` values, even–even partial half-lives beat Viola–Seaborg on RMS
beyond the five demos (0.676 vs 2.164 dex, 184 emitters). The Royer comparison
is sensitive to ⁸Be: Royer leads on even–even RMS if that light outlier is omitted,
and leads on median error with it included. Both comparators lead on odd-A and
odd–odd lifetimes, where Stage 4A has no hindrance term.
