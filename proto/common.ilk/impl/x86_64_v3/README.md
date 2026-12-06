# x86_64_v3: the x86-64-v3 tier (AVX2, FMA, BMI; Linux)

common.ilk's AVX2 cells (`gemm`, `softmax`, `expneg`, `gelu`) and the tier's shared macros (`_prelude.inc`: exp,
erfc and the MXCSR save/restore), which consumers' own x86_64_v3 cells include (`mayaz.ilk`'s `geglu`). The rules
are in [`../../../mayaz.ilk/impl/x86_64_v3/README.md`](../../../mayaz.ilk/impl/x86_64_v3/README.md). Keep this heading's form: ilk names published folders from it.
