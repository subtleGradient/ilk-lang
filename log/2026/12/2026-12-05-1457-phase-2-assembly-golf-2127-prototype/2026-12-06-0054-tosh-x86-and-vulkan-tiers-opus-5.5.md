Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2204-ilk-0.2-folder-packages-opus-5.5|2026-12-05-2204-ilk-0.2-folder-packages-opus-5.5]]

# tosh: an x86-64-v3 CPU tier and a reusable Vulkan GPU tier

The user asked:
- “now I'd love to see you add support for the tosh CPU and GPU”, with the tasks `task-mayaz-tosh-support` and
  `task-mayaz-tosh-gtx1080`
- mid-way: “prebuild the @proto/mayaz.ilk/bin/ for tosh and include it in there and then verify it works on tosh”
- and, while checks ran: “do a quick sanity check on omnik while we wait”

`tosh` is an i7-7700K (Kaby Lake: AVX2 and FMA, no AVX-512) with a GTX 1080 (Pascal: no tensor cores, no
cooperative matrices, no fp16 shader math). It runs Omarchy, NVIDIA 580.196.11, gcc 16.2.1 and glibc 2.44. It has
no nvcc and no Vulkan headers; the repo vendors the headers. The implementing lane was opus-5.5, from about 23:05
on 2026-12-05 to 00:55 on 2026-12-06.

## What was done

| Commit | What |
|---|---|
| `30d760e` | the `x86_64_v3` and `vulkan` tiers; ilk: x86 identity, device probes, shipping the bound device tier, `cap` for x86-64 |
| `122fdee` | the x86 tier's README numbers |
| `1bee8c3` | the omnik sanity check (in its task); the runner quiet on hosts without a device tree |
| `ce69d76` | `bin/linux-x86_64-x86_64_v3` and `bin/linux-x86_64` published; the M1 and M4 folders republished; the merged ledger |

### The CPU tier: `impl/x86_64_v3`

It is named after the x86-64 psABI level, not the chip, so ilk and the runner match it on any CPU whose
`/proc/cpuinfo` flags meet v3. `omnik`'s Zen 4 reads `x86_64_v4 > x86_64_v3` and picks it too.

It is hand-written AVX2/FMA in GNU as, Intel syntax, for the columns a C99 profile on tosh made hot:

| column | C99, 565 tokens | x86_64_v3 |
|---|---|---|
| gemm | 9.4 s (99% of the decision) | 111 ms |
| softmax | 60 ms | 6.7 ms |
| geglu | 24 ms | 2.8 ms |

expneg and gelu share the macros, so they can be checked on every float32. The exp and erfc follow the t8103
macros operation for operation, and the exhaustive results are identical to t8103's and t8132's: expneg 1.9 ulp,
gelu max rel 6.81e-6 at the same x.

### The GPU tier: `impl/vulkan`

It is a reusable fp32 path for any Vulkan 1.2 GPU with buffer device addresses, not CUDA.
- **Kernels:** agx's 12 kernels other than GEMM were already plain fp32 and are used unchanged. `gemm.comp` is new:
  64×64 tiles through shared memory, and a split-K path of 32×32 tiles for short decisions (a 23-token decision went
  from 1.20 to 0.76 ms).
- **Memory:** kernels see only device-local memory. The inputs and logits move by staging copies in the same
  command buffer, and so do the checker's guarded buffers.
- **Runtime:** each GPU handle has its own command buffer, and nothing aborts.
- **Other hardware:** the same tier passes 15/15 on the M1 Air through Asahi, so one tier is checked on two
  unrelated GPUs.

### ilk

- **Identity:** x86 hosts get psABI-level tokens (`x86_64_v3 > x86_64_v2`), in ilk and in the runner.
- **Device probes:** a device tier is used where its runtime finds a device. ilk builds a probe from the runtime
  alone and runs it in a child process. agx aborts on the GTX 1080, so it isn't used there.
- **Shipping:** `build` ships only the device library its drivers are bound to. With two tiers on one GPU (agx and
  vulkan on the M1), the first in name order that passed holds the binding.
- **`cap` for x86-64:** no calls, syscalls, interrupts, indirect jumps or jumps out of the cell, and no `%rip` reach.
  `ldmxcsr` is allowed only where `\cap` declares `mxcsr`.
