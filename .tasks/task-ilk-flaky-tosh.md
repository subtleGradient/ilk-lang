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

Done when the cause is named in Evidence, the fix (or the explicit
serialisation) is committed, and five runs under the same load pass.
