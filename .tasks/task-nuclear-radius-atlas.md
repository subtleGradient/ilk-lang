---
id: task-nuclear-radius-atlas
level: low
status: done
blocked_by: ["task-nuclear-atlas"]
---

# Add measured/evaluated charge-radius coverage across the chart

Index a source-pinned, evaluated compilation of nuclear RMS charge radii. Join to the ground-state atlas with original uncertainties and provenance, separate inferred/evaluated values from direct measurements, keep missing rows. Match compatible upstream observable identities, retain all variants, and separate proxy references, signed mean-square radii and resonance caveats. Done when the census row counts and overlap can be regenerated; identity availability is not an accuracy score.

## Evidence

[charge-radius census and source pin](../nuclear/atlas/charge-radii/README.md). The stdlib generator ran on `tosh`; local regeneration matched both CSVs byte for byte. Checked all 3,558 atlas identities in order and all 33 upstream radius rows field for field. Published rms coverage: 908 present, 2,650 missing. Intersection: 30 ground-state rms variants for 13 identities; two signed neutron variants and one ⁸Be resonance proxy counted separately. No residuals computed.
