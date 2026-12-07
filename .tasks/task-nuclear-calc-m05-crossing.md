---
id: task-nuclear-calc-m05-crossing
level: low
status: done
blocked_by: []
---

# Replay the M05 dineutron crossing and its alpha-response table

Audit correction in [DISSENT.md](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/DISSENT.md).
At `01ada1f`, reproduce M05's singlet-pair crossing at Σ = 0.1621 (M05 354–389, 438–475), then
double the box at fixed spacing and halve the spacing separately. Trace the alpha-response
formula row by row with units against its quoted table (relayed review: −34.26 vs quoted
−34.07 MeV at s = 0.75) and check G_M units (15.171 as MeV·fm vs MeV/fm). Record that
M05 841–891 assigns named anchor scales (replay, not prediction).

Done when a results file reports the crossing's stability under both refinements, the traced
discrepancy cause (or that it remains unexplained), and any new question is posted on the
relevant upstream issue (#105/#106).

## Evidence

- Results: [m05-crossing.md](../nuclear/theory/results/m05-crossing.md), raw numbers in
  [m05-crossing.json](../nuclear/theory/results/m05-crossing.json), and the full upstream printout in
  [m05-full-run.txt](../nuclear/theory/results/m05-full-run.txt). The driver is
  [m05_crossing.py](../nuclear/theory/machines/m05_crossing.py) (ours). It imports M05 at `01ada1f` unmodified.
  Runs were on tosh: the driver took 266 s wall with 147 MB peak RSS, and M05 `main()` took 52 s.
- **Replay:** reproduces digit for digit. Σ_crit(2n) = 0.1621, Σ_crit(2p) = 0.3647, and all Stage 1 rows match.
- **Mesh:** dr/4 moves Σ_crit(2n) to 0.1630, so it is stable.
- **Box:** not stable. At 44 fm Σ_crit(2n) = 0.1135, and at 88 fm it is 0.0908, extrapolating to about 0.07 as R → ∞. For 2p the values are 0.3432 and 0.3375, about 0.33 as R → ∞. The cause is the Dirichlet box wall (L385): at the zero crossing, the scattering length a = +R. The Stage 3B 2p gate flips at R = 88.
- **α trace:** the formula gives −34.26 at Σ = 0.75, as the relayed review found. The table's −34.07 is direct solver output. The gap is the 2-parameter fit's residual (up to 0.19 MeV); it is not a bug.
- **G_M:** the formula is dimensionally MeV·fm, but M_v has units fm, so its use needs MeV/fm. This is unexplained and was asked upstream.
- **t/h χ values:** no code at `01ada1f` computes them.
- **Stage 2:** r_E and Σ̄ match #105. The #106 energies mix the E_IE4 and E_C3 columns. The nine anchor scales are assigned in `specs`, so the rows are a replay, not a prediction.
- **Upstream:** asked on #106: https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7476751587
