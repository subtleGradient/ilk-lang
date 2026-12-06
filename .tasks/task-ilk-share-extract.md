---
id: task-ilk-share-extract
level: low
status: pending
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
