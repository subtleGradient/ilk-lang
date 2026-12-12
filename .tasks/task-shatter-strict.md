---
id: task-shatter-strict
level: low
status: in-progress
blocked_by: []
---

# Strict planar2d and 1D shatter paths, gated evidence

Reconciled scope: verify that historical entrypoints remain gated and confirm no regularized fallback is reachable from the current 3D runner. A disabled path with a rejection receipt suffices. Do not wait on Tom for a dissipation choice or Binyamin for a birth law; keep unvalidated paths diagnostic. Actual evolution is tracked under [fracture](task-random-fracture.md).

The shatter lane's part of [task-amtflow-no-fudge](task-amtflow-no-fudge.md), whose policy and cross-lane graph are Tom's. Rule: [AGENTS.md](../proto/amtflow/AGENTS.md). Receipt: [SHATTER-STRICT.md](../proto/amtflow/SHATTER-STRICT.md).

Done when:
- planar2d and core1d have strict paths with boundary tests;
- historical replay is verified bit for bit;
- the evidence entrypoints are gated;
- the native `crun` has a strict path or stays gated;
- the missing physics is reported to Tom.

## Evidence

2026-12-12:
- **Paused, by PID, not relaunched, receipts kept:** SA-2 E1/E3 (cake, 16 runs, unread), the S1 confirmation (tosh, 206 of 644), and the regularized timestep diagnostic (cake).
- **Strict paths:**
    - `planar2d.Run(strict=)`, `core1d.Run(strict=)` and `ensemble2d.make(strict=)`; Run's `strict=` has no default. Every call site is explicit.
    - Stops raise `core1d.Unresolved` and keep the last valid state.
- **Inventory:** every floor, clamp, cap and offset, and the artificial viscosity, with its strict treatment (SHATTER-STRICT §2).
- **Replay:** sha256 `7b6a970b4b91ad9b` is equal for the code at `21f9129` and for `strict=False` (cake).
- **Tests:** [strictcheck.py](../proto/amtflow/shatter/strictcheck.py) full, on cake: all pass. Receipt `shatter/receipts/strictcheck.json`.
- **Gates:** `razors2d.py run` (needs SA-3); `sweep1d.py` and `s1native.py` `run`/`confirm` (only with `--regularized`).
- **Open:**
    - native `crun` strict (spec.ilk, all tiers, re-check on tosh/cake);
    - a free-surface numerics that keeps P ≥ 0 at the surface;
    - Tom's call on 2D upwind dissipation;
    - a law for opening interfaces (his texts give none; SHATTER-STRICT §6).

2026-12-12, later: the already open 1D free surface is verified strict against analytic controls, the 2D flux losses are measured under refinement, and the cavity/G1 code and lrun are audited and gated: [task-shatter-surface1d](task-shatter-surface1d.md).
