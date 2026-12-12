# Strict gates of the historical shatter paths

2026-12-12, UNRATIFIED. This is the register of what the shatter lane keeps from being used as evidence, and the check that proves the gates still hold. Rule: [AGENTS.md](AGENTS.md) (Tom, zero fudge factors). Task: [task-shatter-strict](../../.tasks/task-shatter-strict.md). The audit behind it, covering what each path regularizes and what strict does instead, is [SHATTER-STRICT.md](SHATTER-STRICT.md). Paths outside the shatter lane (`amtflow/solver.py`, `alt/`, `elastic/`, `cavity/`) belong to the cross-solver audit, [task-amtflow-no-fudge](../../.tasks/task-amtflow-no-fudge.md).

**Check:** [shatter/strict_gate.py](shatter/strict_gate.py). It runs no solver and plants nothing, and each gate that fires costs one process start.

```sh
tools/ilk-remote --lane NAME --no-merge tosh -- nice PY proto/amtflow/shatter/strict_gate.py         # every check -> shatter/receipts/strict_gate.json
PY proto/amtflow/shatter/strict_gate.py smoke                                                          # in-process checks only; writes nothing
```

`PY` needs NumPy, SciPy and numba (core1d imports numba). On tosh, `ilk-python` has no numba, so the receipt below used `~/ilk-lanes/amtflow-cavity/.venv/bin/python`.

**Receipt:** `shatter/receipts/strict_gate.json` (tosh, linux-x86_64, 2026-12-12). **31 of 31 checks pass** (rerun after the meet_causal fix, §4). The lane copy has no `.git`, so `commit` is empty. The receipt names the code it checked by the sha256 of every file it read (`sources`).

## 1. Entrypoints that refuse to run as evidence

Each entrypoint below was called the way its receipts were made. Each exits nonzero, says `gated`, and names the flag that replays it as a labelled diagnostic.

| Entrypoint | Called as | Why it is gated | Diagnostic replay |
|---|---|---|---|
| [razors2d.py](shatter/razors2d.py) | `run` | E1/E3 (SA-1, SA-2) ran planar2d's regularized path: the density floor and the pressure cut-off. Strict E1/E3 also need a dated amendment SA-3 with fresh seeds, and none exists (the check also reads [SHATTER-LEDGER.md](SHATTER-LEDGER.md)) | `--regularized` → `receipts/e13diag-*.jsonl` |
| [sweep1d.py](shatter/sweep1d.py) | `run`, `confirm` | S1 (numba oracle): core1d regularized, with artificial viscosity c_q = 1, c_l = 0.1 | `--regularized` |
| [s1native.py](shatter/s1native.py) | `run`, `confirm` | S1 through the native `crun`, which has no strict path (§3) | `--regularized` |
| [check1d.py](shatter/check1d.py) | (no arguments) | known-answer checks of core1d's regularized path | `--regularized` |
| [check2d.py](shatter/check2d.py) | `full` (and `smoke`) | known-answer checks of planar2d's regularized path | `smoke\|full --regularized` |
| [floor2d.py](shatter/floor2d.py) | (no arguments) | a planted hollow-vortex quartet, which needs the density floor to exist at all | `--regularized` |
| [audit2d.py](shatter/audit2d.py) | `full` (and `smoke`) | lineage and cut audit: planted voids, regularized path | `[smoke\|full] --regularized` |
| [probe2d.py](shatter/probe2d.py) | `[N]` | closure probe 3, which reads the pressure cut-off itself | `[N] --regularized` |
| [fast/sweepd.py](fast/sweepd.py) | `deal`, `run` | rung 0b / S1 through the native `lrun`, which mirrors cavity/radial.py's regularized `Line` | `--regularized` |

Each gate message also names the strict replacement where one exists: [strictcheck.py](shatter/strictcheck.py), [surface1d.py](shatter/surface1d.py), [flux2d.py](shatter/flux2d.py), [dt2d.py](shatter/dt2d.py).

**The flag still works:** `check2d.py smoke --regularized` runs to its end with the same outcome as the ungated code. Two of its eleven checks FAIL on the smoke grids (16, 32): the hollow-vortex floor and the Rayleigh time against 1D. These two failures predate the gate. The unmodified `check2d.py`, `planar2d.py`, `core1d.py` and `ensemble2d.py` of `7458a6d` print the same two FAILs with the same numbers (tosh). Their pass marks are set on the full grids. The check pins this pair (`SMOKE2D_KNOWN_FAILS`), so a gate that changed the diagnostic would show up.

## 2. Library gates

