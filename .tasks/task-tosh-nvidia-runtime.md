---
id: task-tosh-nvidia-runtime
level: low
status: done
blocked_by: []
---

# Restore and probe the NVIDIA runtime on `tosh`

Observed over SSH on 2026-12-05: the loaded kernel module is `580.178.04`,
while `modinfo` and the installed NVIDIA userspace libraries report
`580.196.11`. `nvidia-smi` fails with an NVML driver/library mismatch, and
`vulkaninfo --summary` cannot initialize the NVIDIA ICD. `glslc` and
`vulkaninfo` are installed; `nvcc` was not found in PATH.

After the host update, the loaded module, on-disk module, and NVIDIA
userspace libraries all report `580.196.11` on kernel `7.3.6-11-omarchy`.
`nvidia-smi` now reports the GTX 1080, compute capability 6.1, and 8192 MiB
VRAM.

`vulkaninfo` reports Vulkan 1.4.312 on the GTX 1080 (loader 1.4.363), a
dedicated compute queue, 32-wide subgroups, 48 KiB compute shared memory,
and buffer device addresses. It exposes neither KHR nor NV cooperative
matrices, and `shaderFloat16` is false. `glslc` 2026.4 is installed;
`nvcc` is still absent from PATH. These are device capability results;
Mayaz dispatch and correctness checks belong to the GPU implementation task.
