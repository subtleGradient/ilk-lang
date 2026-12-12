# Singularity audit: campaign, elasticity and alternatives

2026-12-12 · [Work order](../../.tasks/task-amtflow-no-fudge.md) **audit complete, evidence holds retained** · [Evidence rules](AGENTS.md).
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

## Strict-2 accelerator parity

**Passed for the bounded M3e instrument at `0edefcf` (2026-12-12).** The [probe](diagnose/strict_parity.py) used the same exact Taylor–Green spectrum on both hosts, N16, 32 RK4 steps of 1/64, t = 0 through 0.5 in solver units. Each device ran float32 against its own host's eager float32 and float64 references. Both references use the same solver, so this checks execution parity, not the constitutive law. No campaign or holdout data.

| Receipt and execution | Frames | Boundary checks | Largest absolute error in any velocity or root coefficient vs CPU64 | Decision |
|---|---:|---:|---:|---|
| [tosh GTX 1080, CUDA 12.6, Torch 2.7.1](diagnose/receipts/strict-2-cuda-0edefcf.json), eager | 33/33 | 14/14 | 2.24×10⁻⁸ or less | Pass |
| tosh, compiled | — | — | — | **Unsupported**: compute capability 6.1, Triton requires ≥7.0 |
| tosh, actual eager fallback | 33/33 | 14/14 | 2.24×10⁻⁸ or less | Pass; zero difference from eager on all eight comparisons |
| [cake M4, MPS, Torch 2.15.0](diagnose/receipts/strict-2-mps-0edefcf.json), eager | 33/33 | 14/14 | 2.24×10⁻⁸ or less | Pass |
| cake, compiled point formulas | 33/33 | 14/14 | 2.24×10⁻⁸ or less | Pass; two new Dynamo graphs, root guards eager, implicit MPS CPU fallback disabled |

The limits were set at `3e4185f` and kept through the fix. Every frame contributed to maxima over the full spectra of u and b−I, kinetic and elastic energy, dissipation, filter loss, peak stress and minimum det C. The largest device error relative to its absolute allowance was 2.65% or less (MPS kinetic energy vs CPU64). Compiled MPS vs eager differed by at most 1.87×10⁻⁹ in any state coefficient. The final receipts agree on the input SHA-256 (`a8607e83…`), reference boundaries and limits. All 11 recorded source hashes on each host matched the Git revision. The [M3e energy reduction](elastic/m3e.py) explicitly finishes in CPU double precision on all paths.

**Failure and fix.** At `3e4185f`, [cake passed](diagnose/receipts/strict-2-mps-3e4185f.json) but [tosh failed](diagnose/receipts/strict-2-cuda-3e4185f.json) despite passing the trajectory comparisons. On tosh, `1 - u²/α` with a Python scalar divisor returned +2⁻²⁴ at float32 α and zero one float above, incorrectly admitting the latter. With a [device divisor](strict.py) it returns exactly zero and −2⁻²³ respectively. [Measurements](measure.py), both throttle readings and the standalone elastic bench use that fix on strict CUDA. CUDA checkpoint identity now includes `compliance_divisor=device`; pre-fix histories cannot resume into it. The initial CUDA receipt labels the failed fallback check under “compiled”; no CUDA compilation occurred. The new probe separates those outcomes.

The two readings (M2b at χ = 1) now give positive viscosity one float below the wall, zero at it and `Unresolved` above. The bench also stops above it. Other checks cover undefined χ, exact rest, a stalled clock, a singular filtered candidate, a real RK midpoint outside the domain, singular and indefinite roots, NaN and a rotation divisor lost to cancellation. Rejections must preserve input bytes and match CPU32 quantity, location and value; the probe also checks accepted clocks and bookkeeping on failed steps.

**Scope and replay.** No admission for accelerated campaign results, untested shapes, device float64, other compilers or the held alternatives. A `pass` on tosh covers eager and its fallback only. Unknown backends and unverified tiers cannot score. For `HOST DEVICE` = `tosh cuda` or `cake mps`, run from a clean source revision, one turn per host:

```sh
rev=$(git rev-parse HEAD)
tools/ilk-remote --lane amt-parity --no-merge --fetch "proto/amtflow/diagnose/receipts/strict-2-$DEVICE-${rev:0:7}.json" "$HOST" -- nice -n 10 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 AMTFLOW_COMMIT="$rev" ../amtflow-env/.venv/bin/python proto/amtflow/diagnose/strict_parity.py "$DEVICE"
```

