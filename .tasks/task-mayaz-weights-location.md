---
id: task-mayaz-weights-location
level: low
status: done
blocked_by: []
---

# Make MayaZ-17M weights configurable and discoverable

Allow Mayaz to use weights stored outside the checkout. Preserve `MAYAZ_DATA`
and the current `golden/weights.f32` default, and add a direct override for
the packed weights file so moving it does not require moving `items.bin`.
Give reference and export tools a separate model-directory override for
the source ONNX model and tokenizer; keep the existing
`/var/lib/shared-models/decision/MayaZ-17M` location as a discovery candidate.

Use a documented search order: explicit caller path, configured override,
then known local defaults. Make the effective path visible in diagnostics.
An invalid explicit path should name the problem and how to fix it.
Reuse the same resolution rules across the live runner, Python model
loader, checks, and benchmarks instead of adding independent searches.

Done when the normal entry points work with the existing layout and with
weights in an external directory. Verify that default discovery works,
explicit overrides win, and check/build evidence is tied to the actual
weights content: moving identical bytes preserves the weights identity,
while changing the bytes invalidates evidence that used the old weights.
Document the overrides and search order.

## Evidence (2026-12-06, `gold`, M1 Air, Linux aarch64; branch `lane/weights`)

- **One search order, one module.** `proto/mayaz_paths.py` (no numpy) holds it, and its docstring is the spec:
  explicit caller path > `MAYAZ_WEIGHTS` (the file) > `$MAYAZ_DATA/weights.f32` > `proto/golden/weights.f32` >
  `<model dir>/weights.f32`. The model directory is explicit > `MAYAZ_MODEL_DIR` >
  `/var/lib/shared-models/decision/MayaZ-17M`, and `tokenizer.json`/`temperatures.json` still fall back to the
  vendored copies. A path named by an explicit argument, `MAYAZ_WEIGHTS`, `MAYAZ_DATA` or `MAYAZ_MODEL_DIR` must
  exist: the error names the setting and the fix, and there is no fall-through.
- **Shared by** `mayaz_ctypes.Model` (exposes `.weights` and `.weights_from`; it resolves before it picks a library,
  so a bad path fails with the path error), `ilk.py` (`weights_file`/`weights_id` for golden, pairs, profile,
  weightcheck, the coreml graph key and builder input, and `unit_hash`), `ilk/bud.py`, `ref/spec.py`,
  `ref/golden.py`, `ref/baseline.py` and `counsel/counsel_common.py`. `bin/mayaz` applies the same order in sh and
  exports the effective `MAYAZ_WEIGHTS` to every demo. `demo/bench.c` reads `MAYAZ_WEIGHTS`, else
  `$MAYAZ_DATA/weights.f32`. Documented in `demo/README.md` ("Where the weights are"), the runner's `--help`, and
  `bench.c`'s header.
- **Diagnostics.** `bin/mayaz` prints `weights: PATH (golden|MAYAZ_WEIGHTS|MAYAZ_DATA|model dir)`.
  `python3 proto/mayaz_paths.py` prints both paths, where each came from, and the weights' sha256. `bench` prints
  the file in its `# mayaz_open` line.
- **Verified** with weights copied to the scratchpad, outside the checkout:
  - Default discovery: the runner and `Model()` pick `golden/weights.f32` (golden). With golden missing
    (`GOLDEN` monkeypatched), discovery falls to `MAYAZ_MODEL_DIR/weights.f32` (model dir).
  - Overrides win. `MAYAZ_WEIGHTS=<ext>` → the runner reports it. `Model(weights=<ext>)` reports "explicit" even
    with `MAYAZ_WEIGHTS` pointing at another file. All 22 golden items give max|dlogit| 8.94e-06 from external
    weights, the same as from golden.
  - `MAYAZ_WEIGHTS=<ext> bin/mayaz decide "Which is a fruit?" apple brick stone` gives apple 0.9895 (agx), the
    same as the default.
  - A locally built `bench` (demo/bench.c against the published linux-aarch64-t8103 libraries): `selftest` passes
    with `MAYAZ_WEIGHTS=<ext>`. A missing file gives `mayaz_open failed for ... (set MAYAZ_WEIGHTS ...)` and exit 2.
  - Errors: missing `MAYAZ_WEIGHTS`, a `MAYAZ_DATA` without `weights.f32`, an explicit directory, and a bad
    `MAYAZ_MODEL_DIR` each exit 2 with a message naming the setting.
  - `MAYAZ_MODEL_DIR=<copy of the model dir>`: `ref/spec.py` uses the copy's ONNX (0/22 flips, 6.99e-06), and
    `mayaz_ctypes.MODEL_DIR`/`model_file` follow it.
  - `MAYAZ_WEIGHTS=<ext> ilk check mayaz.ilk --col decide`: PASS decide/c99@linux-aarch64, 506 cases (ledger change
    discarded, not committed). `ilk align` OK.
- **Identity follows content.** `unit_hash` folds in the sha256 of the weights' bytes. It was already
  content-based; it now hashes the resolved file:
  - golden `fbd92842393923e7`
  - identical bytes moved outside the checkout: `fbd92842393923e7` (same)
  - one byte changed: `d9e93acb29dff65d` (stales driver evidence)

  The runner's self-test cache key now includes the effective weights file's `ls -lLn` line, so a changed file
  reruns the self-test.
- **Left (needs a full check + build, not run by this lane):**
  - The published `bin/*/bench` predate `MAYAZ_WEIGHTS`. Until they are rebuilt, the bench-based demos and the
    runner self-test read `$MAYAZ_DATA/weights.f32` even when `MAYAZ_WEIGHTS` points elsewhere. Python demos and
    `ilk` already follow `MAYAZ_WEIGHTS`.
  - `mayaz_ctypes.py` is part of the unit hash, so this change stales the driver evidence until a full check.
  - Remaining, from the repo root on each platform, with the NumPy environment:
    `proto/.venv-ref/bin/python ilk/ilk.py check proto/mayaz.ilk && proto/.venv-ref/bin/python ilk/ilk.py build proto/mayaz.ilk`.
    Then mark this task done.

## Re-check on cake and tosh (2026-12-06, branch `lane/recheck-remote`)

Evidence: [the re-check log](../log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-06-0346-recheck-cake-tosh-after-share-extract-opus-5.5.md). In short:
- cake (M4, macOS, through `nix run .#ilk`): common 16 and mayaz 39 PASS, cap 9/9.
- tosh (i7-7700K + GTX 1080): common 15 and mayaz 34 PASS, cap 5/5 x86_64_v3.
- Published: `macos-arm64-apple-amx-neon`, `macos-arm64-generic`, `linux-x86_64-x86-64-v3` and `linux-x86_64-generic`.
- routing_test: 0 failed on cake, tosh and gold.
- The chip-tier and pre-manifest folders are removed, except gold's legacy `linux-aarch64`.

**Done.** The full check and build ran on every host. Every published folder except gold's legacy
`linux-aarch64` has a `bench` built from today's `bench.c`. On cake and tosh, `MAYAZ_WEIGHTS=<copy in /tmp>
bin/mayaz golden cpu` opened the copy and gave the same worst \|dlogit\|. A missing file names the fix.
