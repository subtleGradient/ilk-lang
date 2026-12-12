# Singularity audit: campaign, elasticity and alternatives

2026-12-12 · [Work order](../../.tasks/task-amtflow-no-fudge.md) **in progress** · [Evidence rules](AGENTS.md).
This is a numerical audit. No new matter, cavity, lifetime or holdout result.

## What the limit says

At `02617fb` the [preprint](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307)
and [Lean theorem](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Electromagnetism.lean#L540)
require positive compliance for the reciprocal identities. The **cleared** determinant polynomial can be evaluated at zero; the reciprocal cannot.
The [Mach law](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L196)
permits zero viscosity in the throttle reading at zero radicand, not a real square root below it.
[Static traction balance](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L642)
assumes an interface and [Rayleigh collapse](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L217)
assumes an existing sphere. Neither evolves a new interface. Zero pressure, a low density sample or a rate crossing does not establish empty space.

## Campaign and elastic paths

The [first audit](NO-FUDGE-AUDIT.md) remains the receipt for `strict-1`. These changes use **`strict-2`**; do not transplant prior parity results to this identity.

| Path | Boundary and evidence decision |
|---|---|
| [Campaign step](solver.py) and [runner](run.py) | Zero advection has no CFL bound. A finite target may bound it. Nonfinite, unrepresentable or stalled advances stop before accepting a step; only a finished batch lane may wait for another. Compare with the requested sampling clock in the solver precision, including a final partial interval. Exhausting the step budget cannot call the sample callback. Check the RK sum before publishing fields, time or dissipation. Exit 6 records the accepted clock, not the preceding observation time; retain spectra and optional tracers. At step zero this is the supplied input, possibly inadmissible. |
| [Throttle](terms.py) | M2a/M2b: exact zero at the bound, unresolved for a negative or nonfinite radicand (including undefined χ), check stages and final sum. The old M3 stress wave estimate also clipped negative maximum trace. Stop instead. **All M2/M3 verdicts held**, including a nominally completed strict diagnostic. M3's solvent share/diffusion and stress positivity are not verified physics. |
| [Elastic bench](elastic/ve.py) | Contrary to item 10 of the first audit, a `1e-30` lower bound also affected **nonzero** modes. Invert every positive squared wavenumber as is; omit the mean. Remove the budget and spectral-tail denominator floors: absent normalization is unknown. Zero explicit step is not an invitation to retry with an automatic step. [Telegraph](elastic/telegraph.py) uses sinh(dt)/d → t only at d = 0. [Bench receipts](elastic/cases.py) now identify mode and diagnostic scope. [Knot](elastic/knot.py) keeps the two independent spectra on unresolved stops. The bench's τ/log variants, imposed forcing, solvent, diffusion and filter experiments are instruments. |
| [M3e](elastic/m3e.py) | For the symmetric root connected to rest, require positive finite leading principal minors before inversion, and positive finite rotation divisor (2D trace or 3D determinant of tr(b)I−b). Check each RK evaluation and the filtered candidate. The [fusion hook](fast/fused.py) compiles the arithmetic inside the guard. The Hou–Li support cutoff is a declared filter; its loss is booked, not a physical channel. These tests do not establish det C ≥ 1 under discretization. |
| [Report](report/build.py), [M3e reader](elastic/m3e_read.py), [rules](report/verdicts.py) | Resume requires matching checkpoint, stream and execution identity before stream truncation, including backend and model terms. Unknown identities and unresolved events cannot score. M3e needs `strict-2` CPU eager provenance; accelerated `strict-2` results are held. Rejected runs cannot enter the M3e side comparison. A missing same-kind control is not zero; a zero or unknown SCR denominator does not produce infinite evidence. Preserve undefined log-floor observations. No retrospective rescoring of stored reports. |

Historical scope: M0/M1/M1b retain the first audit's dynamics-only allowance, with pre-strict clipped channels masked. The [CPU reference histogram](ref/spec.py) now maps zero to the first bin via log₂(0) = −∞, just like the Torch implementation. `AMTFLOW_LEGACY_FLOORS=1` is a replay option, not permission to resume a strict stream. Preserve parked M2 checkpoints; use separate data roots. Before reopening, freeze the domain/stop and missing-data policy, any proposed extension and its source, grid/step controls, admissibility and fresh perturbation seeds. No reusing the N96 A1/A2 probes or selecting only runs that stayed inside.

New elastic bench JSON files include the solver identity in the filename. The mill, pair and knot drivers save `uh` and `Sh` on an unresolved step. Missing gap samples stay unknown. A nonfinite topology observation cannot count as a change of knot; the report excludes incomplete lifetime observations. Empty histograms, two zero shell spectra and zero pooled variance give undefined distances or effect sizes.

## Alternative paths

[Frozen results](ALT-RESULTS.md), [amendments](ALT-PREREG.md) and [departures](ALT-LEDGER.md) stay historical. [Holds](alt/quarantine.py) act before dispatch and table writes. Planted or in-memory probes do not lift them.

* **P1 [sine-Gordon bench](alt/sg_bench.py):** B2's zero-frequency rotation has the exact value dt; the A1 sponge is an imposed boundary sink. The old path could synthesize a frame with zero counts and perfect pair bookkeeping after a stop. Hold `run`, `push`, `table` and non-smoke simulation; no new score from the two used blocks (seeds 0–15). A future instrument freeze needs independent seeds, valid adjacent frames, explicit stopped-state retention and exclusion of boundary-affected tracks.
* **P3 [phase fluid](alt/phase2d.py):** the complex evolution itself does not divide by density. The zero mode of the potential inversion fixes its mean. At ψ = 0 phase is undefined; a circulation loop touching a hole or giving nonfinite data has no measurement. No norm restoration. The old sweep could attribute one batch failure to all seeds, drop failures from tables, and mix old rows by ID. Hold `run`, `ref`, stream batches and `table`. The 144 repaired GPU runs and the 26 CPU references (in particular their circulation fields) cannot seed a new verdict. Require per-lane state/stop receipts, actual sampling times, CPU/accelerator agreement and a fresh block beyond the exposed seeds before reuse.
* **P4 [director](alt/director.py):** guard the singular load derivatives, determinant, momentum convergence and director normalization. The unit-vector projection is the declared manifold discretization; planted energy-descent restarts are not dynamics. The old batch checked the tangent Hessian and wall only at frames, after committing the candidate, and changed dt after hashing the recipe. **Hold `run`, direct `evidence_batch` and `table`**. The [planted gate](alt/p4gate.py) checks identity and coverage but cannot authorize evidence. [Classification](alt/p4classify.py) leaves unresolved lanes, detector overflow, undefined energies/charges and incomplete cadence undecided for the affected observations. Reopening requires stage-wise positive tangent Hessian, an admissible momentum branch, atomic per-lane stops with state, identity over the actual recipe, new planted parity and fresh seeds. The analytic cone/charge objections stand independently.

## Verification and outstanding evidence

Cake, arm64 CPU, Python 3.12.15, Torch 2.15.0, lane `amt-cross`, one thread, no ledger merge. From the root, substitute each script and arguments for `SCRIPT`:

```sh
tools/ilk-remote --lane amt-cross --no-merge cake -- nice env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 AMTFLOW_DEVICE=cpu ../amtflow-env/.venv/bin/python SCRIPT
```

* [Cross-path tests](test_strict_cross.py): **19/19 passed**. Exact throttle boundary and first float beyond it, N24 M2b A1 exit 6 with the input and cell location preserved, clock stalls, invalid candidates/tracers, checkpoint and report identity, truncated parity and zero reference, elastic zero mode, telegraph limit, singular inverse and rotation, bench state retention, alternative entrypoint refusals, P1 zero mode, P3 phase hole, P4 singular and missing observations. Separately, [P4 gate](alt/p4gate.py) exited 1 as required: no current planted receipt.
* [Elastic analytic suite](elastic/test_ve.py): homogeneous shear/extension and exchange worst error 9.11×10⁻¹⁴ or less. [Term checks](terms.py): force, energy and Maxwell exchange residuals 2.3×10⁻¹⁶, 2.2×10⁻¹⁶ and 5.9×10⁻¹⁵.
* [M3e against the independent bench integrator](elastic/m3e_check.py): at N48 / N72, relative differences in K −7.5×10⁻⁸ / +4.2×10⁻¹¹, elastic energy −4.1×10⁻⁷ / −2.2×10⁻⁹, peak stress +4.3×10⁻⁵ / +1.2×10⁻⁶. The two solvers share point formulas. Over 1–2 τ₀ the worst campaign budget residual relative to dissipated energy was 1.1×10⁻³ (N72 f64), 9.9×10⁻⁴ (N72 f32), 1.1×10⁻³ (N96 f32).
* [Verdict rules](report/test_verdicts.py) 32/32, [report assembly](report/test_build.py) 3/3, [P4 classifier](alt/test_p4classify.py) 10/10 planted checks passed. All-NaN/empty-slice warnings on deliberately unavailable metrics; these observations are not measurements.
* [Torch checker](check.py) `--device cpu`: all seven columns passed (186 cases, histogram at tolerance). `ilk/ilk.py align proto/amtflow.ilk` exits 2: all seven C99 implementations missing as documented in the [draft contract](../amtflow.ilk/spec.ilk). No native evidence claimed.
* Historical M3e N144, 1 τ₀: [CUDA eager](diagnose/receipts/parity-tosh-cuda-n144.json) and [Metal compiled](diagnose/receipts/parity-cake-metal-n144.json) each compared 21 strict-1 vs legacy samples; only the two compliance minima differed. Metal eager ended at 18/21, so not full parity. The [comparison driver](diagnose/parity.py) now reports unmatched samples/columns and absolute differences at zero reference instead of dividing by `1e-300`. **Open:** fresh accelerated boundary and full-trajectory parity for `strict-2`, including fused vs eager and fallback provenance. The single-thread checks here are CPU only.
* [Shatter receipt](SHATTER-STRICT.md) §§7–9 covers historical G1, `lrun`, open-surface controls and flux losses; [shatter strict](../../.tasks/task-shatter-strict.md) owns its remaining gates, including native `crun`. Historical S1/SA-1/SA-2 and regularized cavity results remain diagnostic. Any new comparison needs a prospective freeze and fresh seeds.
