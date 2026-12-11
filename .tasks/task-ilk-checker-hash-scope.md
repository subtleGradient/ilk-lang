---
id: task-ilk-checker-hash-scope
level: low
status: done
blocked_by: []
---

# Stop a checker edit from voiding every record on every platform

Adding two checks to `ilk check` (2026-12-11) voided all 373 passing records, because the checker's code is in every cell's hash. That is the
safe direction, but it costs a re-run on three hosts, gold included, and will discourage improving the checker.

Keep the safety and cut the cost: version each check separately, so a record says which checks it passed under which version. Adding a check
then leaves the old evidence standing, with the new check listed as missing. Changing or fixing an existing check still voids what rested on it.
The exhaustive-sweep memos (about 170 s on cake) should survive any edit that doesn't touch the sweep or the reference.

Done when adding a dummy check leaves every label intact except for the new missing item, changing an existing check voids only what used it, and
tests show both.

## Design (2026-12-11)

One rule, written once in the [ilk.py](../ilk/ilk.py) docstring ("Checks"); this section is the why.

- **A check** is a top-level function `check_<name>` in `ilk.py`. There's no registry. One with a `lines` parameter runs the
  `\ev` lines whose kind is `<name>` (up to the first `-`); one without runs on every cell.
- **Its version is derived, never written:** a hash of the code it can reach. [checks.py](../ilk/checks.py) reads the tool's source and follows every
  name the function mentions, through `ilk.py` and the sibling modules it imports, to the files it names (abicall.c, a64_call.h, a64.toml).
  Every check also starts from the two functions all of them go through: `bench` (build the libraries, gate the listings) and `judge` (run the
  checks, decide). Comments and docstrings don't count. Names are over-approximated, so when in doubt an edit voids.
- **A record names** the cell (`hash`: its files, contract, law sources and build identity, no checker code) and `checks: {name: version}`.
  Evidence counts while the hash is the cell's and the version is the check's. A check the cell needs and the record doesn't name is listed as missing.
- **`bounded`** names its own version (the harness and what it uses of ilk) and the cell's harness files. The unit hash takes the end-to-end check's version where it took all of ilk.py.
- **Sweep memos** are keyed by the closure of the sweep and the law namespace only: not the build, the call or other checks.
- **`build` stays strict:** it binds a cell only when no needed check is outdated or missing. Labels keep old evidence; publishing asks for today's checks.
- **The closure itself is tested:** a trace of a real check must not enter a function its version doesn't cover.

**Migration:** recompute each record's old hash with the old tool, under the platform, toolchain and driver the record names. Only when it equals the recorded hash does the record get
the new hash and versions. Everything else stays as it is, and a record with no `checks` earns nothing.

## Evidence (2026-12-11)

**Reached: done**, on the criteria above; what is left coarse or open is listed last. The rule is in the [ilk.py](../ilk/ilk.py) docstring
("Checks"); `ilk checks [NAME]` prints the versions, or every definition and file under one.

### What an edit voids

Each row is a planted edit in [test_checks.py](../ilk/test_checks.py) (31 of them), applied to a copy of the tool.

| edit to | voids | sweep memos |
|---|---|---|
| a new `check_<name>` | nothing; it's listed as missing | survive |
| `check_rand` / `check_exh` / `check_pairs` | that check | survive |
| case generation (`DIST`), comparison (`run_cell`), the native call (`cell_call`, abicall.c, a64_call.h) | rand, empty, bounded | survive |
| empty-size rules (`empty_lines`, `cap_floors`, `run_empty`) | empty, bounded | survive |
| law evaluation (`law_namespace`), the guarded arrays (`Arr`) | rand, empty, exh, bounded | **redone** |
| the sweep (`run_exh`, `exh_judge`, its constants) | exh | **redone** |
| `golden_check` | golden, pairs, and the drivers' units | survive |
| reading `\ev` (`parse_ev`), the compiler flags | every check, and bounded | survive |
| the build (`write_build`, generated headers), the listing gate, `judge`, `bench` | every check, not bounded | survive |
| bounded/bounded.py, or a column's own `laws/<col>_bounded.*` | bounded | survive |
| the listing reader, labels, printing, profile, comments, docstrings | nothing | survive |

