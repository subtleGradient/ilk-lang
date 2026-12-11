---
id: task-ilk-flaky-tosh
level: low
status: pending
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
