# aarch64: the NEON tier (dllm's cells; AArch64, baseline Advanced SIMD)

Keep this heading's form: ilk names the published folder from it (`neon`, as common.ilk's). The tier's rules are in
[`../../../mayaz.ilk/impl/aarch64/README.md`](../../../mayaz.ilk/impl/aarch64/README.md), and common's NEON cells (`softmax`, `colscale`, `expneg`) are in
`../../../common.ilk/impl/aarch64/`. This folder holds dllm's own cells, written in C with `arm_neon.h`:

- **`rmsnorm.c`, `qknorm.c`**: one lane per token, 64 tokens at a time. Every feature row is read as contiguous
  vectors, where c99 reads one float per row. Same order and operations as c99 (unfused), so the bits match c99.
- **`swiglu.c`**: c99's formula four lanes at a time, with a vector Cephes expf on the non-positive side (clamped as
  expneg).
- **`transpose.c`**: 4×4 register blocks.
- **`gather.ilk.a64.htm`**: a machine-code listing with no `.s` beside it, written to be proved. It is slower than c99
  (up to 4 times when there is padding), so its ledger record holds it out of builds and `gather` binds to c99
  ([evidence](../../../../.tasks/task-lawdd-gather-cell.md)).

**`gather` has a proof.** [gather.ilk.lean](gather.ilk.lean) proves that the listing's 24 words obey `law_aarch64`
([the law](../../laws/gather.aarch64.ilk.lean): the call returns, every word of `y` is the gathered word or `+0.0`, it reads
only `cols` and `x` and writes only `y`, it keeps the callee-saved registers and stays out of the stack). The law is a
draft, so the label is `proved (draft law)`. The proof is pinned to the words: after any change to the listing,
`ilk prove` fails until the cell term is regenerated and the proof's `insts` and block lemmas are repaired
([what it cost](../../../../.tasks/task-lawdd-gather-proof.md)).

**Cage.** Except for `gather`, these are C cells, so `ilk cap` (assembly only) does not lint them. The compiled code has no calls except
the stack protector (and expf in swiglu's scalar tail), and it reads constants from .rodata. That is the same cage
as the c99 cells, not the tier's "leaf, constants inside the cell" rule. Rewriting them as `.s` would bring them
under `cap`. Profile at L = 512 (one step): rmsnorm 394 → 22 ms, swiglu 365 → 32 ms, qknorm 327 → 18 ms.
