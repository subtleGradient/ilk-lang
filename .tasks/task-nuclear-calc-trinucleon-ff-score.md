---
id: task-nuclear-calc-trinucleon-ff-score
level: low
status: done
blocked_by: ["task-nuclear-calc-trinucleon-ff-prereg"]
---

# Score the preregistered trinucleon form factor

Run the frozen calculator, score both isotopes against all rows and the comparators, report
pulls, wall time and peak memory. No operator change after scoring; diagnostics (M03
contraction, neutron extension, density × prescription cross) are labelled diagnostics.

Plan: [synthesis §1](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md),
[calculator gates](../nuclear/decision-records/calculator-planning-gates.md).

Done when a results file reports the verdict under the preregistered rule, including failures,
and names whether ⁴He transfer is earned.

## Evidence

- Frozen run (prereg `a739ac9`, code sha256 `14eeb34e…` unchanged): cake, `trinucleon_ff.py --phase score`
  23.3 s wall, 174 MB peak RSS; `trinucleon_ff_score.py` → `nuclear/theory/results/trinucleon-ff-work/score.json`.
- **Verdict: STOP, both isotopes.** Model all-row median |rel| 23.9% (³H) / 25.6% (³He) fails C1 (dipole control
  9.8% / 18.4% is better); mean |ΔF| 0.048 / 0.043 passes C2; high-q median 28.5% / 34.2% fails C3. Argonne
  comparator 2.87% / 4.51%. All pulls −6.6 to −34.6 (model below data at every row).
- ⁴He transfer **not earned**. Diagnostics (contraction 17.6% / 19.0%; density × prescription cross) put the miss
  on the M03 wavefunctions, not the nucleon factors.
- Results: [trinucleon-ff.md](../nuclear/theory/results/trinucleon-ff.md); cards
  `nuclear/cards/data/derived/trinucleon-ff.json`.
