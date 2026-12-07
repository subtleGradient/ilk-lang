---
id: task-nuclear-cards-atomic
level: low
status: in-progress
blocked_by: []
---

# Bulk atomic data pull into the card long format

Writes only `nuclear/cards/data/atomic/`. Done when the raw cache has a sha256
manifest, the long-format CSV follows [the schema](../nuclear/cards/schema.md),
and row counts and parse errors are reported.
