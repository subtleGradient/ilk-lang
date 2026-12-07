# c99: the base tier of common.ilk

Portable C, and complete: every column in `../../spec.ilk` has a file here. A consumer (`@uses common.ilk ...`)
compiles these cells into its own unity build, beside its own c99 cells.

- **`_common.h`** is the prelude of the float32 cells: libc, nothing of any model. A consumer's own prelude keeps its sizes (Mayaz:
  `_prelude.h`); the names differ, so a quoted include means one file.
- Write cells to be obviously correct, not fast. Every faster tier is read beside them.
- **`_vexp.h`** (a vector template: types, load/store, dot and a binary64 `exp`; column `vexp`) is instantiated by
  `_vexp2.h` here and by `../x86_64_v3/_vexp4.h`. These two use GNU vector extensions, so they are not strictly C99.
- **`_par.h`** is a persistent thread pool (column `parfor`). Its fork, concurrent-caller, nested-call and unload
  behavior has no column; [pooltest.c](../../../../nuclear/theory/results/ilk-shared-pool-work/pooltest.c) checks it.
- A package that imports `vexp` or `parfor` and builds its own binding outside ilk adds this folder and
  `../x86_64_v3` to the include path.
