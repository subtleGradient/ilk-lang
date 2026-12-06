---
id: task-ddpm-gpu-tiers
level: low
status: pending
blocked_by: ["task-ddpm-c99"]
---

# ddpm.ilk GPU tiers

Use the shared device runtimes and the shared gemm kernel. Add kernels for
the new DDPM columns. Run one full eps as a single command buffer, with
barriers only between dependent stages, as `decide_gpu` does. Then try
recording a whole DDIM-50 or DDPM-1000 `sample` on the GPU, keeping x_t
resident between steps, with the caller's noise uploaded once.

The tiers are:

- **agx.** On `gold`, the M1 through Asahi Vulkan.
- **vulkan.** On tosh, the GTX 1080.
- **metal.** On cake, the M4 mini, which compiles kernels offline first
  (`task-cake-offline-metal-toolchain`).

Done when agx passes `check` (eps golden, poisoned arena, pairs, and
sampler images) on `gold`, with measured time per eps and per image. List
vulkan and metal as checked on their hosts or as not run, with the reason.
