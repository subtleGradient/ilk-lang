---
id: task-nuclear-calc-m05-crossing
level: low
status: pending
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
