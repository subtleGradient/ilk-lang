# c99: the base tier of common.ilk

Portable C, and complete: every column in `../../spec.ilk` has a file here. A consumer (`@uses common.ilk ...`)
compiles these cells into its own unity build, beside its own c99 cells.

- **`_common.h`** is the only header: libc, nothing of any model. A consumer's own prelude keeps its sizes (Mayaz:
  `_prelude.h`); the names differ, so a quoted include means one file.
- Write cells to be obviously correct, not fast. Every faster tier is read beside them.
