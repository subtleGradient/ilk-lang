# Physics replays on available hardware

**What does each approach cost at the accuracy we need?** For hydrogen 1S–2S
we froze a public line-location budget of 1 GHz, then ran each calculation on
cake (M4) and tosh (i7). Both returned the same binary64 answers and source
operation counts. None met the accuracy target. There is **no cost-to-target
winner** for this case.

| Method | Setup + solve gas | Calculated − measured, GHz |
|---|---:|---:|
| Asymmetric-tensor infinite-mass formula, normalized by the supplied frequency scale | 4 total | +1320.057 |
| Conventional finite-mass Coulomb formula, using the same scale | 12 total | −22.990 |
| Independent finite-difference Coulomb solver, four grids | 14,905,262 total | −22.996 |

[Per-method receipts](cases/H-A6-replay-v1/receipts/) link unrounded answers,
source, checker and raw times. Gas prices executed source operations; it is
**not elapsed time**. The frequency scale was adjusted in part against this
line. Supplying it isn't the same as deriving it. Cake's warm scalar calls
also hit the clock's resolution; they do not take “zero time.”

Other useful entry points:

- [The independent meter calibration](gas/README.md): how the C99 implementation,
  scalar oracle and ordered branch traces were checked on six ground-state fixtures.
- [Transferring H to D](cases/D-A5-transfer-v1/contract.md): the conventional
  leading isotope shift costs 21 gas in this diagnostic; the upstream invariant
  control costs 13. There is no certified target-free mass combination here.
- [Results that appeared in Binyamin's scripts before the TeX](upstream/history-light-results.md),
  including the ¹²C Hoyle excitation, and the [cake run logs](upstream/replay/cb149d3/cake/).
  Whole-script timings do not give per-observable gas.
- [Reference values and dependencies](data/README.md), [provisional evidence rules](working-decisions.md)
  and the [receipt template](solutions/v1/template.md). All labels are **UNRATIFIED**;
  replaying a fitted number is not testing an independent prediction.
