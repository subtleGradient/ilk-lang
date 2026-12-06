---
id: task-mayaz-renegade-support
level: low
status: pending
blocked_by: []
---

# Investigate Mayaz support on Renegade

SSH inventory from `ssh renegade.local`: Firefly ROC-RK3328-CC with a
Rockchip RK3328, four Cortex-A53 cores, about 4 GiB RAM, and Armbian
26.11.0 (Debian trixie, aarch64, kernel `6.18.43-current-rockchip64`,
glibc 2.41). The CPU exposes AArch64 Advanced SIMD (`asimd`). The
accessible render node is a Mali-450 bound to Lima. Python 3.13.5 is
present; NumPy is missing and no C compiler, `glslc`, or `vulkaninfo`
was found in PATH.

Start by testing the portable Linux/aarch64 C99 path with the existing
Mayaz weights and golden fixtures. Use a compatible prebuilt binary for
initial smoke testing, then establish a checker/build environment and
measure first-run latency, warm latency, and peak memory. Assess whether a
reusable baseline AArch64/NEON tier is worthwhile on Cortex-A53. Probe the
Mali/Lima userspace before pursuing GPU work; the render node alone does
not establish Vulkan or compute-shader support.

Done when the task records the on-device C99 result or a reproducible
blocker, identifies the cheapest viable CPU path, and gives a supported
conclusion on accelerator feasibility. Distinguish the inventory and
expected capabilities from Mayaz evidence actually produced on Renegade.

## Sanity check (2026-12-06, before the work starts)

- **The published `bin/linux-aarch64` (unit `8dc3d9283f198885`, built on the M1 Air) runs here unchanged.** Its
  binaries need only libc/libm (glibc 2.38; renegade has 2.41). Copied to `~/ilk-mayaz/proto` (`mayaz.ilk/{bin,demo,
  spec.ilk}` and `golden/`); sha256 ok. `bin/mayaz platforms` picks `linux-aarch64` (identity `roc-rk3328-cc rk3328
  aarch64`), self-test ok, `|dlogit|` 3.34e-6 on `synthetic/000`, the same value as on the M1. Every other folder
  correctly fails to match. That is one decision, not checker evidence.
- **GPU falls back cleanly.** `bench selftest gpu` fails with `libvulkan.so.1: cannot open shared object file`, so the
  runner reports `gpu: none`.
- **It works, but it's very slow: about 100 ms per token.** Unpinned `bench sustain` runs, one decision each, under the
  `ondemand` governor at 1.296 GHz and 57–63 °C (not evidence):

  | item | tokens | per decision |
  |---|---|---|
  | synthetic/004 | 23 | 2.65 s |
  | synthetic/012 | 71 | 6.44 s |
  | synthetic/000 | 149 | ~13.5 s (selftest wall time minus open) |
  | synthetic/020 | 565 | 64.5 s |

  For comparison, the same c99 build takes 0.46 s on `synthetic/000` on the M1 Air, so renegade is about 29× slower.
  Calls are flat: the first equals the later ones. Mayaz is unusable interactively on c99 here.
- **First-run cost and memory.** `mayaz_open` takes about 240 ms. A selftest after `drop_caches` takes 15.3 s wall,
  against 13.8 s warm, so a cold read of the 70.7 MB weights from the SD card adds about 1.5 s. Peak RSS is 117 MB
  (114 MiB) at every length; the machine has about 3.7 GB available.
- **Why it's slow.** c99 `gemm` is deliberately naive. It streams the whole packed weight matrix once per output
  column (per token), uses scalar loads and `-ffp-contract=off`, and on an in-order A53 with a 512 KB L2 it's bound by
  memory traffic. On the M1, `gemm` is ~60% of a decision and `geglu` ~23% (`proto/notes/profile.txt`).
- **Cheapest viable CPU path: a baseline ARMv8.0 NEON tier.** Eight of the nine `t8103` cells (bias, colscale,
  expneg, geglu, gelu, ln, rope, softmax) are plain NEON. Only `gemm.s` uses AMX, and a grep finds no
  dotprod/fp16/LSE/v8.1+ instructions in the other eight. So the tier is mostly reuse plus one new cell: a NEON `gemm`
  blocked over tokens, so the weights stream once per call instead of once per token. Run `cap` to confirm the reused
  cells are ARMv8.0-clean.
  - Naming is open. The tier binds no chip, so neither `t8103`'s device-tree host name nor `rk3328` fits; `aarch64`
    (the machine token) would match every aarch64 host.
  - The M1 would then have two candidate tiers, and the runner orders folders by specificity.
  - A bench on renegade would show whether 4-core threading is worth the complexity on top of NEON.
  - No speedup has been measured yet.
- **Accelerator: not feasible for Mayaz.** On the device: the render node is bound to `lima`, no Mesa or
  `libvulkan1` is installed, and `vulkaninfo` and `glslc` are absent. From the driver, not checked on the device:
  Mali-450 (Utgard) has no compute shaders, and Lima exposes only OpenGL ES 2.0. Mesa has no Vulkan driver for
  Utgard, since `panvk` covers only Bifrost and later. `mesa-vulkan-drivers` (Candidate 25.0.7) would add only
  lavapipe, which runs on the same A53s, and lavapipe lacks the cooperative matrices that `agx` needs. Installing it
  would also let `agx`'s weak probe say yes (see `task-mayaz-omnik-support`), so leave it uninstalled until that probe
  is tightened.
- **Checker/build environment, not set up.** `gcc` (Candidate 4:14.2.0-1) and `python3-numpy` (Candidate
  1:2.2.4+ds-1) are available from apt but not installed, and installing them needs sudo on renegade. glslc isn't
  needed: build with `--target c99`, or with the new tier.
- **Open question.** Ledger records are keyed by os and arch, and renegade is `linux-aarch64`, like the M1's portable
  and t8103 folders. Before running `merge`, check how a renegade check of the same unit coexists with the M1's
  `linux-aarch64` records instead of overwriting them.
