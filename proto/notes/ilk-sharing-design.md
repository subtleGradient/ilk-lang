# How .ilk packages share columns and tier code (design, 2026-12-06)

Task `task-ilk-share-design`. It builds on [`ilk-sharing-inventory.md`](ilk-sharing-inventory.md).

**Status: UNRATIFIED.** The `spec.ilk` syntax here (`@uses` and the tightening block) changes the intent holder's
contract format. The user was asleep, and had asked for the work to go on overnight until dllm works, so the lane
went ahead provisionally on 2026-12-06. Approval is item 1 on [`.tasks/blocked-by-user/needs-attention-2026-12-06.md`](../../.tasks/blocked-by-user/needs-attention-2026-12-06.md).
The design is built to be easy to revise:

- It adds one header line and one optional block form to the spec syntax.
- A package without `@uses` and without `hooks.py` reads exactly as before.
- Undoing it means copying `common.ilk`'s files back into `mayaz.ilk`.

## The choice

The design combines a **shared package** with **parametrized columns**. It uses **no vendoring**.

- **`proto/common.ilk/` is an ordinary package:** a `spec.ilk`, a complete `impl/c99`, CPU and device tiers, and
  `align`, `check` and `cap` run on it alone. It holds the columns that more than one package uses, already written
  with their sizes as arguments:
  - `gemm`, `softmax`, `colscale`, `expneg`, `gelu`
  - `rope_heads` (heads and head_dim as arguments; c99 only at first)

  It also holds each tier's shared code that names no model:
  - `_abi.inc`, `_neon.inc`, `_amx.inc`, `_probe.c`, `_prelude.inc`
  - the GLSL and Metal preludes
  - the generic halves of the three GPU runtimes
- **A consumer imports columns by name** with one header line in its `spec.ilk`:

  ```
  @uses        common.ilk gemm softmax colscale expneg gelu
  ```

  - The package named is a sibling folder (`PKG/../common.ilk`). There is no search path and no registry.
  - The listed columns join the consumer with their signature and every text tier, exactly as `common.ilk` declares
    them.
  - There may be several `@uses` lines, one per shared package. Continuation lines work as for any header.
  - Importing a column the consumer also declares is an `align` error, and so is importing from a package that
    lacks the column.
  - A shared package may itself use another package. Cycles are an error.
- **A consumer may tighten an imported column, never loosen it.** It does this with a block that has no signature:

  ```
  -- col gemm
  \ev     rand 8: I ∈ {1024}; J ∈ {128}; ... · tol abs 2e-4, rel 2e-5
  \bud    I=128 J=1024 K=1024 lp=0 lq=1
  ```

  - `\ev` lines are added to the shared ones, so every line must pass.
  - `\bud` replaces the shared budget, because budgets describe the consumer's own workloads.
  - A signature, `\law`, `\cap` or `\in` in such a block is an `align` error. `\law` and `\cap` are the shared
    contract. `\in` stays with the column's owner and the intent holder.
  - Tightening `\cap` (stronger preconditions on the caller) is left for later. It would loosen the cell's
    obligation, so it needs the intent holder's rule first.
- **Parametrized columns** carry the sizes. A shared column takes its sizes as arguments: features, heads, head_dim,
  strides. It never takes a package's constants. A size baked in by a fast tier is a `\cap` precondition of that
  tier, as today (`pre (aarch64_amx): I, J multiples of 16`). A column whose rule differs between models is a
  different column, not a flag: dllm's padding/staircase mask, and Mayaz's segment mask in `bias`.
- **Vendoring with a pin was rejected.** It doubles every edit, and a copy can only ever lag. The pin check would
  also be a second identity mechanism beside the hashes that already name every file a cell includes.

What stays in `mayaz.ilk`:

- `ln`: parametrizable, but dllm uses RMSNorm, so no second consumer exists yet. It moves to `common.ilk`, with the
  feature count as an argument, when a second package needs it.
- `rope`, `rope_gather`, `bias`, `embed`, `geglu`, `pool`, `bilin` and the four drivers
- `_prelude.h` and `_model.c`
- each GPU tier's Mayaz handle (`_gpu.c`/`_gpu.h`, metal `_gpu.m`)
- the ane tier

## Evidence identity

- **A PASS does not carry over.** Each consumer re-checks every imported cell in its own build, under its own
  `\ev`: the shared lines plus its tightening.
  - The cell is compiled into the consumer's unity build, next to the consumer's own headers and flags. A pass
    earned in another build is evidence about that build only.
  - It costs little. The exhaustive sweeps are memoised by output bits, so a cell whose bits did not change is
    judged once for every package.
- **The cell hash is unchanged in shape.** It covers the column's signature and `\law`, `\ev`, `\cap`, plus the
  files the cell includes, the law helpers and the build identity. Files from the shared package are named relative
  to the consumer (`../common.ilk/impl/c99/gemm.c`), so editing a shared file stales exactly the cells that include
  it, in every consumer.
