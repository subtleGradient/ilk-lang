---
id: task-ilk-gold-recheck
level: low
status: pending
blocked_by: ["task-ilk-ln-gold-gpu-driver", "task-needs-attention-2026-12-11"]
---

# Redo gold's records in one go

The register and empty-size checks (2026-12-11) voided all 142 `linux-aarch64` records, the `agx` cells and 11 end-to-end drivers included. Only gold
can redo them, and it is the machine the user works at. So do it once, when the user isn't using it, through `tools/gold-slot`, after the GPU
driver problem is understood.

It is also the first run of the register check under Linux's x18 rule and of the `agx` kernels at empty sizes, so expect findings.

Done when `ilk status` shows no stale `linux-aarch64` record, or each remaining one has a reason.
