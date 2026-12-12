# No-fudge audit: the campaign solver, the elastic medium and the loop (2026-12-12)

Tom's rule: no floor, clamp, epsilon or flush that exists to keep an infinity, a division by zero or an undefined law out of the arithmetic. Where a law is singular or undefined the code takes an exact branch that the source justifies, or stops as **unresolved** with a diagnostic state, never counted as physical. Scope: `solver.py`, `terms.py`, `measure.py`, `cores.py`, `topo.py`, `nucleon.py`, `run.py`, `elastic/ve.py` and `m3e.py`, the fused Metal path (`fast/fused.py`), the loop and the report. Not covered here: the shatter, amtline and alternatives paths (other owners; [task-amtflow-no-fudge](../../.tasks/task-amtflow-no-fudge.md) lists them).

## What the sources say

- **CM l.199, PP l.155:** ν_eff = α_s ν with α_s² = 1 − Ma² − M_s². α_s² = 0 gives ν_eff = 0 exactly. For α_s² < 0 neither the TeX nor the Lean gives a value; a floor, a clip to 0 or any other repair is ours. [The task's own source note](../../.tasks/task-amtflow-no-fudge.md) adds that neither source evolves a flow through cavitation.
- The Maxwell law of M3e (CM l.828, l.951, CM l.764 Almansi strain) has no singular coefficient: x/(e^x − 1) has a removable singularity at x = 0 with value 1.

## Findings

| # | Site | What it did | Disposition |
|---|---|---|---|
| 1 | `terms.Throttle.nu`, `ve.py` throttle (M2a, M2b) | α_s² clipped at 0, ν_eff floored at 10⁻³ ν (`FLOOR`), the floor also the integrating-factor viscosity | **Removed.** Strict: ν_eff = α_s ν exactly; α_s² < 0 anywhere raises `Unresolved` (exit 6, receipt, stream closed `unresolved`). No floor, so the integrating-factor reference is 0 (all viscosity explicit) |
| 2 | `measure.compliance`, `cores.core_job` (`as_min`, `Vcav`, `alpha_s2` attributes) | α_s² clipped at 0 in diagnostics, so `as_min` read 0 where the flow was beyond the bound | **Removed.** Strict reports the raw value; negative means beyond his bound. Seen: `as_min` −1048 at t = 0 for n at A1 where the stored historical diag reads 0 |
| 3 | `solver.cfl_dt`, `ve.dt_max` | `clamp_min(1e-12)` / `+ 1e-30` on the peak speed | **Exact branch.** u = 0 gives no advective limit (dt = ∞), bounded by `dt_max` or `t_end`; the elastic wave speed is > 0 |
| 4 | `ve.py` log scheme, x/(e^x − 1) | Taylor 1 − x/2 below 1e-4 (truncation error about 1e-9) | **Exact.** x/expm1(x) everywhere; only x = 0 is a branch (value 1). Affects the `log` scheme only; M3e uses `sqrt` |
| 5 | `cores.py` | torsion denominator `max(cn, 1e-9)`; tangent `max(\|T\|, 1e-12)`; core radius from `max(\|ω\|, 1e-9)` | **Removed.** Torsion at an inflection is NaN (undefined); a zero tangent or vorticity stays NaN/∞ |
| 6 | `topo.py` | `h/(s + 1e-30)`; `max(\|x\|, 1e-300)` in the Gauss integral | **Exact branch.** s = 0: no correction; a collinear (zero cross product) pair contributes exactly 0 solid angle |
| 7 | `nucleon.py` | torsion set to 0 where curvature < 1e-12 | **Removed:** NaN |
| 8 | `run.py` | energy-budget ratio `max(E_int, 1e-30)`; kmax η `max(ε, 1e-30)`; streamline direction `clamp_min(1e-9)` | **Removed:** ratio with a zero denominator is NaN; a stagnation point ends the streamline in NaN |
| 9 | histograms (`solver.spectrum`, `measure.Meter`): `clamp_min(1e-30)` before log | zero → −∞ → first bin | Floor removed (zero goes to the first bin by itself). The bin range clamp is a stated range convention of the histogram, not a singularity repair, and stays |
| 10 | `ve.py` `k2i` (`k = 0` inverse Laplacian) | `where(k2 > 0, 1/k2, 0)` | Kept: the k = 0 mode of the pressure/stream inverse is exactly the mean, a justified exact branch |
| 11 | `m3e.py`, `ve.py` dealias radius `clamp_max(1)` | cap of the filter argument | Kept: defines the filter's support, no singularity |
| 12 | `fast/fused.py` (torch.compile on Metal) | none found; it fuses the same point formulas as `ve.local_rate`/`ve.stress` | No change; it is parity-checked against eager by its owner |

Tracker v2 (the mirror fix, `AMTFLOW_TRACKER=v2`) has no floors.

## Behaviour and identity

- **Strict is the default.** `AMTFLOW_LEGACY_FLOORS=1` restores every old expression verbatim, for replaying historical runs only. `run.json` carries `solver_identity` (`strict-1` or `legacy-floors`; absent in every earlier run, which are legacy). A legacy-floors run is never a verdict input.
- **`Unresolved`** becomes loop result state `unresolved` (not retried, not a result, counted in `loop status`), report status `unresolved`, and an `unresolved` event and receipt (`receipts/aborts/RUN.unresolved.json`) with α_s² minimum, volume fraction, time and step.

## Validation (remote, tosh, CPU float64, N 96, 0.5 τ₀, same code both modes)

| Case | Result |
|---|---|
| M0 Re 2000 n, legacy vs strict | all diagnostics bit-identical except `as_min` and `as_min_M2a` (clip removed); same events |
| M1 n A2, legacy vs strict | the same |
| Legacy replay vs the stored historical run (cake CPU, f64) | E, Z, H, wmax, eps agree to 6e-16 relative; `as_min` 0 in both |
| M2b p A1, strict | **unresolved at t = 0**: α_s² min −1075, 2.9 % of the volume |
| M2b p A2, strict | **unresolved at t = 0**: α_s² min −1.62, 0.28 % of the volume |
| the same two, legacy | run to the end |

**What these two probes show, and no more.** The two N 96 proton probes directly show these volume fractions: α_s² < 0 over 2.9 % of the cells at A1 and 0.28 % at A2, at t = 0. Nothing here is a universal lower bound on the negative volume, and no activation of the floor is inferred for any other run, grid or time. The legacy M2a/M2b runs are quarantined as diagnostics because they *could* have used the floor (it was in the code path), not because a count of activations was made. The two parked N 144 runs, for example, were not shown to activate it. M0, M1, M1b and M3e dynamics do not contain the removed floors; for them only the `as_min`/`Vcav`/`alpha_s2` diagnostics change.

## The A2 initial state, from the initial field itself (`diagnose/m2b_t0.py`, CPU float64, no time stepping)

Prescribed and OURS, stated apart:

| Quantity | Value | Status |
|---|---|---|
| Γ at A2 = 2π r_t v_s, v_s = √α = 0.08542 c (the nominal wall speed) | prescribed Γ/(2πσ) = 1.000 v_s at σ = r_t | **prescribed** (PREREG §2 A2, NG l.472) |
| the Gaussian core, σ = r_t | | OURS (his leading order, GOVERNING §4) |
| M_s² = u²/v_s² as the shear load, Ma² = u² | | his law's two terms (CM l.199: α_s² = 1 − Ma² − M_s²) |
| **χ = ω²/(ω² + ω_c²), ω_c = 0.05 ω₀** | χ ≈ 0.97 at the minimum | **OURS**: the weight that applies the M_s² load only where there is vorticity (A-001 reading M2b); neither the form of χ nor the 5 % is in his texts |
| M2a: χ ≡ 1 everywhere | | OURS (the other reading) |

Measured at t = 0 (p, A2; n in brackets). The same numbers at N 96, 144 and 192 (grid-independent to 4 digits, since the initial field is analytic):

- **Peak |u|** is 0.1423 c = **1.67 v_s** (n: 1.47 v_s), not the 0.638 v_s a single isolated Gaussian tube with Γ/(2πσ) = v_s would give. The excess factor of about 2.6 is the knot's own induced velocity (the other strands and the curvature), not a resolution effect.
- **It sits off the core**, at 1.2–1.5 σ from the centre line, on the outside of the tube where the strands of the trefoil are closest, not at the nominal wall (r = σ) of an isolated tube.
- **At the α_s² minimum** (−1.62; n −1.10), about 1.2 σ from the centre line: |u| = 1.64 v_s, χ = 0.970, the Ma² part is 6e-4 and the M_s² part is **2.62**. So the load is entirely the shear term M_s²; Ma² is negligible (v_s² = α = 1/137).
- **Negative α_s² covers 0.28 % of the volume** (n: 0.38 %), where |u|/v_s lies between 1.00 and 1.67 and χ ≥ 0.53. In M2a's reading (χ ≡ 1) the same cells are 0.36 % (n 0.57 %).
- At A1 (N 96, p only) the prescribed Γ/(2πσ) is 20.3 v_s, the peak |u| is 33.8 v_s, the minimum α_s² is −1075, and 2.9 % of the volume is negative (and χ plays no role at the minimum: M_s² is 1076).

So A2 is not "the wall speed capped at v_s" in the flow: the cap is prescribed on one tube's Γ, and the knot's induction takes the actual speed to 1.5–1.7 v_s. That is the geometry of the IC, not a bug; whether his A2 means a cap on the speed in the field (not stated in his text) is a question for GOVERNING, not for the code.

## Unresolved records (AGENTS.md)

AGENTS.md asks for the offending quantity, location, time, step, resolution and recipe, the last valid state preserved, and "unresolved" reported (never survival or rejection). An unresolved run now writes, in its `unresolved` event and in `receipts/aborts/RUN.unresolved.json`: `quantity`, `value_min`, `cell_index`, `cell_position_fm`, `cell_fraction_negative`, `u_over_vs_at_min`, `chi_at_min`, `omega_c`, `t_tau0`, `step`, `resolution_N`, `box_fm`, `dx_fm`, a `recipe` (run, level, reading, amplitude, IC, seed, CFL, precision, solver identity, commit, model terms with provenance), and `last_valid_state`, a file with the field before the step that could not be taken. Checked on tosh with the N 96 A2 proton. The report marks such a run `unresolved` and never reads it as a result.

## Report gating of legacy results

`report/build.py`: a run without `solver_identity = strict-1` is `legacy-floors`. At M2a/M2b/M3 it is rejected from every statistic (listed with the reason); at every other level its dynamics are kept but its `as_min`, `as_min_M2a`, `Vcav`, `Vcav_M2a`, `V_floor` series read NaN (so no verdict metric can use a clipped diagnostic). The `runs` table carries `solver_identity`. Test: `report/test_build.py::NoFudgeGate`.

## AMT path at N 144, strict against legacy, and the Metal fusion (2026-12-12)

`diagnose/parity.py`, M3e (his elastic medium) `n.M3e.R1.A2.N144.s0`, 1.0 τ₀ (21 rows), float32, the same code in both modes; receipts [tosh](../amtflow/diagnose/receipts/parity-tosh-cuda-n144.json), [cake](../amtflow/diagnose/receipts/parity-cake-metal-n144.json). No plain-fluid run was used.

| Host and path | Strict against legacy |
|---|---|
| tosh, CUDA, eager | every scalar bit-identical except `as_min` and `as_min_M2a` (legacy clipped them; strict reports the raw value); same events |
| cake, Metal, fused (`compiled:mps`) | the same: every scalar bit-identical except `as_min`, `as_min_M2a`; the fusion's formulas contain no floor, so strict does not change them |
| cake, Metal, strict, fused against eager (`AMTFLOW_NOFUSE=1`) | the eager run stopped at 18 of 21 rows (exit 5, out of memory: the reason for the fusion); over those 18 rows the scalars differ from the fused run by 1e-9 to 1e-6 relative (E 2e-7, Z 9e-8, Gc 1e-8), the fusion's stated float32 reordering. The near-zero checks `c3_err`, `div_rms` and `energy_budget_err` differ more in relative terms (they are round-off residuals) |

So strict mode changes no AMT dynamics at N 144 on either backend, and the fused Metal path is not altered by it. Not shown: a strict run through to 10 τ₀ or at N 192, and the eager Metal run to the end.

## Scope, jobs and amendments

- **Paused:** all queued M2a/M2b/M3 runs are held, and the two running M2b A2 runs (N 144) were parked at their checkpoints (exit 75, t = 2.85 and 2.7 τ₀). Nothing else was interrupted. Finished M2 data are kept as `legacy-floors` diagnostics; their report cells were already undecided.
- **M0, M1, M1b, M3e** runs continue. Historical ones are valid for what they measured; their `as_min`, `Vcav` and `alpha_s2` columns are clipped and must not be read as the physical α_s² (a single comparison is not mixed: the dynamics are identical in both modes).
- **Deployed** on `e4b261c`: the loop's accepted-commit list keeps the earlier commits (`loop/ACCEPT_LEGACY.txt`), so nothing was re-run.
- **Amendment needed before M2 returns:** a dated prereg that says what M2 does where α_s² < 0 (his texts do not say). Until then M2 stays held and is not a stratum that can be run. Resuming the two parked runs under strict mode would stop them at the first step where α_s² < 0; their checkpoints are legacy.
- **Not done:** the same audit for shatter, amtline and the alternatives (other owners); strict comparisons beyond N 144 and 1 τ₀ for M3e; the eager Metal run to the end.
