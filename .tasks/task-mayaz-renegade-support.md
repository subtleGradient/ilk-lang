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
