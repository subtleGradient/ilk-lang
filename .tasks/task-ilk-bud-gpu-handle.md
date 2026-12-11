---
id: task-ilk-bud-gpu-handle
level: low
status: pending
blocked_by: []
---

# `ilk bud proto/mayaz.ilk` stops at the GPU driver

Seen 2026-12-11 on cake: after `decide`'s rows it dies with `ValueError: decide refused the row (code -5)`. The driver returns -5 when its handle wasn't opened
from this model. From reading, not yet confirmed: `workload` in [mayaz.ilk/hooks.py](../proto/mayaz.ilk/hooks.py) opens the model without a GPU handle, where dllm's hook works one out from the symbol.

Done when `ilk bud` finishes on cake and times every driver bound there.
