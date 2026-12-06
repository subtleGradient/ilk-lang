---
id: task-mayaz-omnik-support
level: low
status: pending
blocked_by: []
---

# Add Mayaz CPU and GPU support on `omnik`

SSH inventory rechecked after the 2026-12-06 update: Omarchy 4.6.0, x86-64
Linux `7.3.6-arch1-2`, Ryzen 7 8840U (8 cores / 16 threads), and integrated
Radeon 780M. The CPU exposes AVX2, FMA, and AVX-512. The GPU uses `amdgpu`
and Mesa RADV 26.3.1 (`26.3.1-arch1.3` in the driver report).
`vulkaninfo` reports Vulkan 1.4.363, compute queues,
buffer device addresses, 64-bit shader integers, and a default subgroup
size of 64. It also reports FP16 and cooperative matrices; supported matrix
shapes and precisions need separate verification. `cc` and `glslc` are
installed; NumPy is absent from the default Python environment.

Validate the existing [`x86_64_v3` CPU tier](../proto/mayaz.ilk/impl/x86_64_v3/README.md)
and [`vulkan` GPU tier](../proto/mayaz.ilk/impl/vulkan/README.md) on this
host before adding any new kernels. Run the checker in a NumPy environment
with the existing weights and fixtures. Verify that the portable C99 path
still works and that explicit GPU selection reaches the 780M. Benchmark both
engines across input lengths; derive the automatic selection policy from
`omnik` measurements rather than inheriting the GTX 1080 crossover.

Done when CPU and GPU pass their applicable column and decision evidence on
`omnik`, the normal runner selects the verified paths and falls back when
needed, and the report records driver/build identity, raw timings, and
which capabilities were exercised. Run `cap` if changing CPU assembly and
a full `check` before publishing binaries.

## Sanity check (2026-12-06, before the work starts)

- **Selection.** ilk reads `x86_64_v4 > x86_64_v3 > x86_64_v2`, so the CPU chain is `x86_64_v3 > c99`. Both
  Vulkan tiers' probes say yes: `vulkan`, and also `agx`.
- **Blocker: agx's probe is too weak for this GPU.** RADV on the 780M offers `VK_KHR_cooperative_matrix` only as
  16×16×16 (int8, or f16 into f16/f32), not agx's 8×8×8 fp32, and its default subgroup is 64 wide (agx assumes
  32). `agx_default()` still succeeds, so ilk would use agx here and bind the drivers to it (name order before
  `vulkan`); its gemm pipeline would then fail, and agx aborts on Vulkan errors. Before checking here,
  `agx_default()` should return NULL unless fp32 8×8×8 cooperative matrices and 32-wide subgroups are available.
  That changes agx's runtime, so its M1 evidence needs a re-check.
- **tosh's published `bin/linux-x86_64-x86_64_v3` (unit `03dcbaedcb79815b`) runs here unchanged:** sha256 ok, the
  runner picks it, `bench selftest` gives |dlogit| 2.62e-6 on the CPU and 1.43e-6 on the 780M. That is one
  decision per engine, not checker evidence.
- **One unpinned `bench engines` run** (not evidence):

  | engine | 23 tokens | 71 | 272 | 565 |
  |---|---|---|---|---|
  | CPU | 4.4 ms | 10.4 | 39.5 | 106 |
  | 780M | 3.6 ms | 4.0 | 6.8 | 23.9 |

  The GPU won at every golden length, but its floor is about 3.4 ms (the GTX 1080's is 0.76), worth profiling.
  `decide_auto`'s crossover is one constant per tier, so tosh and omnik can't hold different values without a
  per-host mechanism.
- **Not set up yet:** no NumPy environment. The package copy is at `~/ilk-mayaz/proto` (code and golden data).
