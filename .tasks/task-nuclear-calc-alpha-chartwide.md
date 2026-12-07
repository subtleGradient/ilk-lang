---
id: task-nuclear-calc-alpha-chartwide
level: low
status: in-progress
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