- **`spec.ilk`:** gemm's x86 preconditions, and labeled approximations for gemm, geglu and gelu.
  - `decide_gpu`'s `\in` covers discrete memory.
  - `decide_auto` calls its own tier's `decide_gpu`, because where agx holds the binding, vulkan's library has no
    `ilk_decide_gpu`.

## Evidence

| machine | full `check` | `cap` | published |
|---|---|---|---|
| tosh | 34/34 (c99, x86_64_v3, vulkan) | 5/5 | `linux-x86_64-x86_64_v3`, `linux-x86_64` |
| M1 Air | 53/53 (c99, t8103, agx, vulkan) | 9/9 | `linux-aarch64-t8103`, `linux-aarch64` |
| M4 mini | 38/38 (c99, t8132, metal) | 9/9 | `darwin-arm64-t8132`, `darwin-arm64` |

Every published folder's driver evidence is for the unit it publishes; the six were cross-checked against
`ledger.json` before `ce69d76`.

**Verification on tosh from `git archive ce69d76`** (no build tree, no ilk run):
- all six files match their `PLATFORM` sha256
- the runner picks `linux-x86_64-x86_64_v3` with `gpu: vulkan`, and both folders pass their self-tests
- `golden cpu` (6.68e-6) and `golden gpu` (7.63e-6) pass, and `decide` answered in 1.00 ms end to end
- with the Vulkan drivers hidden from the loader: `gpu: none`, `golden gpu` refuses with exit 2, and the CPU
  folders still pass
- with the runner's psABI levels emptied in a copy (a CPU below v3), it picks the portable `linux-x86_64`, which
  still offers the GPU

**Warm timings on tosh** (medians, pinned to CPU 2; `proto/notes/bench-*-tosh*.txt`):

| tokens | x86_64_v3 | C99 | GTX 1080 (transfers included) |
|---|---|---|---|
| 23 | 4.80 ms | 223 ms | 0.87 ms |
| 71 | 11.0 | 458 | 0.99 |
| 272 | 43.6 | | 1.68 |
| 565 | 122 | 9,540 | 3.45 |

The GPU won at every length measured, down to 1 token (0.81 against 3.6 ms), so on tosh `decide_auto` takes the GPU
from 1 token.

## What was learned

- **Subnormals cost x86 more than any kernel choice.** Masked attention weights (≈1.2e-38, kept normal on purpose)
  times values underflow, and x86 takes a microcode assist for every such instruction. The GEMM ran at 91 GFLOPS
  in isolation but 18 inside 23-token decisions. Setting FTZ and DAZ in the cell (the caller's MXCSR restored)
  took decisions from 18.5 to 5.1 ms with identical logits. AArch64 never showed it.
- **GNU as on x86 is not GNU as on AArch64:**
  - `//` is not a comment there: a trailing `// 1.0` parsed as a division.
  - Macro arguments split on spaces, so `dword ptr [rsp + X]` can't be one argument.
  - The unity build assembles every tier's files as one unit, so each x86 file switches to Intel syntax and back.
- **A device probe must test what the tier uses, not just that a device opens.** On `omnik`, RADV opens agx's
  device: it has cooperative matrices, but only 16×16×16 int8 and f16, with 64-wide subgroups. ilk would pick agx
  there and abort. This is recorded in `task-mayaz-omnik-support`.
- **`ilk merge` trusts every non-local platform in the other ledger.** tosh's ledger began as a copy of the M1's,
  and merging it put stale M4 records over fresh ones, so the M4's ledger was merged again. The fix waits for the
  next `ilk.py` edit, since any edit restales every unit (`task-ilk-merge-own-platform`).
- **A tier's crossover constant is per tier, but the crossover is per machine.** The vulkan tier now runs on tosh
  and, untested by the checker, on omnik's 780M. Its single `MAYAZ_GPU_FROM` can't hold both machines' values.

## Still open

- **omnik:** agx's probe, then a NumPy environment and the full check (`task-mayaz-omnik-support`).
- **Sharing kernels:** the 12 kernels that vulkan copies from agx could be shared instead
  (`task-ilk-capability-based-platform-support`).
- **x86 CPU tier:** ln, rope and the other small columns still run from C99 (6 to 9% of a decision). An AVX-512
  tier would follow the same naming, as `x86_64_v4`.
- **The M4:** the Neural Engine keeps `task-mayaz-cake-tosh-support` open.
