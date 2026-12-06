# What in mayaz.ilk and ilk.py can be shared (inventory, 2026-12-06)

Task `task-ilk-share-inventory`. Three kinds:

- **generic**: usable by another package as it is
- **parametrizable**: generic once a fixed size or a Mayaz rule becomes an argument
- **model-specific**: Mayaz's alone

The dllm column says whether the dllm package would use the item. dllm here means Qwen3-0.6B MDLM: a bidirectional
encoder pass with RMSNorm, per-head q/k RMSNorm, RoPE with head_dim 128, GQA 16/8, SwiGLU, and a 151936-wide
vocabulary head (`task-dllm`). Every file of the Mayaz package and every coupling in `ilk.py` appears once below.
The published binaries under `mayaz.ilk/bin/<platform>/` are build outputs, so they are listed as one group.

## Columns (spec.ilk)

| column | kind | why | dllm |
|---|---|---|---|
| `gemm` | generic | Every size and stride is an argument (I, J, K, the four leading dimensions, two block strides). The 32-wide blocks and the feature-major layout are a package convention, not a Mayaz one. | yes: q/k/v/o projections, the gate/up/down MLP, the QKᵀ and PV products (GQA as block strides or one call per head), and the vocabulary head |
| `softmax` | generic | Takes M, L, ld. It leaves the weights unnormalised and returns 1/sum in `r`, which is a design choice and not tied to a model. | yes: attention |
| `colscale` | generic | Takes R, L, ld. | yes: finishes softmax |
| `expneg` | generic | Takes n. It is the exp that every softmax tier is built on. | yes: through softmax, and SiLU (x·σ(x) = x / (1 + exp(−x))) |
| `gelu` | generic | Takes n. Exact erf GELU. | no: Qwen uses SiLU. It stays useful to a third package. |
| `ln` | parametrizable | Its feature count is hard-coded to 256 in every tier (`c99/ln.c` loops to 256, `aarch64/ln.s` and the three device kernels assume it), and so is the double-precision scratch sized `MAXL`. | no: Qwen uses RMSNorm without a mean. dllm needs a new `rmsnorm`, which should be written generic from the start (features as an argument). |
| `rope` | parametrizable | It hard-codes 8 heads of 64 features (`rope_rows(..., 8)` in its law, `h < 8` and `d < 32` in c99, and the same in `aarch64/rope.s` and the device kernels). | yes, once heads and head_dim are arguments: 16 query heads and 8 KV heads of 128 |
| `rope_gather` | parametrizable | It hard-codes a 32-wide half table and 512 positions in its signature. | yes, with the half width (64) and the table length as arguments |
| `bias` | model-specific (the rule), parametrizable (the shape) | Its law is Mayaz's segment-and-window mask (`spec.masks`). The output (an additive −inf/0 matrix that is `gemm`'s Z0) is generic. | yes, as a different law: padding-only now, block-staircase for BD3LM. It needs its own column, not this one with options. |
| `embed` | model-specific | The gather is fused with Mayaz's embedding LayerNorm (256 wide). | no: dllm needs a plain gather (1024 wide) |
| `geglu` | model-specific | It is fixed at 384/768 and uses GELU. | no: dllm needs SwiGLU (3072) |
| `pool` | model-specific | It produces Mayaz's [CLS]/question/option pooling. | no |
| `bilin` | model-specific | It is Mayaz's bilinear head. | no |
| `decide`, `decide_gpu`, `decide_npu`, `decide_auto` | model-specific | These are the drivers. | no. dllm's `denoise` and `generate` follow the same driver pattern (`<base>_<engine>`, one handle after the model), which ilk already derives from signatures. |

## Tier shared code and cells (mayaz.ilk/impl)

Files are listed by tier. A `<col>.*` file has the kind of its column above, unless the note says otherwise.