| Call | Without the explicit choice |
|---|---|
| `planar2d.Run(...)`, `core1d.Run(...)`, `ensemble2d.make(...)` | `TypeError`: `strict=` has no default |
| `core1d.Run(Law(), ..., strict=True)` (his defaults c_q = 1, c_l = 0.1) | `ValueError`: artificial viscosity is refused |
| `ensemble2d.make("G6", ..., dP=-3, strict=True)` | `Unresolved`: a start asking for P ≤ 0 is refused, not clamped |
| `lines.run`, `lines.run_parallel` (native `lrun`) | `PermissionError` without `regularized=True`. `run_parallel` now checks before any worker starts (it used to fail inside each worker) |
| `lines.s1_jobs`, `lines.call_crun` (native `crun`) | `PermissionError` without `regularized=True`, before any native load |

**Call sites:** an AST scan covers every Python file under `proto/`, including `amtline.ilk/hooks.py` and the `core = hooks._core1d()` alias. Results:
- All 74 constructions of `planar2d.Run`, `core1d.Run` and `ensemble2d.make` pass `strict=` explicitly. One reviewed indirection remains: `strictcheck.legacy_hash` passes `strict=False` through `**kw` so that it also runs against pre-strict code.
- All 23 native `lrun`/`crun` call sites pass `regularized=` explicitly.

