---
id: task-nuclear-calc-alpha-chartwide
level: low
status: done
blocked_by: []
---

# Chart-wide forecast: M05's WKB α half-lives on every measured α emitter

M05 Stage 4A (`03af72a`) prints WKB α half-lives for five emitters (²¹²Po … ²³⁸U); those five are
exposed. Its inputs are Q, Z and A plus constants typed into the code (see the
[audit](../nuclear/theory/results/m05-final-audit.md), item 4), so it can run *unchanged* on every
α emitter. The comparators already exist: Viola–Seaborg and Royer on 642 emitters in
[`nuclear/cards/data/comparators/`](../nuclear/cards/data/comparators/README.md) (`26b9b79`).

1. **Prereg, committed before running.** Call Stage 4A's own function, unmodified, and freeze its
   hash. The roster is all comparator-table α emitters with measured Q_α and T½ and α branch
   > 0, excluding the five exposed ones. Fix the handling of partial half-lives (α branch) and of
   odd-A/odd-odd hindrance: Stage 4A has no hindrance factor, so report even–even separately as
   the fair subset. Metrics: rms and median |Δlog₁₀ T½| per subset. Pass rule: beat Viola–Seaborg
   on even–even rms. Record lockbox overlap with `nuclear/gap-loop/lockbox.py` and log the
   opening.
2. Run, then score, in separate commits. Run on cake if it takes more than a minute.

Done when prereg, run and score are committed in order, with a verdict.

## Evidence

- Preregistration `c9ce0e2`: [frozen protocol](../nuclear/theory/results/alpha-chartwide-prereg.md).
- Forecast `95e3f69`: [raw predictions](../nuclear/theory/results/alpha-chartwide-run.csv)
  and [run receipt](../nuclear/theory/results/alpha-chartwide-run.json). The
  [prediction driver](../nuclear/theory/machines/alpha_chartwide_run.py) ran
  via `tools/ilk-remote cake --lane alpha-wide` with one BLAS thread:
  25.94 s wall, 147.05 MiB peak RSS; five exposed half-lives matched upstream
  print precision. Lane removed after fetching the results.
- Score (commit carrying this update): `python3 -B nuclear/theory/machines/alpha_chartwide_score.py`
  on gold; byte-identical repeat at 0.22 s wall and 25.31 MiB peak RSS.
  [Results and verdict](../nuclear/theory/results/alpha-chartwide.md) and
  [score JSON](../nuclear/theory/results/alpha-chartwide-score.json).
  **PASS:** even–even RMS 0.676 dex (M05), 2.164 (Viola–Seaborg), 0.750
  (Royer), `n = 184`; 622 of 637 forecasts scored across all subsets.
  The score overlaps 105 lockbox cards, logged in the
  [lockbox opening list](../nuclear/gap-loop/README.md#lockbox-openings).
