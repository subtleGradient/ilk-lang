---
id: task-shatter-strict
level: low
status: done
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

2026-12-12, gates register ([STRICT-GATES.md](../proto/amtflow/STRICT-GATES.md); check [strict_gate.py](../proto/amtflow/shatter/strict_gate.py), receipt `shatter/receipts/strict_gate.json`, tosh, 30/30 pass):
- **Gated (CLI):** razors2d `run`; sweep1d and s1native `run`/`confirm`; check1d; check2d; floor2d; audit2d; probe2d; fast/sweepd `deal`/`run`. Each exits nonzero and names `--regularized`. SA-3 does not exist.
- **The diagnostic flag still replays:** `check2d smoke --regularized` gives the same outcome as `7458a6d`. Its two smoke-grid FAILs predate the gate; this was reproduced on tosh, and the check pins the pair.
- **Library:** `strict=` is required by planar2d.Run, core1d.Run and ensemble2d.make (74 call sites, all explicit). `regularized=True` is required by lines.run, run_parallel (now checked before any worker starts), s1_jobs and call_crun (23 sites, all explicit).
- **Fixed:** `amtline.ilk/hooks.py` `k_crun` (crun's oracle) and `amtline/{bench_crun,dbg,evprobe_crun}.py` called `core.Run` through `hooks._core1d()` without `strict=`. Since `49e9519`, `ilk check proto/amtline.ilk --col crun` failed with 0 cases (reproduced on tosh). They now pass `strict=False`, the path crun mirrors. crun passes on tosh (x86_64_v3 and c99, 24 cases; ledger not merged).
- **Native crun:** no strict path is declared; it stays gated. The audit's markers are still present in the tier sources.
- **3D runner:** the MEET, meet_mesh, record3 and ensemble3 chain imports no regularized solver or native loader. It spawns nothing; its one exec is meet_mesh's reviewed re-exec of MEET's own source. Its floor/clamp markers are all reviewed tolerances that raise. MEET was not edited. Its speed/energy/volume stops are stops, not repairs, and its release rule and pinned boundary are declared model choices, flagged in STRICT-GATES §4.
- **Missing physics:** the report to Tom is SHATTER-STRICT §6; delivery is the orchestrator's.

2026-12-12, meet_causal fix (taken over from its author; details in [STRICT-GATES §4](../proto/amtflow/STRICT-GATES.md#4-the-current-3d-runner-reaches-no-regularized-fallback)):
- **Removed:** the clip `sqrt(max(c2_fast, 0))` and the 1e-300 drift denominator.
- **Stops:** a negative fastest c² or a nonfinite value stops the scan as `Unresolved`, with time, element, direction and the signed value.
- **Kept:** a negative slowest c² is recorded as instability (one frame, t = 0.07, −2.71e-5).
- **Zero references:** compared exactly.
- **Controls** (`meet_causal_check.py`: characteristics, scan_path, receipt_drift) pass on tosh.
- **Rerun on tosh:** the verdict and every old receipt value are identical. The old receipt is kept as `meet_causal-52d4c06.json`.
- **strict_gate:** now covers the MEET admission and causal diagnostics. 31/31 pass.
