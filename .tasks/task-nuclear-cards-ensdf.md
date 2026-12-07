---
id: task-nuclear-cards-ensdf
level: low
status: done
blocked_by: []
---

# Bulk ensdf data pull into the card long format

Writes only `nuclear/cards/data/ensdf/`. Done when the raw cache has a sha256
manifest, the long-format CSV follows [the schema](../nuclear/cards/schema.md),
and row counts and parse errors are reported.

## Evidence

IAEA Live Chart API, 6,773 raw responses with sha256 manifest (79 MB cache git-ignored).
194,983 levels (3,384 nuclides), 299,105 gammas (2,288 nuclides), committed gzipped;
`properties_long.csv` 11,726 rows on 4,727 cards. 288 abundances match NUBASE2020 exactly.
API ground-state moments wrong for ~410 nuclides (e.g. 12C 0+ given its 2+ Q), so moments come
from the per-level ground row only (931 μ, 593 Q). 568 ground Jπ differ from NUBASE2020 (listed);
16,634 levels on unknown offsets; per-nuclide ENSDF cut-offs 1990–2026; gamma limits not
representable in the API; 29 nuclides absent from NUBASE labelled conventional.