- **The unit hash** (a driver's end-to-end evidence) adds the shared package's `spec.ilk` and the shared files the
  consumer compiles: its imported cells and the shared tiers' `_` files.
- **Ledger records name the package.** The key is `<name>:<col>/<tier>@<os>-<arch>` (`mayaz:gemm/aarch64_amx@linux-
  aarch64`, `common:gemm/c99@…`). `ledger.json` keeps one entry per package under `packages` (it used to have a
  single `store`).
  - A ledger written before this (unprefixed keys and one `store`) is read as that store's package: on `check`,
    and on `merge` of another machine's ledger. So cake's and tosh's ledgers still merge.
  - `bud` keys and `history` entries carry the package too.
  - A full `check` prunes only its own package's records.

## Tier fallback across packages

A consumer's tier `T` is the union of its own `impl/T/` and the shared package's `impl/T/`.

- **For an imported column**, the consumer's own `impl/T/<col>.*` (an override) wins. Otherwise the shared
  package's file serves. Then the usual chain applies: the next CPU tier, then c99.
- **Each tier is classified over the union** (`base`, `cpu`, `device`, `empty`). A probed tier (`_probe.c`) is
  probed from whichever folder holds the probe.
- **If the consumer has a tier the shared package lacks** (Mayaz's `ane`), imported columns simply have no cell
  there:
  - In a CPU tier they fall back along the chain.
  - In a device tier they have no kernel. The consumer may write one as an override in its own folder.
- **If the shared package has a tier the consumer lacks** (`aarch64_amx` holds only the shared `gemm`), the tier
  exists for the consumer with the imported cells alone. Its README heading still gives the folder label, so
  published folder names do not change.
- **Includes and the hash closure:**
  - Includes resolve as gcc and glslc resolve them: the including file's folder first, then each tier folder of the
    build, consumer before shared.
  - The hash closure follows the same order. It also fixes a gap: `_amx.inc`'s `.include "_abi.inc"` was found
    through the aarch64 folder but was missing from the closure.
  - Shared `_` files get names that do not collide with a consumer's (`_common.h` in `common.ilk/impl/c99`). This
    way a quoted include can only mean one file.

## Device runtimes

There is one runtime per backend, in the shared package:

- `common.ilk/impl/agx/_runtime.c|h`
- `vulkan/_runtime.c|h`
- `metal/_runtime.m|h`

They hold the device, the buffers, the checker's guarded temporaries, dispatch, barriers and submit. They name no
model and include no package header.

Each package keeps its own handle in its own tier folder as `_` code: `mayaz.ilk/impl/agx/_gpu.c|h` holds
`mayaz_gpu_open|close|poison`, its arena size and its I/O block. Each package also keeps its own kernels and its
drivers.

A device library is built per package (`libmayaz_agx…`, `libdllm_agx…`), so a process that loads both has two
device contexts. That is legal for every backend. The device probe compiles only the tier's `_runtime.c|.m` (it used
to compile all `_` C files), so a package's handle code never affects whether a device counts.

## Symbol names

The published names stay as they are: `ilk_<col>`, `ilk_<col>__<tier>`, `<name>_open|close|poison`, and
`<name>_<kind>_open|close|poison`. The manifests and every binding name them.

What changes is that ELF libraries are linked with `-Wl,-Bsymbolic`, so a library's own calls bind to its own
definitions. `libdllm.so`'s `ilk_gemm` then always runs dllm's binding, even when `libmayaz.so` was loaded first with
`RTLD_GLOBAL`. Mach-O's two-level namespace already does this.

What it does not cover: a C program that links two packages and calls `ilk_gemm` itself gets the first. Programs
reach a package through its manifest's driver and its `<name>_*` handle calls, and those never collide. A
`<name>_`-prefixed alias set can be added later without breaking anything, if a real program needs it.

## Package-owned hooks

The Python hooks for ilk live in **`NAME.ilk/hooks.py`**. The file is optional. ilk loads it by path under a module
name unique to the package (`ilk_hooks_<name>`), so two packages' hooks never shadow each other. ilk reads nothing
else of the package's Python. Every name is optional:

| hook | what | Mayaz's |
|---|---|---|
| `law_helpers(np) -> dict` | names added to the `\law` namespace of the package's own columns. An imported column's laws see the shared package's helpers instead. | `spec` (ref/spec.py), `rope_rows`, `mask_bias` |
| `law_sources() -> [Path]` | files whose text defines the laws, hashed into every cell's identity (with hooks.py itself) | `ref/spec.py` |
| `unit_sources() -> [Path]` | files a driver's end-to-end evidence depends on, hashed into the unit | `mayaz_ctypes.py`, `golden/items.jsonl` |
| `weights_file() -> Path` | the weights the checks run on. Raises `FileNotFoundError` with a message for a bad override. | `mayaz_paths.weights_file()` |
| `weights_index() -> Path` | the weights' layout, for a coreml graph builder | `golden/weights.toml` |
| `golden(lib, symbol, handle, ev, weights) -> {cases, worst, fails}` | runs one `golden…` or `pairs…` evidence line through the package's binding | the harness that used to be in ilk.py, unchanged |
| `workload(lib, symbol, ident, weights) -> (label, run, close)` | one item to time, for `profile` and `bud` | a golden item by id |

The general law helpers stay in ilk and (since 2026-12-11) are in the version of every check that evaluates a law, not in the cell hash: `ln0`, `gelu`, `softmax0`,
`blk`, `ceil32`, `inf`, `null`, and the new `rope_heads_rows`. They define what `common.ilk`'s laws mean.

Names are derived, never configured:

- the libraries are `lib<NAME>` and `lib<NAME>_<tier>`, and the runner is `bin/<NAME>`
- the model handle calls are `<NAME>_open` and `<NAME>_close`, on `struct <NAME>_model`
- the coreml weightcheck is generated from those names
- the routing lint's environment words are `<NAME>_GPU` and `<NAME>_NPU`, from the handle kinds

## Repository layout

- `ilk/` is the tool, and `flake.nix` packages it. Unchanged.
- `proto/` is the package root. It holds the packages side by side (`common.ilk`, `mayaz.ilk`, `dllm.ilk`), one
  `ledger.json` with package-qualified records, and `build/`.
  - `build/<name>/scratch` and `build/<name>/publish` are per package.
  - The probes, the coreml graph cache and the exhaustive-sweep memo stay shared, because their keys are their
    content.
- **Each package's own data lives wherever its `hooks.py` says.** ilk never reads `PKG/../ref` or `PKG/../golden`.
  So one package's files can't resolve for another.
  - For a new package, the recommended place is a folder named after it in the root: `proto/dllm/ref/`,
    `proto/dllm/golden/`, `proto/dllm/dllm_ctypes.py`.
  - Mayaz keeps `proto/ref/`, `proto/golden/` and `proto/mayaz_*.py`, where users, other lanes and the runner
    expect them.
- `.venv-coreml` stays at the root: it is a tool environment, not package data.

## dllm, fitted

dllm imports `gemm softmax colscale expneg rope_heads`, plus `gelu` if it wants it. It declares its own columns:

- `rmsnorm`, written generic: features as an argument
- `qknorm`, `swiglu` (SiLU is the same `exp_neg` the shared preludes hold), `embed` (a plain gather), `mask`
  (padding-only, later staircase, with the block bounds as arguments)
- `vocab_top1`, `denoise`, `generate`

It writes its handle in `_model.c` (`dllm_open`, `dllm_close`, `dllm_poison`) and its GPU handle in
`impl/<gpu>/_gpu.c`.

Its `hooks.py` provides its law helpers (an RMSNorm reference, its masks), its weights resolver, a golden harness
that compares tokens and confidences instead of option logits, and workloads.

GQA fits `gemm`'s block strides: a query head reads the KV head h // 2 with the same `qb`. `rope_heads` covers 16 and
8 heads of 128.

If `rmsnorm` and `swiglu` turn out generic, they can move to `common.ilk` later by the same route.

## Proposed ilk.py docstring text

The paragraphs below go into the conventions part of the docstring. The commit that applies them also updates the
root AGENTS.md.

> **Sharing.** `@uses OTHER.ilk col col ...` in spec.ilk imports those columns from the sibling package
> PKG/../OTHER.ilk: their signatures and text tiers as that package declares them, and its cells. A block
> `-- col <imported>` without a signature may add `\ev` lines and replace `\bud`; nothing else (UNRATIFIED,
> 2026-12-06).
> A tier is the union of both packages' impl/<tier>/. The consumer's own file for an imported column overrides
> the shared one, and the usual chain applies after that. Includes resolve from the including file's folder,
> then every tier folder of the build, the consumer's before the shared package's. Each consumer checks imported
> cells in its own build. Ledger keys are `<name>:<col>/<tier>@<os>-<arch>`, so packages in one root keep separate
> evidence.
> A device tier's `_runtime` names no model. A package's GPU handle (`<NAME>_<kind>_open|close|poison`) is its own
> `_` code in its own tier folder. ELF libraries link with -Bsymbolic, so two packages' libraries can share a
> process.
>
> **Hooks.** NAME.ilk/hooks.py, if present, is the package's Python for ilk, and the only Python of the package that
> ilk loads: `law_helpers`, `law_sources`, `unit_sources`, `weights_file`, `weights_index`, `golden`, `workload`.
> Without it, laws see only the general helpers, and driver evidence (golden, pairs) can't run.
