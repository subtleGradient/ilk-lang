---
id: task-ilk-exclude-impl-docs-from-evidence-hash
level: low
priority: P1
status: done
blocked_by: []
---

# Stop unrelated implementation README edits from staling evidence

`ilk.py`'s `unit_hash` currently hashes every file under `impl/`, including
tier README files. During the M4 Neural Engine work, updating
`impl/ane/README.md` after starting a full check changed the unit identity and
forced the check to be repeated, even though the implementation had not
changed.

Change evidence identity so documentation-only edits under `impl/` do not
invalidate a passing result. Preserve evidence integrity: every file that can
affect the implementation, generated graph, build, or checker must still be
hashed, including a documentation file if a tool actually consumes it as an
input. Coordinate the exclusion with discovery's existing `DOC_EXT` behavior;
do not assume that every non-source file is harmless.

Done when regression tests demonstrate that:

- Editing an unconsumed tier README leaves the relevant evidence identity
  unchanged, including for an end-to-end driver.
- Editing an implementation source, shared runtime, graph builder, or other
  consumed build input changes the applicable identity.
- A build cannot reuse stale evidence after a meaningful implementation or
  build-input change. Existing ledger records and published builds have a
  documented migration or recheck path if the identity algorithm changes.

Run the applicable checks on available hardware and record any platforms
that could not be verified.

## Evidence (2026-12-06, `gold`, M1 Air, Linux aarch64)

- **Change.** `unit_hash` now hashes `unit_sources(prog)`: every file under `impl/` except a tier's own docs
  (`impl/<tier>/*.md`, `*.txt` not starting with `_`, the same `DOC_EXT` files `discover` ignores). A doc stays in if
  a hashed file includes it (quoted `#include`/`.include` closure, the same `closure()` the cell hash uses). Files in
  subfolders, `_`-prefixed files (runtimes, preludes, `_graph.py`) and every source stay hashed. A version tag
  (`unit 2`) is folded into the unit. `cell_hash` already hashed only a cell's files, their includes and its device
  runtime, so it was not affected and is unchanged. On `mayaz.ilk` exactly the eight tier `README.md` files leave
  the unit; 139 files remain.
- **Build gate.** `cmd_build`'s stale-unit test moved into `stale_drivers()` unchanged, so it can be tested.
- **Tests.** `python3 proto/ilk/test_ilk.py`: 11 tests pass in 0.06 s. The identity tests use a temporary package
  with an end-to-end driver (`golden` evidence) and check four things. Editing, adding or removing tier
  READMEs/notes leaves the unit and the cell hashes unchanged. Editing a column source, a shared header, the shared
  runtime (`_model.c`), a CPU-tier `.s` or a graph builder (`_graph.py`) changes the unit. A doc a source includes
  is hashed. `stale_drivers` keeps a passing record after a docs-only edit and flags it after a runtime edit.
  Mutation check: with the old "hash every file" rule, the doc and stale-evidence tests fail.
- **Checks run.** `ilk.py align proto/mayaz.ilk` passes. A focused
  `.venv-ref/bin/python ilk/ilk.py check mayaz.ilk --col colscale` passed for t8103, c99, agx and vulkan (5 s). It
  wrote to `ledger.json`, which was restored afterwards; ledger changes are not committed.
- **Migration / recheck path.** This is documented in [`proto/mayaz.ilk/bin/README.md`](../proto/mayaz.ilk/bin/README.md) ("When the identity
  changes"). Any `ilk.py` edit, including this one, changes every cell hash and unit, so `build` refuses on every
  platform until it is checked again. On each machine (M1 `linux-aarch64`, M4 `darwin-arm64`, tosh
  `linux-x86_64`), run `ilk/ilk.py check mayaz.ilk && ilk/ilk.py build mayaz.ilk` (plus any `--target` builds that
  are published), then run `ilk/ilk.py merge mayaz.ilk <ledger>` here. Published `bin/` folders keep working until
  then. That full recheck and republish is the coordinator's/user's step. It was not run here, and the
  `darwin-arm64`/`linux-x86_64` hosts were not available to this lane.
