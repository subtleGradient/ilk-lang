---
id: task-mayaz-tosh-gtx1080
level: low
status: done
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

## Evidence (2026-12-06, `tosh`: GTX 1080, NVIDIA 580.196.11, Vulkan 1.4.312, glslc 2026.4)

- **Tier.** [`impl/vulkan`](../proto/mayaz.ilk/impl/vulkan/README.md), a reusable FP32 Vulkan path, not CUDA:
  - any Vulkan 1.2 GPU with buffer device addresses and int64 qualifies
  - agx's 12 plain-fp32 kernels, unchanged
  - its own fp32 GEMM: 64×64 tiles, plus a split-K path for short decisions
  - kernels see device-local memory only; the inputs and logits move by staging copies in the same command buffer
  - one command buffer per GPU handle, and nothing aborts

  agx's probe aborts here (no cooperative matrices), so ilk doesn't use agx on this host.
- **Column evidence:** 13/13 kernels pass, including exhaustive expneg (1.9 ulp) and gelu (max rel 6.59e-6). The
  checker's buffers make the round trip with their NaN guards, and no write landed outside them.
- **End to end:** `decide_gpu/vulkan` passes golden 22, golden-poisoned 22 (the device arena filled with NaN before
  every call) and pairs 462 (one handle): max |dlogit| 7.63e-6, 0 argmax flips. `decide_auto/vulkan` also passes.
- **The normal GPU entry point**, verified from `git archive ce69d76` on `tosh`:
  - `bin/mayaz` offers `gpu: vulkan` after `bench selftest gpu`.
  - `bin/mayaz golden gpu` passes (7.63e-6).
  - `decide` reaches the GPU through `decide_auto`: 1.00 ms end to end, tokenizing included.
- **Warm timings, transfers included** (`bench latency gpu`, `proto/notes/bench-latency-tosh-gpu.txt`): every call
  copies its inputs to the GPU and its logits back.
  - 23 tokens: 0.87 ms
  - 71: 0.99 ms
  - 272: 1.68 ms
  - 565: 3.45 ms
  - `bench duo` at 565 tokens: 304 decisions/s with both engines (`bench-duo-tosh.txt`).
- **Crossover:** the GPU won at every length measured (`bench-engines-tosh.txt`, and synthetic rows of 1 to 23
  tokens: 0.81 against 3.6 ms at 1 token), so `decide_auto` takes the GPU from 1 token.
- **CPU fallback when the GPU can't initialize** (`VK_DRIVER_FILES` and `VK_ICD_FILENAMES` naming no driver):
  - the runner reports `gpu: none`
  - `golden gpu` exits 2 with a message
  - `bench selftest gpu` exits 1
  - `golden cpu` still passes (6.68e-6), and so does the portable folder
- **Same tier, other hardware:** the tier also passes 15/15 on the M1 Air through Asahi's Vulkan driver, where agx
  holds the binding.