### Two holes closed on the way

The old hash didn't cover `cmd_check`'s own judging (seeds, the golden count, "no case ran") or the build code (only a hand-bumped
`GEN_VERSION`). Both are in every version now. `bounded` didn't notice an edit to its harness; now it does.

### Tests

- **Versions:** the 31 edits, each with the exact set it voids. They gave the same versions on Python 3.12 (tosh) and 3.14 (cake, gold).
- **Commands:** a small package through the real `ilk check` and `ilk status`: a dummy check leaves every label as it was plus `check dummy (not run)`; changing
  `check_rand` or `run_cell` voids only what used it; a sweep judges 0 outputs again after three unrelated edits; `build` binds nothing a new check hasn't seen.
- **Trace:** real checks (the small package, and four columns of `common` on every tier) under a profiler: every tool function entered and data file
  opened is under the check's version. This is the guard against a scope that's too narrow.

### The ledger

[migrate_checks.py](../ilk/migrate_checks.py) recomputes each record's old hash with the tool at 1cb3c84, under the platform, toolchain and driver the record names.

| platform | moved | left stale |
|---|---:|---|
| darwin-arm64 | 113, bias's and gather's `bounded`, 8 driver units | 15 (m04core, m05core: stale before) |
| linux-x86_64 | 102, 7 driver units | 25 (the same two packages) |
| linux-aarch64 | 0 | all 142 passing ones: still gold's to redo |

`ilk status` prints the same cell labels before and after for mayaz, dllm, common, hlike and hatom on the first two.
Moving a record says the old checks are today's. Of the code the versions cover, only `run_exh` (its memo file is now an argument) and `exh_memo_key` changed; the loops moved from
`cmd_check` into `check_` functions, and abicall.c's comment changed. The real runs agree (below).

**Re-earned for comparison, not merged:** 125 records checked again with the new tool: 57 on tosh (common, mayaz, hlike and hatom in full), 68 on cake (mayaz, hlike and hatom in
full, ten dllm cell columns). None differs from its migrated record in hash, versions, units, cases, worst excess or evidence lines. Not re-run: cake's common (a lane was using it),
and dllm's end-to-end goldens on both hosts, so those rest on the migration alone.

**Full test run on tosh:** `test_ilk.py`, 133 tests, OK (5 skipped). On cake: test_checks, test_check and test_abicall, OK.
**Memos, for real:** after the first sweep under the new key (gelu 235 s on tosh, 104 s on cake), mayaz's sweeps on tosh reused every verdict common's had judged: 0 references computed, gelu in 56 s.

**When colscale's `bounded` run lands:** its records are in the old form. If `proto/ledger.json` conflicts in the merge, keep master's and run
`python3 ilk/migrate_checks.py`. It's safe to repeat, and moves only what the old tool accepts.

### Left coarse, or open

- Shared build code voids every check on every tier, even an edit that only touches a GPU backend. So do the shared `Column`, `Program` and `Tier` classes.
- A C file counts whole, comments included. The walk over-approximates: an attribute of unknown type counts for every class with that method.
- The walk can't follow a computed name. A test forbids them in covered code, except where `judge` looks up `check_<name>`.
- What isn't in a version: code whose result is in the cell hash (`checks.INPUTS`), and `cmd_check`'s bookkeeping around `judge`.
- NumPy's and SciPy's versions aren't part of a record's validity, as before; they're in its toolchain pin.
- `ilk check` still runs every check of a cell. Running only the missing or outdated ones would make a new check nearly free to roll out; that's not done.
- Old sweep memos aren't migrated: the first sweep of each column runs once more per host.
- `test_mcgate.py` failed with 1 error in 1 of 6 runs on gold, and in 1 of 2 runs of the unchanged old tool (`SystemExit: 2`). I didn't find the cause; the other runs passed.
