---
id: task-tosh-nvidia-runtime
level: low
status: pending
blocked_by: ["task-needs-attention-2026-12-05"]
---

# Restore and probe the NVIDIA runtime on `tosh`

Observed over SSH on 2026-12-05: the loaded kernel module is `580.178.04`,
while `modinfo` and the installed NVIDIA userspace libraries report
`580.196.11`. `nvidia-smi` fails with an NVML driver/library mismatch, and
`vulkaninfo --summary` cannot initialize the NVIDIA ICD. `glslc` and
`vulkaninfo` are installed; `nvcc` was not found in PATH.

Done when the module and userspace versions match, `nvidia-smi` can report
the card and its VRAM, and a native compute probe confirms the features of
the runtime selected for Mayaz. Record the driver/toolchain versions and
actual Vulkan compute features or CUDA device capabilities.
