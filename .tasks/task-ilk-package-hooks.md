---
id: task-ilk-package-hooks
level: low
status: done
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

## Outcome (2026-12-06, provisional design)

This follows the design that has not been ratified yet (`task-ilk-share-design`).

**What moved out of ilk.py.**
- `ilk.py` now loads `NAME.ilk/hooks.py` by path, as `ilk_hooks_<name>`. Mayaz's hooks, in
  `proto/mayaz.ilk/hooks.py`, hold:
  - the law helpers `spec`, `rope_rows` and `mask_bias`
  - `law_sources` (ref/spec.py) and `unit_sources` (mayaz_ctypes.py, golden/items.jsonl)
  - the weights resolver (mayaz_paths) and `weights_index`
  - the golden/pairs harness, moved unchanged
  - `workload`, used by profile and bud
- The general law helpers stay in the checker region: `ln0`, `gelu`, `softmax0`, `blk`, `ceil32`, `inf`, `null`, and
  the new `rope_heads_rows`. Without SciPy, `gelu` now falls back to `math.erf` instead of `spec.gelu`.
- The names that used to be hard-coded are now derived from the package name:
  - the coreml weightcheck is generated from `<NAME>_model` and `<NAME>_open`
  - the routing lint's environment words are `<NAME>_<KIND>`
  - profile's base driver comes from `drivers()`

**Ledger and build folders.**
- Ledger keys are now `<name>:<col>/<tier>@<platform>`, and each package's store lives under `packages`. An older
  ledger is read as its store's package, on check and on merge. Merge decides per package and platform.
- `build/<name>/scratch` and `build/<name>/publish` are per package.

**Checks.**
- `grep -i mayaz ilk/ilk.py` finds only doc examples.
- `test_ilk.py` passes, 17 tests, with new tests for hooks and for ledger keys. `test_check.py` passes, 7 tests.
- On gold:
  - `align` passes.
  - A full `check` passes: 53 PASS and 0 FAIL in 2m50s, covering c99, aarch64, aarch64_amx, agx and vulkan.
  - golden, golden-poisoned and pairs: decide/c99, decide_gpu/agx, decide_gpu/vulkan, decide_auto/agx and
    decide_auto/vulkan, each 506 cases with worst excess ≤ −9.1e-5.
  - `build` published `bin/linux-aarch64-apple-amx-neon/`. `bin/mayaz golden` gives a worst |Δlogit| of 8.94e-06.

**Not committed or not run.**
- That ledger and that binary folder are not committed here. `task-ilk-share-extract` regenerates both and
  commits them.
- Every hash changed, because the checker region, the cell identity and the ledger keys all changed. So every cell
  re-checks.
- Not re-run: cake (metal, ane, the darwin CPU tiers) and tosh (x86_64_v3, vulkan on the GTX 1080).
