---
id: task-nuclear-calc-gamma-a7-replay
level: low
status: pending
blocked_by: []
---

# Replay the A=7 mirror M1 gamma lines from M04

[Gamma-pattern question](../nuclear/questions/gamma-patterns.md). At `01ada1f`, trace `lab_rows`
in M04 (lines 2444–2455): which ⁷Li/⁷Be energies and B(M1) values are computed and which are
literals. Compare computed absolute energies, the mirror shift and B(M1) with ENSDF
(`python3 nuclear/theory/gamma_lines.py Li --mass 7`, `Be --mass 7`) and a cited conventional
shell-model value. Known lines: replay, not prediction.

Done when a results file separates computed from literal quantities and reports residuals and
runtime.
