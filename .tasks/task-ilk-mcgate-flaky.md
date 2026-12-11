---
id: task-ilk-mcgate-flaky
level: low
status: pending
blocked_by: []
---

# `ilk/test_mcgate.py` sometimes fails on gold

Seen 2026-12-11 by the checker-hash lane: one failure in six runs, and one in two with the older tool, so it predates that change. No log was
kept. The last "flaky" test here was a real bug (`task-ilk-flaky-tosh`), so treat it as one. Capture the failing output first.

Done when the cause is named with the captured failure, and 20 runs in a row pass.
