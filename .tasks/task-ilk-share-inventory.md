---
id: task-ilk-share-inventory
level: low
status: done
blocked_by: []
---

# Inventory what is shareable in mayaz.ilk and ilk.py

Write [`proto/notes/ilk-sharing-inventory.md`](../proto/notes/ilk-sharing-inventory.md), classifying every column,
shared file, and tool path as one of three kinds: **generic** (usable as
is), **parametrizable** (generic once a fixed size becomes an argument), or
**model-specific**. For each generic or parametrizable item, also say
whether dllm (a bidirectional Qwen3 encoder pass, `task-dllm`) would use
it. These are starting points to confirm:

- **Columns.**
  - `gemm`: 32-wide blocks and a feature-major layout. dllm's projections,
    GQA attention, and vocabulary head could all land on it.
  - `softmax`, `colscale`, `expneg`, `gelu`: look generic.
  - `ln`: hard-codes 256 features in every tier (`impl/c99/ln.c`).
  - `rope` and `rope_gather` (64-wide heads; Qwen3 uses 128), `bias` (masks;
    dllm needs padding-only and block-staircase masks), and `embed` (fused
    with a norm): candidates once their sizes become arguments.
  - `geglu`, `pool`, `bilin`: fixed 384, 512, or 256 sizes, or Mayaz
    semantics.
  - `decide*`: model-specific.
- **Tier shared code.**
  - `impl/c99/_prelude.h` hard-codes `D 256`, `NV`, the `mayaz_model`
    layout, and the rope table.
  - `_model.c`: model-specific.
  - `impl/aarch64/_abi.inc` and `_neon.inc`, `impl/aarch64_amx/_amx.inc`
    and `_probe.c`, `impl/x86_64_v3/_prelude.inc`: look generic.
  - The device runtimes: `agx/_runtime.c` and `vulkan/_runtime.c`, each
    with `_prelude.glsl`, and `metal/_runtime.m` with `_prelude.metal`.
  - `ane/_graph.py`: model-specific.
- **ilk.py couplings.**
  - The law namespace imports `PKG/../ref/spec.py`, which is Mayaz's
    `proto/ref/spec.py`. A second package placed in `proto/` would
    silently load Mayaz's law helpers.
  - The coreml weightcheck emits `mayaz_open`/`mayaz_model`.
  - `_paths` and `weights_file` use `mayaz_paths.py` and
    `golden/weights.f32`.
  - The identity hashes `mayaz_ctypes.py` and `golden/items.jsonl`.
  - `golden` and `pairs` evidence and `profile` go through `mayaz_ctypes`.
  - Library names are `lib<NAME>_<tier>`.
  - The `bin/NAME` runner.
- **Process-level collisions.** Every cell exports `ilk_<col>__<tier>` and
  `ilk_<col>`. Two packages in one process, as a demo or app might load
  them, would collide.

Count which law helpers (`ln0`, `gelu`, `softmax0`, `blk`, `mask_bias`,
`rope_rows`, ...) are general and which are Mayaz's.

Done when the inventory exists and every Mayaz file and `ilk.py` coupling
appears in it exactly once.

## Outcome (2026-12-06)

[`proto/notes/ilk-sharing-inventory.md`](../proto/notes/ilk-sharing-inventory.md): columns, every tier file, the files beside the package and 14
ilk.py couplings, each once. Law helpers: 7 general (`ln0`, `gelu`, `softmax0`, `blk`, `ceil32`, `inf`,
`null`), 3 Mayaz (`spec`, `rope_rows`, `mask_bias`). Found beyond the starting list: the ledger's keys and
single `store` do not name the package (two packages in `proto/` would collide), and `closure()` misses includes
found through another tier's folder.
