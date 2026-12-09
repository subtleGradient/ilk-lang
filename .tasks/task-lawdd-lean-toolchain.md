---
id: task-lawdd-lean-toolchain
level: low
status: pending
blocked_by: []
---

# Pin Lean and make `ilk prove` run it

Context: [task-lawdd](task-lawdd.md). None of gold, tosh or cake has Lean
installed on PATH today. Gold and tosh have no Nix; cake has Nix. Bend's
`--verdict` uses Lean v4.34.0 (see [repos/bend/AGENTS.md](../repos/bend/AGENTS.md)),
which is a reasonable default pin unless a newer stable release is clearly
better.

- Add a Lean project at `ilk/lean/` with a `lean-toolchain` pin and no
  dependencies. Install the pinned toolchain user-locally (elan under `~`)
  on tosh, and through Nix or elan on cake. Don't install it system-wide.
  Add Lean to `flake.nix` if that is cheap.
- Add a minimal `ilk prove PKG [--col C]` command, or a separate
  `ilk/prove.py` that `ilk.py` calls. It finds the package's `.ilk.lean`
  files, runs Lean on them and reports pass/fail with timings. No ledger
  writes yet; that is [task-lawdd-ledger](task-lawdd-ledger.md).
- Include a trivial fixture `.ilk.lean` that passes and one that fails.

Done when `tools/ilk-remote tosh -- python3 ilk/ilk.py prove <fixture>` and
the same on cake pass the good fixture and fail the bad one, the cold and
warm times are recorded in Evidence, and `python3 ilk/test_ilk.py` still
passes.
