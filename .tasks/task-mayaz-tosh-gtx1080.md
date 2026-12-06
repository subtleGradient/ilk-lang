---
id: task-mayaz-tosh-gtx1080
level: low
status: pending
blocked_by: ["task-tosh-nvidia-runtime"]
---

# Add the GTX 1080 GPU path

The GTX 1080 is Pascal GP104: [CUDA compute capability 6.1][cc], 8 GiB
VRAM confirmed on the host, and no Tensor Cores. Start with a reusable FP32
Vulkan compute path: the device exposes compute queues and buffer device
addresses, with 8 GiB of device-local memory, but no cooperative-matrix
extensions or FP16 shader arithmetic. Adapt the
[Asahi tier's](../proto/mayaz.ilk/impl/agx/README.md) work for discrete
memory and ordinary FP32 operations. If CUDA is the better fit, use a
toolchain that emits `sm_61`: [CUDA 12.9 is the last version with offline
compilation for Pascal][cuda].

Done when the GTX 1080 executes Mayaz through the normal GPU entry point
and passes the applicable column, golden, poisoned-arena and repeated-handle
evidence. Include host/device transfers in warm end-to-end timings, and
verify CPU fallback when the GPU can't initialize.

[cc]: https://developer.nvidia.com/cuda-legacy-gpus
[cuda]: https://developer.nvidia.com/blog/navigating-gpu-architecture-support-a-guide-for-nvidia-cuda-developers/