- **c99**
  - `_prelude.h`: **model-specific**. It holds `D 256`, `NV`, `MAXL`, `MAXP`, `MAXK`, the `mayaz_model` struct and the
    rope frequency table. The only parts the generic cells use are the libc includes, and a shared header can carry
    those.
  - `_model.c`: **model-specific** (`mayaz_open`, `_close`, `_poison`, `_decide_ids`).
  - `README.md`: a doc. It goes with each package's own c99 tier.
  - `gemm.c`, `softmax.c`, `colscale.c`, `expneg.c`, `gelu.c`: **generic**. They include `_prelude.h` but use only
    `<math.h>`.
  - `ln.c`, `rope.c`, `rope_gather.c`, `bias.c`: parametrizable, as their columns are.
  - `embed.c`, `geglu.c`, `pool.c`, `bilin.c`, `decide.c`: model-specific.
- **aarch64**
  - `_abi.inc`: **generic**. It is the ELF/Mach-O cell adapter. dllm: yes.
  - `_neon.inc`: **generic**. NEON exp (Cephes) and the erfc GELU macros. dllm: yes, through softmax and SiLU.
  - `README.md`: a doc. Its heading gives the folder label `neon`.
  - `softmax.s`, `colscale.s`, `expneg.s`, `gelu.s`: **generic**.
  - `ln.s`, `rope.s`, `bias.s`: parametrizable or model-specific, as their columns are (the 256/8×64 constants are
    in the code).
  - `geglu.s`: model-specific.
- **aarch64_amx**
  - `_amx.inc`: **generic**. The AMX encodings and `GEMM_BLOCK`. dllm: yes.
  - `_probe.c`: **generic**. A feature probe that has nothing of Mayaz in it. dllm: yes.
  - `gemm.s`: **generic**. dllm: yes.
  - `README.md`: a doc. Its heading gives the folder label `apple-amx`, and the published folder names depend on it.
- **x86_64_v3**
  - `_prelude.inc`: **generic**. AVX2 exp and erfc macros and the MXCSR helpers. dllm: yes, on tosh.
  - `gemm.s`, `softmax.s`, `expneg.s`, `gelu.s`: **generic**.
  - `geglu.s`: model-specific.
  - `README.md`: a doc, with the label `x86-64-v3`.
- **agx**: Vulkan on the Asahi G13.
  - `_runtime.c` and `_runtime.h`: **parametrizable**. The device, buffers, checker temporaries, dispatch and
    barriers are generic. `mayaz_gpu_open`, `_close`, `_poison`, the `mayaz_gpu` struct, `AGX_IO` and the
    `#include "_prelude.h"` (used only for `MAXL` in the arena size) are Mayaz's. Split them: one generic runtime,
    plus a package file for the GPU handle. dllm: yes.
  - `_prelude.glsl`: **generic** (`exp_neg`, `gelu_erfc`). dllm: yes.
  - `gemm`, `softmax`, `colscale`, `expneg`, `gelu` (`.comp` plus the `.c` grid): **generic**.
  - `ln`, `rope`, `rope_gather`, `bias`: parametrizable.
  - `embed`, `geglu`, `pool`, `bilin`: model-specific.
  - `decide_gpu.c`, `decide_auto.c`: model-specific (drivers).
  - `README.md`: a doc.
- **vulkan**: any Vulkan 1.2 GPU. The same split as agx.
  - `_runtime.c` and `_runtime.h`: parametrizable (`mayaz_gpu_*`, `VULKAN_IO`, `_prelude.h` for `MAXL`). dllm: yes.
  - `_prelude.glsl`: generic.
  - The `.comp` and `.c` pairs of the generic and parametrizable columns are classified as their columns are.
  - `decide_gpu.c`, `decide_auto.c`: model-specific.
  - `embed`, `geglu`, `pool`, `bilin`: model-specific.
  - `README.md`: a doc.
- **metal**
  - `_runtime.m` and `_runtime.h`: parametrizable (`mayaz_gpu_*`, `METAL_IO`, `_prelude.h`). dllm: yes, on cake.
  - `_prelude.metal`: generic.
  - The `.metal` and `.c` pairs per column are classified as their columns are.
  - `decide_gpu.c`, `decide_auto.c`: model-specific.
  - `README.md`: a doc.
