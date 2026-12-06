---
id: task-ilk-shared-code
level: medium
status: pending
blocked_by: ["task-ilk-share-inventory", "task-ilk-share-design", "task-ilk-package-hooks", "task-ilk-share-extract"]
---

# Share code across .ilk packages

ILK has one package so far, and the tool assumes it. A second package
(the dllm-hub text diffusion models, `task-dllm`) should reuse what Mayaz already proves without copying
it or weakening its evidence. That reuse covers the matrix product, the
softmax family, the exp and GELU cells, the GPU runtimes, and the assembly
include files.

Done when `ilk.py` contains no Mayaz names or paths. A shared home also has
to hold columns and tier code that both `mayaz.ilk` and a second package
consume. Mayaz must keep its contract and results through the change: on
`gold`, `align`, `check`, and `build` pass with golden logits unchanged.
Finally, the ILK docs (the `ilk.py` docstring and the root AGENTS.md) must
explain how a package declares what it takes from the shared home.
