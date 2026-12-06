---
id: task-dllm-gpu-tiers
level: low
status: pending
blocked_by: ["task-dllm-c99"]
---

# dllm.ilk GPU tiers

Use the shared device runtimes and the shared gemm kernel. Add kernels for
the new dllm columns. Run one denoising step as a single command buffer,
as `decide_gpu` does. Then record a whole block's steps on the GPU,
keeping the ids, masks, and confidences resident, so the CPU sees only
finished blocks.

The tiers are agx on `gold` (the M1 through Asahi Vulkan), vulkan on tosh
(the GTX 1080), and metal on cake (the M4 mini). Watch memory: about
2.4 GB of fp32 weights on the M1's 16 GB of unified memory, and on the
1080's 8 GB.

Done when agx passes `check` on `gold`: denoise golden, poisoned arena,
pairs, and generation tokens. Record its measured tokens per second. List
vulkan and metal as checked on their hosts, or as not run with the reason.