- **ane** (Core ML)
  - `_graph.py`: model-specific (Mayaz's encoder graph).
  - `_runtime.m` and `_runtime.h`: model-specific (`mayaz_npu_*`, `ane_weights` reads `mayaz_model`).
  - `decide_npu.c`: model-specific.
  - `README.md`: a doc.
  - dllm: not now. A dllm ANE tier would need its own graph builder.

## The rest of the package

- `spec.ilk`: model-specific. The generic columns' contract text (signature, `\law`, `\ev`, `\cap`) can move with
  them unchanged.
- `bin/mayaz`: the runner. Parametrizable. It is written as a generic runner that names itself from `$0`, but it
  hard-codes `MAYAZ_*` variables and the Mayaz weights search order. Not shared now. dllm would copy and rename it.
- `bin/README.md`: a doc.
- `bin/<platform>/*`: build outputs (`libmayaz*.so|.dylib`, `bench`, `platform.toml` or `PLATFORM`).
- `demo/` (`README.md`, `_workflow.py`, `bench.c`, `compare.py`, `decide.py`, `duo.sh`, `engines.sh`,
  `golden.sh`, `handoff.py`, `release-notes.ts`, `serve.py`, `triage.py`): model-specific demos.
  - `bench.c` contains a generic manifest reader ("ROUTING RESOLVER"). A second package would copy it rather than
    share it.
- `web/`: model-specific. This is the WebGPU and wasm lane's (`README.md`, `_web_io.h`, `apps.css`, `apps.js`,
  `assets.json`, `build.py`, `decide.html`, `demos.ts`, `dist/build.json`, `dist/mayaz-wasm-simd128.wasm`,
  `dist/mayaz-wasm.wasm`, `evidence/2026-12-06-gold-chromium.json`, `fixtures.py`, `fixtures/text.json`,
  `index.html`, `serve.ts`, `src/mayaz.js`, `src/render.js`, `src/worker.js`, `test.html`, `test.js`, `test.ts`,
  `triage.html`). It is not touched by this work.

Mayaz files beside the package, in the package root `proto/`:

- `ref/spec.py`: model-specific. This is the executable spec: Mayaz's forward pass and `masks`. ilk imports it as
  the `spec` law helper and hashes it into every cell.
- `ref/golden.py`, `ref/baseline.py`, `ref/precision.py`, `ref/precision2.py`: model-specific reference tools.
  ilk doesn't read them.
- `golden/items.jsonl`, `items.bin`, `taps.npz`, `weights.f32`, `weights.toml`: model-specific golden data.
  - ilk reads `items.jsonl` (the golden harness, `profile`, and the unit identity).
  - It reads `weights.f32` through the resolver.
  - The coreml builder reads `weights.toml`.
- `mayaz_ctypes.py`: model-specific. This is the binding. The golden harness drives decisions through it. Its
  ROUTING RESOLVER section is generic in substance.
- `mayaz_paths.py`: model-specific. This is the weights resolver (`$MAYAZ_WEIGHTS`, `$MAYAZ_DATA`, ...).
- `mayaz_resident.py`: model-specific. ilk doesn't read it.

## ilk.py couplings to Mayaz

Each coupling is listed once.

1. **Law helpers.** `law_namespace` and `ref_dir()` import `PKG/../ref/spec.py` as `spec`. A second package in
   `proto/` would silently get Mayaz's.
   - `ln0`, `gelu`, `softmax0`, `blk`, `ceil32`, `inf`, `null`: **general** (5 functions and 2 constants).
   - `rope_rows`: **Mayaz's**. It has 64-wide heads; generalising it needs head_dim.
   - `mask_bias`: **Mayaz's**. It calls `spec.masks`.
   - `spec`: **Mayaz's**. It is the whole module.
   - Count: 7 general names and 3 Mayaz names (`spec`, `rope_rows`, `mask_bias`). `gelu` falls back to
     `spec.gelu` without SciPy. That is Mayaz again, and only when SciPy is missing.