**Found and fixed while extending the scan:** `amtline.ilk/hooks.py` (`k_crun`, the executable spec of column `crun`) and three `amtline` tools (`bench_crun.py`, `dbg.py`, `evprobe_crun.py`) loaded core1d through `hooks._core1d()` and called `core.Run` without `strict=`. The earlier scan did not see that alias. Since `49e9519` removed the default, `ilk check proto/amtline.ilk --col crun` had failed with 0 cases on every tier: the oracle raised `TypeError` (reproduced on tosh with HEAD's hooks.py). The four call sites now pass `strict=False`. That is the path `crun` mirrors, and it replays the old default bit for bit (SHATTER-STRICT §1). After the fix, `crun` passes on tosh: x86_64_v3 and c99, 24 cases each, worst excess over tol −8.41e-11. The ledger was not merged.

## 3. The native `crun`: no strict path, so gated

- **What `crun` carries:** the regularizations that SHATTER-STRICT §2 lists for it. These are artificial viscosity, the 1e-12 start floor, the 1e-300 clamps, 1e-12 on α_s and in the CFL denominator, and a stop at r_wall < 0.01 a₀ that S1 reads as a death. The check reads each of these markers back from the tier sources. If one disappears, the audit is stale and the check fails.
- **No strict path is declared,** in spec.ilk or in any tier.
- **Reaching it:** only through `lines.call_crun(..., regularized=True)`, or through `ilk check`. `ilk check` compares the tiers with the regularized oracle. That is an instrument identity test, not physical evidence.
- **A strict `crun`** would need a spec.ilk change, every tier rebuilt, and a native re-check on tosh and cake. It is not built. Until it is, S1 stays gated.

## 4. The current 3D runner reaches no regularized fallback

**The chain:**
- MEET: [meet.py](shatter/meet.py), [meet_witness.py](shatter/meet_witness.py), [check_meet.py](shatter/check_meet.py);
- the mesh challenge: [meet_mesh.py](shatter/meet_mesh.py), [meet_mesh_report.py](shatter/meet_mesh_report.py);
- the replay record: [record3.py](shatter/record3.py), [record3_check.py](shatter/record3_check.py);
- the E3 impulse: [ensemble3.py](shatter/ensemble3.py), [ensemble3_check.py](shatter/ensemble3_check.py);
- the material modules: [material_faces.py](shatter/material_faces.py), [material_sample.py](shatter/material_sample.py), [check_material_faces.py](shatter/check_material_faces.py);
- the MEET diagnostics that judge it: [meet_admission.py](shatter/meet_admission.py), [meet_admission_check.py](shatter/meet_admission_check.py), [meet_causal.py](shatter/meet_causal.py), [meet_causal_check.py](shatter/meet_causal_check.py).

**Results** (read only for MEET, its mesh challenge and the material files, which were not edited; meet_causal was fixed, below):
- **Import closure:** the transitive closure over the repo's module directories (`shatter/`, `amtflow/`, `cavity/`, `fast/`, `amtline/`) reaches 16 files. All of them are in `shatter/`, and none is a regularized 1D/planar solver or the native loader. Outside the repo it imports only the standard library and NumPy.
- **No spawning:** nothing in the chain uses `subprocess`, `ctypes`, `multiprocessing`, `importlib` or `eval`. One reviewed `exec` exists: `meet_mesh.instrument` reads `meet.run`'s own source with `inspect`, applies literal anchor replacements that raise if MEET changes, and execs it in meet's own namespace. It reaches nothing new.
- **No state changes past a singularity:** every floor, clamp, offset or tolerance marker in the chain's non-test code was reviewed. Each is a measurement tolerance that raises, or a finite-difference step inside the work witness:
    - meet_witness: the ±1e-7 difference, `isclose` rtol 1e-6, and the 1e-12 volume identity;
    - ensemble3: the 1e-12 real-synthesis check and the rms `rel_tol`;
    - meet_admission: the 1e-5 tangent difference step and its 1e-9, 1e-12 and rtol 1e-12 identities;
    - meet_causal: the complex and central steps (1e-30, 1e-6), the route tolerances `TOL`, the rest identities, the 1e-6 replay drift bound, and the verdict margin (1e3 × tangent error + 1e-9). The margin only makes rejection harder.

  A new marker fails the check until someone reads it and lists it.

**meet_causal.py fixed (2026-12-12; the original author is on other work, so this lane took it over).** Both markers that the first pass of this register flagged are gone:
- **Line 273 (old):** the lab-frame front speed used `np.sqrt(np.maximum(c2_fast, 0))`, a silent clip. Now `scan` checks every frame's squared speeds over all directions before any square root, through `characteristics()`:
    - A nonfinite value stops the scan as `Unresolved`, with time, element, direction index and normal, mode, and the signed value.
    - So does a negative fastest mode, which means no real wave in that direction. The report names the frame's most negative direction and the count of such pairs.
    - Nonfinite stored inputs and an inverted element stop the same way.
    - A negative slowest mode is a transverse instability. It is kept as measured: each frame row records `unstable_elements`, `unstable_pairs` and `most_negative_slowest` (time, element, direction, normal, value), and the verdict records `history_min_slowest_c2` and `history_unstable_frames`.
- **Line 240 (old):** the replay comparison divided by `max(|b|, 1e-300)`. Now `drift()` requires a zero reference to be met exactly, and a nonfinite leaf on either side fails. Under the old rule, a regenerated 1e-310 or 5e-307 against an exact 0 passed as a drift below 1e-6.
- **Controls** in [meet_causal_check.py](shatter/meet_causal_check.py), on tosh under `-O`, all pass:
    - `characteristics`: a planted negative fastest, NaN, +inf and −inf are reported with the exact element, direction, mode and signed value. A negative slowest and an exact-zero fastest come back untouched.
    - `scan_path` runs the real scan on single-element frames at F = I with frozen memory m:
        - m = diag(1, −½, −½) gives slowest c² = −α along x, recorded as instability;
        - m = diag(100, −50, −50) stops with fastest c² = 1 + α/3 + α(1 − 200) = −0.44974 at direction x, equal to the analytic value;
        - a −inf velocity stops with its element.
    - `receipt_drift`: 1e-310, 5e-307 and 1e-300 against 0, NaN and inf are all rejected; −0 = 0 is accepted.

  The first run of the controls also caught a weak report. The scan had stopped at the first 100-direction chunk with a negative fastest, so it named that chunk's worst direction rather than the frame's. It now checks the whole frame.
- **Rerun** (tosh, `ilk-python -O`, one BLAS thread, 1 min 44 s): the verdict is unchanged.
    - **Receipt:** [shatter/meet_causal.json](shatter/meet_causal.json). The previous receipt is kept byte for byte as [shatter/meet_causal-52d4c06.json](shatter/meet_causal-52d4c06.json).
    - **Every value of the old receipt is identical in the new one**, environment included. The new one only adds the five instability fields.
    - **The history has one unstable frame,** t = 0.07: 2 elements and 24 (element, direction) pairs. Its most negative slowest c² is −2.714e-5 (element 1434). No fastest mode was negative and nothing was nonfinite.
- **Gate:** `strict_gate.py` now includes these diagnostics in `RUNNER_3D` and adds a named check (`causal_no_clip`) that meet_causal holds no clip or denominator offset and has the stop and exact-zero code wired in. The 52d4c06 file fails both this check and the marker scan, on exactly these two lines.

**MEET's own stops, read for the policy owner (not fudge factors, not edited):**
- **Every evaluation checks volumes:** a non-positive or nonfinite signed volume raises `ArithmeticError` (material_faces, material_sample). `meet_mesh` records that as `stop = "unresolved"` with the cell and its volume.
- **Nonfinite energy, speed or rate raises.**
- **A parcel speed ≥ 1 or a relative energy error ≥ 1e-3 stops** the run (`stop = "speed"` or `"energy"`). These are stops, not repairs.
- **Separation with a non-positive jump or gap is labelled `contact_unresolved`,** not survival.
- **These are declared model choices of the engineering check** ([task-shatter](../../.tasks/task-shatter.md)), not regularizations:
    - the release rule: both owners have reached strain rate ≥ 1, and the traction is tensile on all six sub-faces;
    - zero fracture cost;
    - pinned boundary nodes.

  MEET calls itself "Diagnostic only".

## 5. What stays open

These are the missing physics already reported in SHATTER-STRICT §6, and they are not repeated here:
- an evolution law for a newly opening interface;
- a free surface that keeps P ≥ 0;
- shocks;
- Tom's call on 2D upwind dissipation.

Until a strict path exists for a gated entrypoint and a dated amendment freezes it, every receipt it made stays diagnostic.
