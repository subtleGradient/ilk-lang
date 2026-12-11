---
id: task-ilk-checker-hash-scope
level: low
status: in-progress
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
