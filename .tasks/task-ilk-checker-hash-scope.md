---
id: task-ilk-checker-hash-scope
level: low
status: pending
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
