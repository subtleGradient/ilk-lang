# amtflow/fast: making the simulations fast

Task: [task-amtflow-fast](../../../.tasks/task-amtflow-fast.md). The profile, the speed-ups and the idle picture are in [PROFILE.md](PROFILE.md); the Neural Engine verdict in [NPU.md](NPU.md). The user's words (2026-12-11): "use ILK to make our simulations ludicrously fast and take full advantage of the CPU, GPU and NPU without letting anything sit idle nor squandering time on unnecessarily expensive implementation."

## What is here

| file | what |
|---|---|
| [../../amtline.ilk](../../amtline.ilk/spec.ilk) | the ILK package: column `lrun`, whole 1D radial runs, tiers c99 and x86_64_v3 |
| [../../amtline/lines.py](../../amtline/lines.py) | its Python boundary: `lines.run(jobs)`, `lines.run_parallel(jobs, procs)`, with the tier and the evidence status in every result |
| [../../amtline/compare.py](../../amtline/compare.py), `evprobe.py`, `identity.py`, `growth.py` | the comparisons against `Line` that back the evidence; same bits on every host |
| [rung0b_native.py](rung0b_native.py) | the whole of rung 0b natively, against the stored receipts |
| [fused.py](fused.py), [fuse_m3e.py](fuse_m3e.py), [m3e_fused_bench.py](m3e_fused_bench.py) | M3e's fused point formulas (compiled; Metal) |
| [caps.py](caps.py), [idle.py](idle.py) | what a host can do (loop `needs` strings) and what sits idle on it |
| [../bench/prof.py](../bench/prof.py) | the kernel profile of each workload |
| [on](on) | sync to the lane `~/ilk-lanes/amtflow-fast` of a host and run there |

## Interfaces agreed (by this file: the solver worker's session cannot be messaged from here, so they are written down)

- **`lrun` is `Line`.** The oracle is the live [cavity/radial.py](../cavity/radial.py): nothing was copied. Edit `Line` and every cell of amtline goes stale (`ilk check proto/amtline.ilk` says which); nobody is blocked. The compressible code gets its own columns in the same package (`lrun` stays the incompressible `Line`), with the same record layout plus the new fields, and the same batching: four runs to a SIMD group, parameters as float32 arrays, records as binary64. When its physics stops moving, port it the way `Line` was ported (the walk is in [../../amtline.ilk/spec.ilk](../../amtline.ilk/spec.ilk): oracle first, evidence on short runs, real jobs in `compare.py`, same-bits check).
- **A sweep calls `lines.run_parallel(jobs)`** with the job dicts of `cavity/rung0b.py` (`id, a, G, R, law, hold, p_out, p_in, N, face, convected, wall, u_wall, mu, tr`); it gets back the series of `Line.look()` (keys of `lines.FIELDS`, plus `tau`), `dead`, `steps`, and `tier`, `lib`, `evidence`. **Record `tier`, `lib` and `evidence` in each run's provenance** (recipe-replay: the bits are the same on every tier and host, and the provenance says which cell, checked or not, produced them). `evidence` is `pass` only when the ledger holds a PASS for that tier on this platform.
- **Pinned files are untouched.** `solver.py`, `terms.py`, `run.py`, `elastic/*` and the loop are as they were. The only change the M3e speed-up needs is two lines in m3e.py, when its owner decides (see [PROFILE.md](PROFILE.md) §3).
- **For the loop worker.** `caps.py` prints strings the loop's `needs` can name (`lines`, `lines:<tier>`, `cpu:<n>`, `fuse:mps`). A 1D sweep is an item that needs `lines` and no GPU, so it can run beside the GPU job; [PROFILE.md](PROFILE.md) §5 has the numbers on the idle cores and the GPU's duty cycle. Nothing in `loop/` was changed.

## Determinism

`ilk check` on the tiers is exact in the sense that matters: `amtline/identity.py` gives the same sha256 of the records of 15 runs on tosh c99, tosh AVX2 and cake arm64, and `lrun`'s bits do not depend on which runs share a group. For the GPU runs the rule stays as COLLIDER-PLAN §6 has it: the same events, not the same bits.
