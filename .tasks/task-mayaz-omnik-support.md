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
