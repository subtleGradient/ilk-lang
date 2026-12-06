---
id: task-mayaz-renegade-support
level: low
status: done
blocked_by: []
---

# Investigate Mayaz support on Renegade

Investigation complete: the portable build runs on Renegade and the tiled C99
GEMM substantially improves it. The on-device checker environment and further
performance work are deferred to [the Renegade performance task](task-mayaz-renegade-performance.md);
the existing M1 checker evidence is not an on-device check.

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
- **Why it's slow.** `ilk profile --target c99` on the M1 puts c99 `gemm` at 98.9% of a decision (23 tokens) and
  98.4% (149 tokens); nothing else matters. The old c99 `gemm` was the plain triple loop: one scalar multiply-add per
  load, and it walked the whole `P` operand again for every output column `j`.
- **CPU options.** The improved portable C99 build already works; a baseline ARMv8.0 NEON tier is a candidate for
  further speed, not yet a demonstrated win. Eight of the nine `t8103` cells (bias, colscale,
  expneg, geglu, gelu, ln, rope, softmax) are plain NEON. Only `gemm.s` uses AMX, and a grep finds no
  dotprod/fp16/LSE/v8.1+ instructions in the other eight. So the tier is mostly reuse plus one new cell, a NEON
  `gemm`. Run `cap` to confirm the reused cells are ARMv8.0-clean. Since the tiled c99 `gemm` below, the remaining
  headroom is smaller; see the estimate there.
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

## c99 gemm, register-tiled (2026-12-06)

- **The change (`impl/c99/gemm.c`).** Plain C, and still the reference:
  - Each 16 (`i`) × 4 (`j`) tile of outputs is summed in locals, so each loaded `p` feeds four outputs and each `q`
    feeds sixteen.
  - Tiles never straddle a 32-wide block, so a tile's 16 `p`s are contiguous.
  - `i` is taken 128 columns at a time, so that slice of `P` stays in cache across a pass over `Q`.
  - Edge tiles use the same loop with variable bounds.
  - `#pragma GCC unroll` on the tile loops lets GCC keep the 64 sums in 16 NEON registers. Without it, `-O2`
    vectorized the tile but loaded and stored it on the stack every step. Other compilers ignore the pragma.
  - Every output still sums `Z0` (or 0) + q·p over k in order, with one rounding per product and per sum
    (`-ffp-contract=off`), so results equal the old loop's bit for bit. `C == Z0` stays safe because a tile reads its
    `Z0` before it writes.
- **Evidence (M1 Air, the checker).** `ilk check --target c99` passes every column. `gemm` and `decide` report the
  same worst excess as before (−1.78e-4 and −9.14e-5): golden 22, golden-poisoned 22, pairs 462.
  `bin/linux-aarch64` was republished from those cells (unit `7b08e57c988e9ec6`, `libmayaz.so` sha256 `3f1f199a…`).
  `bench` and `libmayaz_agx.so` came out byte-identical.
- **Renegade, the published folder** (`bench sustain`, unpinned, `ondemand` at 1.296 GHz, 58–63 °C; not evidence):

  | item | tokens | before | after | speedup |
  |---|---|---|---|---|
  | synthetic/004 | 23 | 2.65 s | 183 ms | 14.5× |
  | synthetic/012 | 71 | 6.44 s | 499 ms | 12.9× |
  | synthetic/000 | 149 | ~13.5 s | 1.08 s | ~12.5× |
  | synthetic/020 | 565 | 64.5 s | 7.25 s | 8.9× |

  - The runner still picks `linux-aarch64` and its self-test passes (|dlogit| 3.34e-6, unchanged).
  - Selftest wall time is 2.95 s after `drop_caches` and 1.37 s warm. Peak RSS is unchanged at 117 MB.
  - The M1 runs the same portable build 9.5× faster: 86 → 9.4 ms at 23 tokens, 459 → 48 ms at 149.
- **Chunk size (renegade).** I tried the `i` chunk at 32, 64, 128, 256, and unchunked. From 32 to 128 the timings
  are within ~3% at every length. At 256 the 565-token item takes 8.7 s; unchunked, 10.9 s. 128 stays.
  - The 565-token item gains least. Attention grows with L², but the cause of the smaller gain has not been profiled;
    cache effects may also contribute.
- **What's left for a NEON tier (hypotheses, not measured).**
  - At 23 tokens a decision is about 0.2 GFLOP of gemm (~4.5 M multiply-adds per token over 8 layers). At 183 ms,
    that's ~1.1 GFLOP/s on one core.
  - A NEON `gemm` with `fmla` and multicore work partitioning may improve throughput, but instruction throughput,
    numerical tolerance, memory bandwidth and threading overhead must be measured before predicting a speedup.
  - The other columns were ~1% of a c99 decision on the M1, so reusing the t8103 NEON cells changes little.
- **Stale elsewhere.** `impl/` changed, so every other platform's unit is stale. The `c99` gemm cell needs re-checking
  on darwin-arm64 and linux-x86_64 before their portable folders are rebuilt. The published `linux-aarch64-t8103`
  folders bind the t8103 gemm and are unaffected at run time, but republishing them needs a re-check first.
