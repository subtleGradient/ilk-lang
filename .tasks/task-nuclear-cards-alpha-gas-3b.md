---
id: task-nuclear-cards-alpha-gas-3b
level: low
status: done
blocked_by: []
---

# Three-alpha force extension of the alpha-gas machine

Done when its results file (or [`nuclear/ilk-machines/README.md`](../nuclear/ilk-machines/README.md) for the port) reports outcomes with
evidence, including failures, and any prediction's prereg commit precedes its comparison.

## Status (resume notes)

- Inventory on resume (2026-12-07): the stale worker left no partial files. `git log` shows only the
  task creation (806fa3c). There were no uncommitted `alpha`/`3b` paths under `nuclear/theory`.
- Rescoped by the orchestrator to Binyamin's published #106 forms first: (a) control, (b) ΔK_Pauli,
  (c) spectator dressing + connected immersion shift, (d) b + c. Then ours: (e) a Gaussian 3α
  force fixed on the ¹²C ground energy.
- Prereg [alpha-gas-3b-prereg.md](../nuclear/theory/results/alpha-gas-3b-prereg.md) committed in
  cc3c185, before any n ≥ 4 run. The batch is running on tosh (`~/a3b-work`).

## Evidence

- Results: [alpha-gas-3b.md](../nuclear/theory/results/alpha-gas-3b.md). Prereg
  [alpha-gas-3b-prereg.md](../nuclear/theory/results/alpha-gas-3b-prereg.md) committed in cc3c185,
  before any n ≥ 4 run with a new term. Raw runs are in
  `nuclear/theory/results/alpha-gas-3b-work/` (tosh + cake, 09:18–11:13 UTC).
- Three-α force (ours) fixed on the ¹²C g.s.: W3 = −103.4 MeV at a3 = 3.0 fm. It collapses
  ²⁰Ne/²⁴Mg to −596/−1376 MeV, and the other ranges fail the same way. **FAIL** under the FINAL.md
  rule.
- Published #106 repairs (Pauli floor, spectator dressing, both) put n = 5, 6 above threshold but
  leave no quasi-bound 0⁺ below 6 MeV. The collector's mechanical "PASS" is on CAP pseudo-states
  and is not counted. Deviations D3b-1…3 and the runs not done are listed in the results.
