---
id: task-ilk-package-hooks
level: low
status: pending
blocked_by: ["task-ilk-share-design"]
---

# Move Mayaz's assumptions out of ilk.py into package-owned hooks

Following the approved design, make `ilk.py` package-neutral:

- Each package supplies its own law helpers. Mayaz's come from
  `proto/ref/spec.py`; the general ones (`ln0`, `gelu`, `softmax0`, and
  others) go wherever the design puts shared code.
- Each package supplies its own weights resolver, model-handle open and
  close calls, golden and pairs harness, and binding module, replacing
  `mayaz_paths`, `mayaz_open`, `mayaz_ctypes`, and `golden/items.jsonl` in
  the tool.
- The coreml weightcheck program is generated from the package's handle
  names.
- `profile` takes the package's item IDs through its hook.

Keep Mayaz's commands, environment variables (`MAYAZ_*`), published names,
and `bin/mayaz` working unchanged for users.

Done when `grep -i mayaz ilk/ilk.py` finds only examples in docs, and
`test_ilk.py` passes. On `gold`, `align`, `check`, and `build` of
`proto/mayaz.ilk` must pass: c99, aarch64, aarch64_amx, and agx at least,
with the golden, golden-poisoned, and pairs evidence for decide,
decide_gpu, and decide_auto. If a hash change makes every cell re-check,
state that in the commit. List the hosts and tiers you could not re-run:
cake for metal and ane, tosh for x86_64_v3 and vulkan.
