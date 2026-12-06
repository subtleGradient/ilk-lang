You are side B (astra-B); the other side is astra-A.

ROLE: proposer (round 0, blind; the other side is answering the same question independently).
Answer the question in QUESTION below with a concrete plan or decision. State assumptions, what would falsify the
plan, the cheapest first step, and how success is checked. End with the line: VERDICT: PROPOSAL

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-radius-wide.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# How should we show the gamut of charge-radius errors without selecting favorable variants?

Use the [chart-wide census](../atlas/charge-radii/README.md): 908 published rms radii, 30 upstream rows covering 13 directly matchable identities, preliminary-only rows separate. Prior: a single geometric radius law is a cheap descriptive comparator, not precision theory, and charge radius differs from sharp matter radius. Decide exact reference edition/subset, dimensioned fixed baseline (or abstain if missing coefficient provenance), physical applicability, residual sign/units, robust descriptive metrics by prespecified mass ranges, uncertainties and treatment of output rounding, and handling of multiple upstream variants and fitted values. Freeze runner on tosh before comparison. Prefer showing every row/variant and one neutral group summary (no best-of). No new fits after seeing errors. No ranking missing outputs as wrong, measured radius as theory, or legacy script values as new independent tests. Include a simple decision rule for whether cheap law or upstream is worth further broad exploration; no new single-isotope work. Do not perform any residual comparison in the debate.



===== CONTEXT FILE nuclear/atlas/charge-radii/README.md =====
# Ground-state rms charge-radius census

Of the 3,558 [atlas ground-state identities](../ground-states.csv), **908 have a published evaluated rms charge radius; 2,650 do not** in this edition. The [coverage CSV](coverage.csv) retains every identity in atlas order. Of the 147 identities with preliminary values, 99 also have published rms values and 48 have preliminary values only. Neither column fills gaps in the other.

## Source and units

I. Angeli and K. P. Marinova, *Table of experimental nuclear ground state charge radii: An update*, Atomic Data and Nuclear Data Tables 99 (2013), 69–95, [DOI:10.1016/j.adt.2011.12.006](https://doi.org/10.1016/j.adt.2011.12.006). The [IAEA electronic table](https://www-nds.iaea.org/radii/charge_radii.csv) carries separate published and preliminary columns. The [frozen CSV](charge_radii.csv) is from [archive revision 532c8ac](https://raw.githubusercontent.com/Armatores/Simureality/532c8ac2ffb75e652dcf82c181eebd27461adc10/charge_radii.csv); its bytes also matched the CSV body served by [a text relay of the IAEA URL](https://r.jina.ai/https://www-nds.iaea.org/radii/charge_radii.csv). SHA-256: `683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6`. Original header:

```csv
z,symbol,n,a,radius_val,radius_unc,radius_preliminary_val,radius_preliminary_unc
```

`source_line` is one-based including the header. Values and absolute uncertainties are copied as decimal strings in fm, including trailing zeros. The exception is the free neutron: its `−0.1149 ± 0.0027` is a signed mean-square charge radius in fm², recorded in separate columns. Blank fields mean absent, never zero. The table gives evaluated results, including radii inferred from relative measurements; it does not identify the measurement method per row. No entry is classified here as an individual direct measurement.

## Intersection with upstream

The [radius variants](upstream-radius-variants.csv) preserve all original fields of all 33 radius rows in [observations.csv](../upstream/observations.csv), including printed references, calibration labels and stdout locations. The published rms intersection requires matching `(Z,A)`, ground state, no final state, `rms_charge_radius`, fm, a published value, and no proxy flag.

| Result | Upstream rows | Identities |
|---|---:|---:|
| Published ground-state rms available | 30 (28 descriptive; 2 fit targets) | 13 |
| Free neutron: signed mean-square only | 2 (1 descriptive; 1 fit target) | 1 |
| ⁸Be: ground resonance, proxy reference, no evaluated radius in this table | 1 | 1 |

Counts measure identity and observable availability. Variants are not independent measurements. No residuals or accuracy comparisons were computed; those require a separate preregistration.

From the repository root, run `python3 nuclear/atlas/charge-radii/census.py` to verify the source checksum, rebuild both CSVs offline with the standard library, and print the counts.
