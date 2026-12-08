---
id: task-nuclear-calc-gamma-a7-replay
level: low
status: done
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

## Evidence

- Results: [A=7 replay results](../nuclear/theory/results/gamma-a7-replay.md). Raw:
  `nuclear/theory/results/m04-work/a7-replay-cake.json` and `run-01ada1f-cake.json` (`a7`,
  `lab_rows`). Harness: `nuclear/theory/machines/m04_a7_replay.py`.
- Computed (GCM) E_γ vs ENSDF:
  - ⁷Li* 454.646 vs 477.595 keV (−22.95 keV, −4.81%)
  - ⁷Be* 430.514 vs 429.07 keV (+1.44 keV, +0.34%)
  - mirror shift 24.13 vs 48.53 keV
- NG's claimed 474.1 keV for ⁷Li* is not what `01ada1f` prints.
- B(M1) and τ are closed-form literals-plus-formula, not wavefunction results:
  - B(M1) is the (g_s − g_l)²/2π point-cluster formula, checked numerically. Results: 4.8745 /
    3.6283 μ_N² vs ENSDF 2.75 / 2.07 W.u. (−1.0% / −2.1%).
  - τ uses the literal 0.47761 MeV.
- Conventional comparator: Cohen–Kurath Γ_M1(⁷Li*) = 5.69 meV (B ≈ 4.46 μ_N²) via Pervin,
  Pieper & Wiringa, PRC 76, 064319 (2007), Table IV. No conventional ⁷Be value was found.
- Runtime: marginal A=7 block 22.3 s on cake (truncated-main run, bitwise-identical values);
  full M04 2815.5 s, 6435 MiB.
- Binyamin's #110 exposure ledger, which lists these lines as replay, is quoted in the results.
