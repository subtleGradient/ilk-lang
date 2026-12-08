# Frozen v4 search: v3 with a double-precision polish

**Why change it?** On the exposed 10 and 13 α cores, the [v3 rule](alpha-shape-gen-search-rule-v3.md)
(`97842a2`, renamed `d5ce678` by the 2026-12-08 rewrite) fails its own new guard. A fit found with the
FP32 GPU gradient can look converged to BFGS (FP32 gradient ≤ 0.05 MeV/fm) while its exact double
gradient is larger. Exposed results:

- ⁴⁰Ca: start 4, 0.061 MeV/fm.
- 13 α: starts 0 and 2, 0.088 and 0.092 MeV/fm.

Each such start is a local failure, so the whole count is unresolved (see the [v3 replay](alpha-shape-gen-v3-replay.md)).
At 4–9 α, where the CPU adjoint did most or all of the work, every start passed. The failure is in the
numerics, not in the search: v3 trusts an FP32 stopping test that its own double check then rejects. No
forecast nucleus has been generated, timed or looked up.

## The one change

Everything in v3 stays: seeds, families, ladder, BFGS options, the carried inverse Hessian, the engine
table, acceptance, the double certificate (≤ 0.05 MeV/fm), pooled fine checks, budget, confirmation and
stopping. One step is added, the **double polish**:

- **When it runs.** Only when v2's acceptance tests have already passed at an order (agreement with the
  previous order and with the next finer order) and the double certificate fails.
- **What it does.** The fit continues at the **same** Euler order with BFGS on the exact double adjoint
  gradient (CPU engine), at `gtol` 0.05 and at most 100 iterations. It starts from the current point and
  the carried inverse Hessian, so it is the same objective at higher precision.
- **After the polish.** The polished point replaces the fit at that order. v2's acceptance tests are applied
  again: previous-order agreement against the stored previous fit, then the finer-order energy, then the
  certificate.
  - If they pass, the start is accepted at that order.
  - If not, the start continues down the ladder from the polished point, exactly as if that order had not
    been accepted.
- **Limit.** A start gets at most one polish per order. A certificate that still fails after its polish is
  not accepted at that order.

A CPU-only start never needs the polish: its fits are already double, and its certificate is the same
gradient BFGS stopped on.

## Validation before any forecast

Run v4 afresh on every exposed count: 4–10, 13 and 14 α. Earlier v3 receipts are not reused, and no
start from another method is mixed in. For each count, report the v4 best, memberships, families and gap. Also report how many polishes
ran, where they happened, and their cost, against v3's per-count results and v2's best where one exists.

- **Pass criterion for 4–9 α:** as in v3, at most 0.01 MeV above the v2 best, and restart-confirmed.
- **10, 13 and 14 α are replay-only.** If they are unresolved under v4, report why: a basin needing more
  starts is a search result, not a numerical failure.

The forecast panel and budgets are decided only in a separate preregistration, from these v4 exposed
timings, before any target is run.

**Model scope:** v4, like v1–v3, tests M05 at `03af72a` only. Upstream `22b2b43` changes the energy (the
P_tan unit step), so none of these receipts carry over to it.
