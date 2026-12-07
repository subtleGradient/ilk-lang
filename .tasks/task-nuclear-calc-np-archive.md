---
id: task-nuclear-calc-np-archive
level: low
status: done
blocked_by: []
---

# Finish and archive the neutron–proton total cross-section replay

[Synthesis §2](../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md).
Finite-range M03 interaction at `d2bda8d`, Riccati–Bessel matching. Check < 0.2% mesh
sensitivity across the Daub (EXFOR 14356002) and Clement (EXFOR 10173003) rosters, fold with the
experimental resolution, keep point-energy scores, compare with ENDF/B-VII.1 MF3/MT1. Cap: half a
development day, 30 CPU-minutes. No retuning.

Done when a results file archives the replay with scores, mesh and resolution checks, and the
verdict (not a replacement for ENDF unless both experiments say otherwise).

## Evidence

- Archive with verdict: [np-sigma-replay.md](../nuclear/theory/results/np-sigma-replay.md). Machine:
  [np_sigma.py](../nuclear/theory/machines/np_sigma.py). Commit `e1427cb`.
- Run: `tools/ilk-remote --lane nuclear-npsigma --no-merge cake -- ilk-python nuclear/theory/machines/np_sigma.py`.
  On cake: 2.2 s wall, 4.0 CPU-s, 151 MiB peak. Earlier runs (gold, tosh, cake ×2) were spent on
  an unneeded eigenvector solve and lost fetches. Total ≈ 35 CPU-minutes, **over the 30-minute
  cap**; details in the archive's Runs table.
- Calibration replay on M03's 960/24 grid: E_d = −2.224570 MeV, a_np = −23.7400 fm. M03's own
  routine, called unchanged, gives the same values. σ(155 keV) = 11.0748 b on 960/24, 11.0613 b
  on 3840/48 and 11.0550 b at the continuum estimate, against 10.78(12) b.
- Mesh: maximum roster shift of 0.122% (960/24 vs 3840/48) and 0.179% (vs Richardson, observed
  order 1.67). Both are below the 0.2% gate. Changing the radius has no effect; the spacing
  dominates.
- Folding: σ changes by at most 0.022% under either reading of the stated widths. No score
  changes.
- Scores (median, rows within 2 errors): Daub M03 1.661% (45/49) vs ENDF 1.730% (43/49);
  zero-range 9.41%. With Daub shifted −0.35%: M03 2.02% vs ENDF 1.47%. Clement M03 3.079%
  (35/56) vs ENDF 1.255% (49/56).
- Verdict: archive. M03 passes the Daub physics screen and fails the practical comparison with
  ENDF on Clement. It is not a replacement for ENDF. No retuning.