The probe takes the exclusive host `amtflow-env/gpu.lock`, defers to a waiting large job and checks the 2.5 GiB CUDA margin. Busy exits 75, unavailable device 5, failure 1. Use a fresh revision for the fetch above; on filename collision the probe writes a timestamped sibling to preserve the prior receipt.

## Historical cavity and native exclusions

**Historical G1 is the cavity swirl test, distinct from the planar G1 refinement control.** The [cavity results](CAVITY-RESULTS.md) remain quarantined. As documented in the [shatter audit §7](SHATTER-STRICT.md#L129), [Line](cavity/radial.py) clips negative compliance, regularizes relaxation and step bounds, and never establishes nonnegative pressure throughout the medium. The 1% radius stop means continuation unresolved. Swirl half-life is not closure, and a yielded sheath under the clip is not evidence of survival. Law K avoids the compliance factor in its dynamics, not the other limitations. The [native formulas](../amtline.ilk/impl/c99/_line.h) and [stop code](../amtline.ilk/impl/c99/_lrun.h) reproduce those choices.

**Inventory, read only on cake.** The three series files are byte-identical to `4e5cbc1`, an ancestor of the first `lrun` implementation (`af5970c`). No row names a native tier, library or ledger status. Every ID fails the [campaign ID grammar](report/schema.py). The stop counts below are historical labels, not events inferred from the fields.

| Frozen series | Rows | Recorded source | Labelled “the cavity closed” |
|---|---:|---|---:|
| [0b runs](cavity/receipts/0b-runs.jsonl) | 668 | 533 at `38e99cd`, 135 at `0b59338` | 135 |
| [0b long](cavity/receipts/0b-long.jsonl) | 62 | `38e99cd` | 4 |
| [Attack 3](cavity/receipts/attack3-runs.jsonl) | 132 | `38e99cd` | 38 |

The later [native timing comparison](fast/receipts/native-0b.json) used c99 and matched only 656/668 historical labels. It did not produce G1. The [profile](fast/PROFILE.md) distinguishes its early float32 recipes from the later binary64 [contract](../amtline.ilk/spec.ilk), which records a case-29 miss. Neither tier agreement nor a checker pass would validate regularized physics.

**Coverage correction to §7 at `c98075a`.** [0a](cavity/rung0a.py), [0b](cavity/rung0b.py), [smooth control](cavity/smooth_control.py), attack 1 and the time runs of [attack 3](cavity/attacks.py) use `Line`. [0w](cavity/rung0w.py) imports constants, not `Line`; attack 2 and attack 3's modes are also frequency calculations. These paths use displaced wall evaluations or finite Q sentinels. [Sheath](cavity/sheath.py) is a separate Biot–Savart geometry test. None supplies a strict continuation or an independent G1 verdict. The step comparison and `0w check` are print-only instruments.

**Exclusions at `986a577`.** [Replay entrypoints](cavity/historical.py) require `--regularized` and write under `cavity/receipts/diagnostic/`. G1 stream output uses `~/amtflow-data/cavity-diagnostic/` and `smoke_only`; the [native comparator](fast/rung0b_native.py) writes a separate diagnostic file. Direct G1 workers and classification, and the raw [lines.call](../amtline/lines.py) beneath `run`/`run_parallel`, require `regularized=True`. The [oracle](../amtline.ilk/hooks.py), profiling and explicit replay remain diagnostic. Reopening requires a strict law and domain checks, including pressure and exact limits, unresolved stops with state, verified parity on any tier used, and a prospective freeze with fresh seeds where applicable.

**Verification on tosh**, lane `amt-parity`, `--no-merge`, nice 10, one thread, `../amtflow-cavity/.venv/bin/python`:

* `c98075a` added MEET admission and causal checks to the [register](STRICT-GATES.md). Its [receipt](shatter/receipts/strict_gate.json) hashes 31 source files, not every file in the call-site scan. All recorded hashes matched before the raw binding change. `49e9519` made `strict=` mandatory after the [profiler](fast/prof_core1d.py) was added at `efc2210`. Substituting the `c98075a` profiler in the scan gave exactly two offenders, lines 13 and 20. The pending timing-only `strict=False` edit (`9f590c8`, SHA-256 prefix `b481ace6f3b93764`) reproduced **31/31** check results.
* After `986a577`, only `amtline/lines.py` changed among the hashed sources (SHA-256 prefix `d022b3728177dae3`). Reran all seven groups of [strict_gate.py](shatter/strict_gate.py) in memory: **31/31**, identical check payloads, including 74 strict choices, 23 native choices and the two expected historical smoke failures. The old receipt remains tied to its original sources.
* The scan's native list does not include raw `lines.call`. [Supplementary tests](cavity/test_gates.py) passed **4/4**: 13 CLI refusals, direct binding/worker/classifier refusals, an isolated planted table replay and all 862 frozen rows excluded. No new campaign or native build.

## Verification and limits

Cake, arm64 CPU, Python 3.12.15, Torch 2.15.0, lane `amt-cross`, one thread, no ledger merge. From the root, substitute each script and arguments for `SCRIPT`:

```sh
tools/ilk-remote --lane amt-cross --no-merge cake -- nice env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 AMTFLOW_DEVICE=cpu ../amtflow-env/.venv/bin/python SCRIPT
```

* [Cross-path tests](test_strict_cross.py): **19/19 passed**. Exact throttle boundary and first float beyond it, N24 M2b A1 exit 6 with the input and cell location preserved, clock stalls, invalid candidates/tracers, checkpoint and report identity, truncated parity and zero reference, elastic zero mode, telegraph limit, singular inverse and rotation, bench state retention, alternative entrypoint refusals, P1 zero mode, P3 phase hole, P4 singular and missing observations. Separately, [P4 gate](alt/p4gate.py) exited 1 as required: no current planted receipt.
* [Elastic analytic suite](elastic/test_ve.py): homogeneous shear/extension and exchange worst error 9.11×10⁻¹⁴ or less. [Term checks](terms.py): force, energy and Maxwell exchange residuals 2.3×10⁻¹⁶, 2.2×10⁻¹⁶ and 5.9×10⁻¹⁵.
* [M3e against the independent bench integrator](elastic/m3e_check.py): at N48 / N72, relative differences in K −7.5×10⁻⁸ / +4.2×10⁻¹¹, elastic energy −4.1×10⁻⁷ / −2.2×10⁻⁹, peak stress +4.3×10⁻⁵ / +1.2×10⁻⁶. The two solvers share point formulas. Over 1–2 τ₀ the worst campaign budget residual relative to dissipated energy was 1.1×10⁻³ (N72 f64), 9.9×10⁻⁴ (N72 f32), 1.1×10⁻³ (N96 f32).
* [Verdict rules](report/test_verdicts.py) 32/32, [report assembly](report/test_build.py) 3/3, [P4 classifier](alt/test_p4classify.py) 10/10 planted checks passed. All-NaN/empty-slice warnings on deliberately unavailable metrics; these observations are not measurements.
* [Torch checker](check.py) `--device cpu`: all seven columns passed (186 cases, histogram at tolerance). `ilk/ilk.py align proto/amtflow.ilk` exits 2: all seven C99 implementations missing as documented in the [draft contract](../amtflow.ilk/spec.ilk). No native evidence claimed.
* At `0edefcf`, cake CPU in `amt-parity` passed **20/20** [cross-path tests](test_strict_cross.py), including the pre-fix CUDA checkpoint refusal and report exclusions for CUDA, MPS and missing backend identity.
* Historical M3e N144, 1 τ₀: [CUDA eager](diagnose/receipts/parity-tosh-cuda-n144.json) and [Metal compiled](diagnose/receipts/parity-cake-metal-n144.json) each compared 21 strict-1 vs legacy samples; only the two compliance minima differed. Metal eager ended at 18/21, so not full parity. The [comparison driver](diagnose/parity.py) now reports unmatched samples/columns and absolute differences at zero reference instead of dividing by `1e-300`. The new N16 probe does not establish N144 parity.
* [Shatter receipt](SHATTER-STRICT.md) §§7–9 covers historical G1, `lrun`, open-surface controls and flux losses. The [31-check register](STRICT-GATES.md) includes MEET admission and causal diagnostics and the native `crun` hold. Historical S1/SA-1/SA-2 and regularized cavity results remain diagnostic. Any new comparison needs a prospective freeze and fresh seeds.
