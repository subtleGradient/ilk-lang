---
id: task-dllm-gpu-tiers
level: low
status: done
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

## Evidence (2026-12-06, lane/dllm-gpu)

**What was added.** spec.ilk gains four columns. vocab_part and vocab_merge are the tied head in two GPU passes; a
device kernel is one dispatch, and vocab_top1 is one sequential pass. maskcols and commit are the sampler's device
steps. All four have c99 cells. Two drivers come with them, denoise_gpu and generate_gpu, which take the GPU handle
`ag` (`dllm_gpu_open|close|poison`). Each of the vulkan, agx and metal tiers has a kernel for every dllm column,
plus rope_heads, and the same host code: `_step.c` holds the encoder and the head, `generate_gpu.c` keeps the
canvas, stamps, masked positions and confidences on the device for all of s0 .. s1, and the host counts each step's
masks from the schedule. agx and metal borrow the model's host panels layer by layer (see agx/README.md), because
the M1 commits device memory at allocation.

**Checks** (`ilk check --col <every GPU kernel>,denoise_gpu,generate_gpu`; ledger committed):

| host | tier | kernels | denoise_gpu (golden/poisoned/pairs) | generate_gpu (golden 8 + poisoned 1) |
| --- | --- | --- | --- | --- |
| gold (M1, Asahi) | agx | 14/14 pass | 28/28, max \|Δ logit\| 6.6e-5 | 8/8 exact, 0 replays; poisoned exact |
| gold (M1, Asahi) | vulkan | 14/14 pass | 28/28, 3.2e-5 | 8/8 exact; poisoned exact |
| tosh (GTX 1080) | vulkan | 14/14 pass | 28/28, 3.2e-5 | 8/8 exact; poisoned exact |
| cake (M4) | metal | 14/14 pass | 28/28, 8.5e-5 | 8/8 exact; poisoned exact |

**Timings** (warm, via ctypes):

| host / tier | denoise L=128 (64 masked) | denoise L=512 | 128-token generation (chat-dfs) | 256 tokens |
| --- | --- | --- | --- | --- |
| gold / agx | 212 ms | - | 50.9 s: **2.5 tokens/s** | - |
| tosh / vulkan | 42 ms | 139 ms | 6.7 s: 19.0 tokens/s | 21.0 s: 12.2 tokens/s |
| cake / metal | 69 ms | 212 ms | 11.3 s: 11.3 tokens/s | 34.2 s: 7.5 tokens/s |

Compare c99 on gold: 6.3 s per step, 468 to 623 s per 128-token generation. Gold was measured through the niced GPU
slot while other lanes ran. agx's generation (397 ms per step against a 212 ms denoise) looks slower than tosh's
and cake's ratio. One suspect is the 8-steps-per-submit grouping, about 3 s of GPU per submit, under the compositor;
it is unexamined because gold is not for iteration.

**Not done:**
- `ilk build`: any edit under impl/ changes the dllm unit, so c99's and the CPU tiers' denoise and generate need
  re-checking at the merged unit (this lane's and the cpu lane's edits) before a build. c99's generate check takes
  about 80 min on gold.
- `\bud` lines for the GPU drivers: the budgets differ by GPU, and `ilk bud` times each workload 51 times.
- The Coder (q/k/v biases: addbias is in the step; untested) and BD3LM (the bs staircase mask: untested) weights on
  the GPU.
