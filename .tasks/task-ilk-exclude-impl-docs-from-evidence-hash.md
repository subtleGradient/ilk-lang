---
id: task-ilk-exclude-impl-docs-from-evidence-hash
level: low
priority: P1
status: pending
blocked_by: []
---

# Stop unrelated implementation README edits from staling evidence

`ilk.py`'s `unit_hash` currently hashes every file under `impl/`, including
tier README files. During the M4 Neural Engine work, updating
`impl/ane/README.md` after starting a full check changed the unit identity and
forced the check to be repeated, even though the implementation had not
changed.

Change evidence identity so documentation-only edits under `impl/` do not
invalidate a passing result. Preserve evidence integrity: every file that can
affect the implementation, generated graph, build, or checker must still be
hashed, including a documentation file if a tool actually consumes it as an
input. Coordinate the exclusion with discovery's existing `DOC_EXT` behavior;
do not assume that every non-source file is harmless.

Done when regression tests demonstrate that:

- Editing an unconsumed tier README leaves the relevant evidence identity
  unchanged, including for an end-to-end driver.
- Editing an implementation source, shared runtime, graph builder, or other
  consumed build input changes the applicable identity.
- A build cannot reuse stale evidence after a meaningful implementation or
  build-input change. Existing ledger records and published builds have a
  documented migration or recheck path if the identity algorithm changes.

Run the applicable checks on available hardware and record any platforms
that could not be verified.