2. **Checker identity.** `checker_identity()` hashes `PKG/../ref/spec.py` into every cell's hash.
3. **Weights resolver.** `_paths()` imports `PKG/../mayaz_paths.py`. `weights_file()` calls its `weights_file()`
   and `WeightsNotFound`, with `golden/weights.f32` as the default.
4. **Coreml graph input.** `coreml_graph()` reads `golden/weights.toml` and stages `golden/weights.f32` for the
   graph builder.
5. **Coreml weightcheck program.** It is generated with `mayaz_model` and `mayaz_open`.
6. **Unit identity.** `unit_hash()` hashes `ref/spec.py`, `mayaz_ctypes.py` and `golden/items.jsonl` by
   name.
7. **Golden harness.** `golden_check()` imports `mayaz_ctypes`, reads `golden/items.jsonl`, and compares
   against `it["logits"]` with argmax flips. Its docstring says "onnxruntime fp32 logits".
8. **Profile lens.** `cmd_profile()` imports `mayaz_ctypes`, reads `items.jsonl`, opens with `symbol="ilk_decide"`,
   and indexes `names.index("decide")`. It prints `it['n']` and `it['k']`.
9. **Routing lint words.** `ROUTING_WORDS` contains `MAYAZ_GPU` and `MAYAZ_NPU`.
10. **Docs and examples.** The docstring mentions `MAYAZ_PLATFORM`, and a comment mentions `libmayaz_agx.gpu.so`.
    These are examples only, but they are better as `<NAME>_...`.
11. **Library and handle names.** `lib<NAME>.so`, `lib<NAME>_<tier>`, `<NAME>_<kind>_open|close|poison`, and the
    `bin/<NAME>` runner are **already generic** (derived from the folder name). They are listed so the inventory
    is complete: no change is needed.
12. **The ledger.** Records are keyed `<col>/<tier>@<os-arch>` with one `store` per ledger. Two packages in one root
    (`proto/mayaz.ilk` and `proto/dllm.ilk`) would overwrite each other's `gemm/c99@linux-aarch64`. The keys
    and the store have to name the package.
13. **Package root assumptions.** `prog.root` (`PKG/..`) is used for `build/`, `ledger.json`, `golden/`, `ref/`,
    `.venv-coreml` and the binding. Only `build/` and `ledger.json` are ilk's; the rest is Mayaz's layout.
14. **Helpers outside ilk.py.**
    - `bud.py` imports `mayaz_ctypes` and `items.jsonl` and matches item ids `synthetic/\d+`.
    - `lawfast.py` and `lawprof.py` call `golden_check`, which is fine once the harness is a hook.
    - `routing_test.py` is Mayaz's routing regression test by design.

## Process-level collisions

- Every cell exports `ilk_<col>__<tier>`, and every bound name exports `ilk_<col>`.
- Every device library exports its runtime: `agx_default`, `agx_*`, `ilk_guard_violations`, `ilk_agx_spv`, and so
  on.
- If two packages' libraries are loaded into one process with global symbol scope, the first definition wins every
  later lookup and every PLT call: `RTLD_GLOBAL`, or an executable that links both. An ELF library calls its own
  exported functions through the PLT, so `libdllm.so`'s `ilk_gemm` call could land in `libmayaz.so`'s cell.
- ctypes' default `RTLD_LOCAL` hides this today, but only by luck.
- On Mach-O, two-level namespaces already bind each library to its own definitions.

## Summary for dllm

Shared now:

- columns: `gemm`, `softmax`, `colscale`, `expneg`, and `gelu` for a third package
- assembly includes: `_abi.inc`, `_neon.inc`, `_amx.inc`, `_probe.c`, `_prelude.inc`
- device preludes and the generic halves of the three GPU runtimes

dllm would use the generic `rope` and a generic mask once they take arguments. It would write its own `rmsnorm`
(generic), `swiglu`, `embed` (a plain gather), vocabulary head, and drivers. `ln`, `geglu`, `pool`, `bilin`,
`bias`'s rule, `embed`'s fused norm, the drivers, `_model.c`, `_prelude.h` and the ane tier stay with Mayaz.
