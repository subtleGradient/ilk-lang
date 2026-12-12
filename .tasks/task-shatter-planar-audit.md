---
id: task-shatter-planar-audit
level: low
status: in-progress
blocked_by: ["task-shatter-prereg"]
---

# Validate what SA-1 can say about voids before promoting E1/E3

Audit [SA-1](../proto/amtflow/SHATTER-LEDGER.md) receipts separately by grid, seed block and recipe. Preserve the frozen result beside diagnostics. Exercise [razors2d.py](../proto/amtflow/shatter/razors2d.py) on a hole replaced by another, a periodic wrap, a late calm with less than 10 τ_R remaining, all-ineligible rows, a blow-up and missing replay. Track lineage and resolution through the full interval; record reopening, split and merger ambiguities. Compare P = 0 area with true low-density area, wall speed, and mass inside. Check the opening interface of G4 and clipped G6 at t = 0. Hash shared physical modes across grids; count identical starts only once for recurrence.

On tosh/cake compare one marginal case and one negative at matched initial data, two grids, step/cadence and limiter changes, including a larger box or a pre-return interval. Separate mechanical entropy loss, relaxation, breaking, floor work, numerical residual, strain positivity and peak book gain. Compare the residual with the **local** energy at stake.

Done when a receipt-linked table records coverage, false passes/kills and convergence, identifying which outcomes remain interpretable or explicitly undecided. A 2D null limits the sampled ensemble only. Any revised evidence rule needs a dated prospective amendment and unused seeds.

## Evidence

2026-12-12:
- **Both faults the review named are real**, and both are fixed with known-answer tests in [audit2d.py](../proto/amtflow/shatter/audit2d.py). Receipt `shatter/receipts/audit2d.json`: 23/23 pass at full size on cake.
- **Replacement:** SA-1's E3 passed a void replaced by another elsewhere. E3 now follows a lineage every step (`planar2d.Lineage`).
- **Clipping:** the cut-off opened voids with breaking off. Now `cut` ∈ {broken, any} is a declared factor; `broken` is what SHATTER-PLAN §5 specifies.
- **Also covered by the tests:** periodic wrap, split, merger, reopening, late calm (censored), blow-up, missing replay (void run), all-ineligible (undecided), peak book gain.
- **The probe** ([probe2d.py](../proto/amtflow/shatter/probe2d.py), `receipts/probe2d.json`): the P = 0 "void" of G4 at 1.2c is pressure-free medium with no vacuum, about a fifth of the mass. Wall speed about 0.6c. So two void readings (`P0`, `vac`) are scored separately.
- **Rules:** amendment SA-2 in [SHATTER-LEDGER.md](../proto/amtflow/SHATTER-LEDGER.md). Seed 0 is retired; the SA-1 receipts are set aside unread.
- **Re-run:** at seed 1 on cake (920 runs), started 12:40.
- **Open:**
    - the receipt-linked audit table;
    - matched refinements of one marginal and one negative case (two grids, cadence, limiter, larger box);
    - the loss decomposition against local energy at stake.
