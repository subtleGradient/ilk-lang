---
id: task-lawdd-lean-toolchain
level: low
status: done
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

## Evidence (2026-12-09)

- **Toolchain.** Lean v4.34.0 (the Bend pin; commit 293d5d0) through user-local elan: tosh had it, and on cake
  `~/.elan/bin/elan toolchain install leanprover/lean4:v4.34.0` added it beside the v4.35.0 already there (cake's
  default is v4.36.0; `ilk/lean/lean-toolchain` selects 4.34.0 inside the project). Nothing system-wide. Not added to
  `flake.nix`: Nix has no Lean the pin matches without more work, and `prove` finds elan's `lake` on PATH or in
  `~/.elan/bin`. Gold has none, as intended.
- **Project.** `ilk/lean/`: `lean-toolchain`, `lakefile.toml` (one library `IlkLean`, no dependencies),
  `IlkLean.lean` (root) and `IlkLean/Basic.lean` (placeholder). The AArch64 model goes under `IlkLean/`.
- **`ilk prove PKG [--col C]`** is `ilk/prove.py`, called from `ilk.py` before the spec is parsed. It finds laws at
  `PKG/laws/<col>.ilk.lean` and proofs at `PKG/impl/<tier>/<col>.ilk.lean` and assembles one Lean file per proof
  (prelude `import IlkLean`, `laws/_*`, the law in `namespace <pkg>.<col>`, **the cell hook** `prove.cell_hook`,
  `impl/<tier>/_*`, the proof, then a generated `example : <pkg>.<col>.NAME := NAME_proof` per law). A proof that
  restates a weaker law fails there (`prove-weak.ilk`). Errors map back to file:line. A RATIFIED status digest that
  no longer matches the text reports UNRATIFIED. A `sorry` fails. Exit 0 pass, 1 fail, 2 no Lean or no proofs. No
  ledger writes. `prove.law_check` is the one place to turn the check into `Ilk.Holds`.
- **Migration step 0.** `align`, discovery and the unit identity ignore every `*.ilk.lean` (`PROOF_EXT` in `ilk.py`).
  Nothing under `laws/` was ever read by `align`.
- **Not done:** the subset gate, the ADMISSIONS pre-check, and the `//@` annotation/DWARF binding.
- **Fixtures** (`ilk/fixtures/`): `prove-good.ilk` (passes), `prove-bad.ilk` (wrong proof), `prove-weak.ilk` (proof
  states something weaker). Tests: `Prove` (skips without Lean) and `ProveFiles` (no Lean) in `ilk/test_ilk.py`.
- **Results** (`tools/ilk-remote HOST -- python3 ilk/ilk.py prove ilk/fixtures/prove-{good,bad,weak}.ilk`), both hosts:
  good PASS, bad FAIL, weak FAIL, with Lean's message mapped to `impl/aarch64/add.ilk.lean:3:2`.

  | host | cold (fresh lane: lib build + proof = total) | warm |
  |---|---|---|
  | tosh | 0.55 s + 0.30 s = 0.86 s | 0.15 s + 0.29 s = 0.45 s |
  | cake | 0.48 s + 0.21 s = 0.69 s | 0.16 s + 0.23 s = 0.39 s |

  (`lake build` of the one-module library; "cold" excludes the one-time elan toolchain download, about 10 s on cake.)
- **Tests.** `python3 ilk/test_ilk.py`: 31 tests OK locally (Lean tests skipped, gold has none) and on tosh.
  On cake it ran 31 with one failure, `Sharing.test_override_and_identity`, a `/private/var` vs `/var` path
  comparison on macOS, unrelated to this task (an existing test; not fixed here).
