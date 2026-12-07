---
id: task-nuclear-cards-ensdf
level: low
status: in-progress
blocked_by: []
---

# Bulk ensdf data pull into the card long format

Writes only `nuclear/cards/data/ensdf/`. Done when the raw cache has a sha256
manifest, the long-format CSV follows [the schema](../nuclear/cards/schema.md),
and row counts and parse errors are reported.
