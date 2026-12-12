---
id: task-amtflow-fast
level: low
status: in-progress
blocked_by: []
---

# Make the simulations ludicrously fast, with ILK

The user, 2026-12-11: "use ILK to make our simulations ludicrously fast and take full advantage of the CPU, GPU and NPU without letting anything sit idle nor squandering time on unnecessarily expensive implementation."

Done by a subagent on lane/continuum, 2026-12-11. The profile, the speed-ups, the idle picture and the verdicts are in [PROFILE.md](../proto/amtflow/fast/PROFILE.md); the Neural Engine measurement in [NPU.md](../proto/amtflow/fast/NPU.md); how to use it and the interfaces in [README.md](../proto/amtflow/fast/README.md).

## Done

- **Profile first** (both hosts, every workload): the 1D radial codes were the hot spot (numpy at 1.28 ms/step with 472 Python calls, 12.7 core-hours for the 668 runs of rung 0b; the compressible `core1d` at 0.95 ms/step, a quarter of it in the numba kernels); the 3D spectral step is within 1.8× of its floor (cuFFT is 56 % of it); M3e is 67 % elementwise kernels.
- **[amtline.ilk](../proto/amtline.ilk/spec.ilk)**, two columns, tiers `c99` and `x86_64_v3`, evidence PASS on tosh (both tiers) and cake (c99):
  - `lrun`, whole runs of `cavity/radial.py`'s `Line` (all laws and modes);
  - `crun`, whole runs of `shatter/core1d.py`'s compressible medium through `sweep1d.py`'s marks, with state in and out (resume is bit for bit the run done in one call).
  Four runs to a SIMD group, a finished lane takes the next run, own `log`/`exp`/`expm1`: the same bits on tosh scalar, tosh AVX2 and cake arm64, whatever the batch.
- **M3e point formulas fused** on the Metal GPU (`fused.py`, ×23 on the formulas, ×1.3–1.8 on the step); not possible on tosh (Pascal, Triton wants Volta).
- **NPU: measured, does not map** (NPU.md).
- **Idle**: `caps.py` and `idle.py` per host, `sweepd.py` to fill idle cores with 1D sweeps beside the GPU job.

## Not done, and why

- **Hand-written FFT for the 3D spectral step and M3e.** The 3D step is FFT-bound within 1.8× of the card's best; a custom FFT is the "unnecessarily expensive implementation" the task warns against. The M3e point formulas on tosh need a CUDA or Vulkan kernel that torch can call without a copy (NVRTC through ctypes would do it); it is the one place a native GPU tier would still pay (about ×2 on M3e on tosh).
- **GPU tier for the 1D sweeps.** The GTX 1080 has fp64 at 1/32 rate (about 8 CPU threads' worth) and the M4's GPU has none; the CPU lane with eight to ten cores beats it for the effort.
- **A second concurrent GPU job on tosh.** The campaign's GPU job leaves the card idle about 70 % of the time (duty cycle 20–29 % over 20 s samples) because the run waits on the host (`float(...max())` per stage and the diagnostics); both jobs fit in memory (3 GB of 8). It is the loop's policy to change (the GPU lock serialises jobs), so it is the loop worker's call: see PROFILE.md §5.
- **float64 recipes.** Parameters travel as float32 (ILK's array type); marginal runs (a cavity that only just closes) move with a 1e-7 change in a parameter, so a sweep that needs the float64 recipe needs hi/lo float32 pairs in the signature. Documented in PROFILE.md §2.
- **Loop integration.** Nothing in `loop/` was touched. `caps.py` prints the capability strings the loop's `needs` can name; wiring `sweepd` into `loopd.sh` is the loop worker's.
