---
id: task-mayaz-tosh-gtx1080
level: low
status: pending
blocked_by: ["task-tosh-nvidia-runtime"]
---

# Add the GTX 1080 GPU path

The GTX 1080 is Pascal GP104: [CUDA compute capability 6.1][cc], 8 GB GDDR5X
on the standard board, and no Tensor Cores. Confirm installed VRAM on the
host after NVIDIA runtime recovery. Prefer a reusable Vulkan compute path
if the feature probe supports it; don't carry over the
[Asahi tier's](../proto/mayaz.ilk/impl/agx/README.md) unified-memory or
FP32 cooperative-matrix requirements. If CUDA is the better fit, use a
toolchain that emits `sm_61`: [CUDA 12.9 is the last version with offline
compilation for Pascal][cuda].

Done when the GTX 1080 executes Mayaz through the normal GPU entry point
and passes the applicable column, golden, poisoned-arena and repeated-handle
evidence. Include host/device transfers in warm end-to-end timings, and
verify CPU fallback when the GPU can't initialize.

[cc]: https://developer.nvidia.com/cuda-legacy-gpus
[cuda]: https://developer.nvidia.com/blog/navigating-gpu-architecture-support-a-guide-for-nvidia-cuda-developers/
