---
id: task-ilk-ln-gold-gpu-driver
level: low
status: pending
blocked_by: []
---

# `ln` is out of tolerance on gold's GPU since the Mesa update of 2026-12-10

`mayaz:ln/agx` and `mayaz:ln/vulkan` passed on gold on 2026-12-06 and fail on 2026-12-10: 13 of 2048 values in one of 22
cases, worst excess 1.04e-06 over the tolerance. The ledger records both as `fail`.

Likely cause, not proven: `mesa-aurora` and `vulkan-aurora` went from `20261201.…a47a8a6766b` to `20261205.…2ca4e495d9e`
that morning (the recorded driver hash changed from `87d6901eabf6e77b` to `eab5d43216983c35`), and the shader sources have
not changed since the passing run. The kernel was updated in the same transaction, and the checker changed too.

- Confirm the cause: run the same cases against the previous driver build if it can be loaded for one process
  (a Vulkan ICD override) without downgrading the system, and check whether the cases themselves are the same.
- Every other GPU cell on gold was last checked on the old driver. Recheck them, the golden drivers included.
- Then fix the shader so it does not depend on the driver's float choices (contraction, reassociation, `precise`), or
  say why the bound is wrong. Don't loosen the tolerance just to pass.

Gold-only evidence: use `tools/gold-slot`.

Done when the cause is named with evidence, `ln` passes on gold's GPU at its stated tolerance or the tolerance is changed
for a written reason, and the other GPU cells are rechecked on the new driver.
