---
id: task-ilk-share-extract
level: low
status: done
blocked_by: ["task-ilk-share-design", "task-ilk-package-hooks"]
---

# Extract the shared columns and tier code; make Mayaz consume them

Move the items the inventory marked generic or parametrizable to the shared
home chosen by the design. The likely set:

- columns `gemm`, `softmax`, `colscale`, `expneg`, `gelu`, and `ln` with
  its feature count as an argument
- the aarch64, aarch64_amx, and x86_64_v3 include files and the AMX probe
- the agx, vulkan, and metal runtimes and preludes

Rewire `mayaz.ilk` to use them. Keep Mayaz-only columns, `_model.c`, and
the ane graph in `mayaz.ilk`.

Write one small throwaway consumer in a test fixture, for example a package
whose only column is a `scaled_gemm` (a scaled matrix product) composed
from the shared `gemm`. It shows that a second package can build, check,
and fall back across tiers without anything from Mayaz. Run it from
`test_ilk.py`.

Done when the throwaway consumer passes `align` and `check` on `gold`. On
`gold`, `proto/mayaz.ilk` must pass `align`, `check` (c99, aarch64,
aarch64_amx, agx), and `build`. `bin/mayaz decide` on the golden items
must reproduce the previous logits to within the spec's tolerances, and
`ilk.py cap` must still pass for the moved assembly cells. Record which
other hosts still need re-checking. Do not publish their binaries until
those hosts are re-checked.

## Outcome (2026-12-06, provisional design)

This follows the design, which is not ratified yet.

**What moved.** `proto/common.ilk` is a package of its own, with 6 columns:

- `gemm`, `softmax`, `colscale`, `expneg` and `gelu`, moved with their contract text unchanged
- `rope_heads`, new: H and hd as arguments, c99 only, drafted for dllm

It also holds:

- the shared tier code: `_abi.inc`, `_neon.inc`, `_amx.inc`, `_probe.c`, `_prelude.inc`, and the GLSL and Metal
  preludes
- the model-free agx, vulkan and metal runtimes

`mayaz.ilk` imports those 5 columns (`@uses common.ilk gemm softmax colscale expneg gelu`). Its GPU handle moved
into its own `impl/<gpu>/_gpu.c|h`. Mayaz-only columns, `_model.c`, `_prelude.h` and the ane tier stay in mayaz.

`ln` stays in mayaz.ilk. It is parametrizable, but dllm uses RMSNorm, so there is no second consumer (see the
design note).

**ilk.py.**

- `@uses` and the tightening block
- tiers as the union of the package's folders and the shared package's, with include dirs and the hash closure
  following them
- the device probe compiles `_runtime` alone
- `-Wl,-Bsymbolic` on ELF
- shared files are named `../common.ilk/...` in hashes

**Tests.** `test_ilk.py` (24 tests) covers:

- `Sharing`: imports, overrides, identity, and the tighten-only errors
- `ConsumerCheck`: the throwaway consumer, `scaled_gemm` built on the shared `gemm`, nothing from Mayaz
- `TwoPackagesOneProcess`: it fails without `-Bsymbolic`

**Evidence on gold (M1 Air, linux-aarch64).**

- The throwaway consumer passes `align` and `check` (CLI and test):
  - scaled_gemm/c99, and gemm on aarch64_amx, c99, agx and vulkan
  - with `--target c99`, it falls back to c99, agx and vulkan
- `common.ilk` passes `align`, `check` (21 PASS) and `cap` (5 cells).
- `mayaz.ilk` passes `align`, a full `check` (53 PASS: c99, aarch64, aarch64_amx, agx, vulkan) and `cap` (9 cells:
  the moved ones and Mayaz's own).
  - The drivers were re-checked under the final binding: decide/c99, decide_gpu/agx, decide_gpu/vulkan,
    decide_auto/agx and decide_auto/vulkan, with golden, golden-poisoned and pairs, 506 cases each.
- `build` published `bin/linux-aarch64-apple-amx-neon/` (unit 6cd2523854c5a28b).
- Logits from the new libraries are **bitwise identical** to the build before extraction: 202 logits over the 22
  golden items, for the cpu engine and the gpu engine. `bin/mayaz golden` gives 8.94e-06 (cpu) and 8.11e-06 (gpu)
  against onnxruntime.

**Not re-checked; their binaries are not published.**

- **cake** (darwin-arm64): the metal tier (runtime and kernels moved, handle split into `_gpu.c`; only
  `gcc -fsyntax-only` of `_gpu.c` here), ane, and the aarch64/aarch64_amx Mach-O builds.
- **tosh** (linux-x86_64): x86_64_v3 (cells moved and `geglu.s` now includes the shared `_prelude.inc`; it could not
  be assembled here), and vulkan on the GTX 1080.
- Their old records in `proto/ledger.json` are now `mayaz:`-qualified and stale (every hash changed).
