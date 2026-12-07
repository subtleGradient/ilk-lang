---
id: task-nuclear-cards-atomic
level: low
status: done
blocked_by: []
---

# Bulk atomic data pull into the card long format

Writes only `nuclear/cards/data/atomic/`. Done when the raw cache has a sha256
manifest, the long-format CSV follows [the schema](../nuclear/cards/schema.md),
and row counts and parse errors are reported.

## Evidence

NIST ASD v5.12 ionization energies (6,019 spectra, Z 1–110), NIST SRD 144 isotopic
compositions (3,352 isotopes), CIAAW 2021+2024 atomic weights (118 elements), 456 neutral
levels; `properties_long.csv` 24,753 rows on 6,309 cards. 116 raw responses with sha256 in
`nuclear/cards/data/atomic/raw/manifest.csv`, hashes re-checked; offline rebuild via
`scripts/parse.py`. ASD measured/semi-empirical/theoretical marks kept (311/919/4,617).
Gaps: 4 parse stops (B I, Ce I, Pr I, Tb I), no ion levels, no lines, no isotope shifts.
