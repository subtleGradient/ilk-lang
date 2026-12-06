# c99: the base tier

**Shared code.** `gemm`, `softmax`, `colscale`, `expneg` and `gelu` live in `../../../common.ilk/impl/c99/` (imported with `@uses`,
2026-12-06); this folder holds Mayaz's own columns.

Portable C, and complete: every column in `../../spec.ilk` has a file here, except a device tier's host code
(`decide_agx` and `decide_auto` live in `../agx/`). Every other tier overrides this one column by column, and any
column without an override, or whose override hasn't passed, runs from here.

- **`<column>.c`** defines `ilk_<column>__c99` with the signature that the generated `ilk.h` declares from the spec.
  A signature that disagrees with the spec fails to compile.
- **Write it to be obviously correct, not fast.** It is the reference every other tier is read beside, and the
  fallback that keeps the library whole.
- **`_prelude.h`** holds the sizes (`D`, `NV`, `MAXL`, `MAXP`, `MAXK`), the model struct, and the rope table. C files
  in every tier can include it.
- **`_model.c`** is the model handle: `mayaz_open` (weights, panel packing, the arena), `mayaz_close`,
  `mayaz_poison` and `mayaz_decide_ids`.
  - It isn't a column, so nothing checks it on its own.
  - It is part of every driver's end-to-end evidence: editing it makes that evidence stale.
- **Build:** `ilk build` compiles this folder, plus the host's CPU tier, into `build/libmayaz.so` as one unity file.
  No Vulkan is needed.
