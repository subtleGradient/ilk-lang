---
id: task-nuclear-calc-trinucleon-ff-prereg
level: low
status: done
blocked_by: []
---

# Preregister the ³H/³He elastic charge form factor calculator

Rank 1 of the [synthesis](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md) §1.
Export M03 correlated-Gaussian ground states at `d2bda8d` (M03 543–574, centers 888–954),
evaluate F(q) analytically with M01 507–591 free Sachs factors (`dressed=False`, Foldy term
kept), uncontracted laboratory coordinates as primary. Internal checks: |F(0)−1| < 1e-6; slope
radius within 0.5% of the independently evaluated squared radius. Comparators: Gaussian and
dipole with the same slope radius; Argonne AV18+UX densities folded with Kelly factors. Rows:
the ten Collard et al. HEPL-336 Table II (1964) points per isotope, 1 ≤ q² ≤ 6 fm⁻²,
transcription checked against the scan.

Plan: [calculator gates](../nuclear/decision-records/calculator-planning-gates.md). Heavy runs on
cake or tosh. Cite pin, file and line for every equation; label our extensions as ours.

Done when a prereg file under `nuclear/theory/results/` freezes code hash, operator, rows,
comparators and the synthesis's three stop criteria **and is committed before any model value is
compared with Collard data**. Internal checks may run before; comparison may not.

## Evidence

- `f8b73e0`: calculator `nuclear/theory/machines/trinucleon_ff.py` (sha256 `14eeb34e…`), scorer
  `trinucleon_ff_score.py` (`6618ad14…`), Collard Table II transcription
  `nuclear/cards/data/reference/collard1964-table2.csv` (from OSTI scan PDF p. 31, sha256 `ad825236…`),
  Argonne densities and `trinucleon-ff-work/{checks,comparators}.json`.
- Internal checks (cake, `trinucleon_ff.py --phase checks`, 11.7 s wall, 438 MB peak RSS): |F(0)−1| = 0 / 1.3e-14;
  slope r² 3.52412 / 4.23699 fm² equals independent NG-L822 radius to 7e-11 / 2e-10; MC check of analytic
  matrix elements |pull| ≤ 1.09.
- Argonne comparator reproduces the audit: F(q²=4) 0.18044 / 0.13935, medians 2.87% / 4.51%.
- `a739ac9`: [prereg](../nuclear/theory/results/trinucleon-ff-prereg.md), committed alone, before any model-vs-Collard comparison.
