# Strict gates of the historical shatter paths

2026-12-12, UNRATIFIED. This is the register of what the shatter lane keeps from being used as evidence, and the check that proves the gates still hold. Rule: [AGENTS.md](AGENTS.md) (Tom, zero fudge factors). Task: [task-shatter-strict](../../.tasks/task-shatter-strict.md). The audit behind it, covering what each path regularizes and what strict does instead, is [SHATTER-STRICT.md](SHATTER-STRICT.md). Paths outside the shatter lane (`amtflow/solver.py`, `alt/`, `elastic/`, `cavity/`) belong to the cross-solver audit, [task-amtflow-no-fudge](../../.tasks/task-amtflow-no-fudge.md).

**Check:** [shatter/strict_gate.py](shatter/strict_gate.py). It runs no solver and plants nothing, and each gate that fires costs one process start.

```sh
tools/ilk-remote --lane NAME --no-merge tosh -- nice PY proto/amtflow/shatter/strict_gate.py         # every check -> shatter/receipts/strict_gate.json
PY proto/amtflow/shatter/strict_gate.py smoke                                                          # in-process checks only; writes nothing
```

`PY` needs NumPy, SciPy and numba (core1d imports numba). On tosh, `ilk-python` has no numba, so the receipt below used `~/ilk-lanes/amtflow-cavity/.venv/bin/python`.

**Receipt:** `shatter/receipts/strict_gate.json` (tosh, linux-x86_64, 2026-12-12). **30 of 30 checks pass.** The lane copy has no `.git`, so `commit` is empty. The receipt names the code it checked by the sha256 of every file it read (`sources`).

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
- the material modules: [material_faces.py](shatter/material_faces.py), [material_sample.py](shatter/material_sample.py), [check_material_faces.py](shatter/check_material_faces.py).

**Results** (read only; the MEET and material files were not edited):
- **Import closure:** the transitive closure over the repo's module directories (`shatter/`, `amtflow/`, `cavity/`, `fast/`, `amtline/`) reaches 12 files. All of them are in `shatter/`, and none is a regularized 1D/planar solver or the native loader. Outside the repo it imports only the standard library and NumPy.
- **No spawning:** nothing in the chain uses `subprocess`, `ctypes`, `multiprocessing`, `importlib` or `eval`. One reviewed `exec` exists: `meet_mesh.instrument` reads `meet.run`'s own source with `inspect`, applies literal anchor replacements that raise if MEET changes, and execs it in meet's own namespace. It reaches nothing new.
- **No state changes past a singularity:** every floor, clamp, offset or tolerance marker in the chain's non-test code was reviewed. Each is a measurement tolerance that raises, or a finite-difference step inside the work witness:
    - meet_witness: the ±1e-7 difference, `isclose` rtol 1e-6, and the 1e-12 volume identity;
    - ensemble3: the 1e-12 real-synthesis check and the rms `rel_tol`.

  A new marker fails the check until someone reads it and lists it.

**After the receipt:** MEET diagnostics committed later by another lane (`109b5ec`, `52d4c06`) were checked statically, with the same closure code:
- [meet_admission.py](shatter/meet_admission.py), [meet_causal.py](shatter/meet_causal.py) and their checks import only `meet`, `record3` and the material modules. None of them reaches a regularized solver, spawns anything or execs anything.
- They are not yet in `RUNNER_3D`. Add them there, and run the check again, before relying on them.
- **Two markers belong to their owner (not edited here):**
    - **meet_causal.py:273** clips the fastest squared characteristic speed at 0 (`np.sqrt(np.maximum(c2, 0))`) when it forms the lab-frame front speed. That is a silent clip in a measurement. Where c² < 0, hyperbolicity is lost, and that should be reported, not read as zero speed.
    - **meet_causal.py:240** puts a `max(|b|, 1e-300)` denominator in the receipt-drift comparison. It only feeds a check that raises, but it is an offset all the same.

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
