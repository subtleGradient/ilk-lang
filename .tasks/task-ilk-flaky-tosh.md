---
id: task-ilk-flaky-tosh
level: low
status: done
blocked_by: []
---

# Find the 10 failures `ilk/test_ilk.py` shows on a loaded tosh

Two lanes (honest-labels and ilk-mc-roundtrip, 2026-12-09) each saw one
`python3 ilk/test_ilk.py` run on tosh report 10 failures while tosh was
busy, at load around 13 with other lanes building Lean. Reruns passed, and
nobody captured the log. A test that fails under load is either a real race
(shared build dirs, the ledger, Lean's `.lake` between lanes, timeouts) or
a timing assumption, and both matter, because agents run concurrently on
tosh all day.

Reproduce it under load: run several lanes' test suites at once on tosh,
or add synthetic CPU load. Capture the failing log, find the cause, and fix
it or make the assumption explicit.

Seen again 2026-12-09 on lane/ratify-redteam (load 13.6, five other lanes running): 10 failures, all in
`test_ratify.FullRun`, each `AssertionError: 'draft' != 'ratified v1'` at the first assertion of `voided` (the copy
of the shared fixture is not `ratified`). So the shared `setUpClass` ratification was refused under load, which
points at a timeout or a shared `.lake` in a Lean or replay step, not at ten separate bugs. `FullRun` alone passed
12/12 minutes later, and the full suite passed at load 9. The full log was not kept.

Done when the cause is named in Evidence, the fix (or the explicit
serialisation) is committed, and five runs under the same load pass.

## Evidence (2026-12-09)

**Cause: a fresh lane dir, not load.** `ilk ratify` built the IlkLean library lazily, on the first
`Ctx.lean()` call (G4). G2 and G3 run before that and shell out to the package's `xcheck.py`, whose
driver does `import IlkLean` through `lake env lean`, and `lake env` does not build. On a lane dir with
no `ilk/lean/.lake/build` yet, the xcheck exits 2 with
`No directory 'IlkLean' or file 'IlkLean.olean' in the search path entries: ...`, so
`test_ratify.FullRun`'s one shared ratify run refuses G2 and G3 and all its tests fail: exactly 10
(9 tests, one with 4 subtests). The next run passes because the Prove tests in the first run built
`.lake`. The two original sightings were first runs in their lane dirs while tosh was busy; the load was
a coincidence.

- Captured (2026-12-09, three fresh lanes ft-a/b/c at once plus 6 nice'd busy loops): each
  `Ran 89 tests ... FAILED (failures=10, skipped=1)`; the 10 are all `test_ratify.FullRun`, with
  `G2: REFUSED ... (xcheck exit 2)` and `G3: REFUSED ... xcheck.py: Lean reference and rank 2 disagree
  or broke (exit 2): /home/tom/.elan/toolchains/leanprover--lean4---v4.34.0/lib/lean`, the last line of
  the missing-olean error above.
- Separated the two suspects (2026-12-10, ambient load ~10, no generator): rerun in built ft-a → `OK
  (skipped=1)`; a new lane ft-d → `FAILED (failures=10)`. Running `lake env lean` on an `import IlkLean`
  file with `.lake` moved aside reproduces the exact message.
- No shared state between lanes was involved: each lane has its own `ilk/lean/.lake`, and `~/.elan` is
  only read.

**Fix** (`ilk/ratify.py`): `Ctx.lean_ready()` builds IlkLean once per case and returns lake's env. It runs
before `xcheck.py` and before every pre.toml/redteam command (they get lake on PATH too), and `Ctx.lean()`
uses it. The `xcheck.py` contract in the module docstring now says so. If Lean is absent, scripts run
as before; a failed library build stops ratify with exit 2.

**After the fix** (2026-12-10): five fresh lanes (ft-a..e, removed beforehand) ran `python3
ilk/test_ilk.py` at once with 4 nice'd busy loops, load average 14 to 21: 5/5 `Ran 89 tests ... OK
(skipped=1)`. The lanes were then cleaned and the loops stopped. Gold only ran the Lean-less
`ilk/test_ratify.py` (`OK (skipped=13)`).
