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

**So every M2b run so far depended on the floor** for at least 0.28 % of the volume at t = 0, A2 included. They are diagnostics only. M0, M1, M1b and M3e dynamics did not use any of the removed floors; for them only the `as_min`/`Vcav`/`alpha_s2` diagnostics change (raw values).

## Scope, jobs and amendments

- **Paused:** all queued M2a/M2b/M3 runs are held, and the two running M2b A2 runs (N 144) were parked at their checkpoints (exit 75, t = 2.85 and 2.7 τ₀). Nothing else was interrupted. Finished M2 data are kept as `legacy-floors` diagnostics; their report cells were already undecided.
- **M0, M1, M1b, M3e** runs continue. Historical ones are valid for what they measured; their `as_min`, `Vcav` and `alpha_s2` columns are clipped and must not be read as the physical α_s² (a single comparison is not mixed: the dynamics are identical in both modes).
- **Deployed** on `e4b261c`: the loop's accepted-commit list keeps the earlier commits (`loop/ACCEPT_LEGACY.txt`), so nothing was re-run.
- **Amendment needed before M2 returns:** a dated prereg that says what M2 does where α_s² < 0 (his texts do not say). Until then M2 stays held and is not a stratum that can be run. Resuming the two parked runs under strict mode would stop them at the first step where α_s² < 0; their checkpoints are legacy.
- **Not done:** the same audit for shatter, amtline and the alternatives (other owners); a strict-mode comparison at N 144 or above (N 96 smoke only); fused-Metal strict parity run on cake.
