---
id: task-ilk-mc-source
level: low
status: pending
blocked_by: ["task-ilk-mc-roundtrip"]
---

# Build a cell straight from its listing

Let a listing *be* a cell's implementation: `impl/<tier>/<col>.ilk.a64.htm`
with no `.s` or `.c` beside it. `ilk` assembles the listing into words and
links them like any other cell. The simplest route is probably a generated
`.s` of `.inst` words between the `CELL`/`ENDCELL` macros, since branches
and `adr` stay inside the cell. If it has another `.s` or `.c` source too,
the existing drift gate applies. The cell hash covers the listing's words
(and the build identity), exactly as for a `.s` cell. Pick the convention,
write it into the ilk.py docstring and [the listing
design](../proto/notes/ilk-mc-listing-design.md), and make `ilk align`
accept a listing-only cell.

Done when a listing-only copy of `bias` (its `.s` moved aside in a test
fixture) builds and passes `ilk check --col bias` on cake with the same
words and the same ledger cell hash as the `.s` build, and a listing using
an encoding outside the table is refused with file:line.
