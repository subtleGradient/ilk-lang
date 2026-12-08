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

Counts measure identity and observable availability. Variants are not independent measurements. The separately [preregistered comparison](protocol.md) reports [residuals and both decision gates](results/README.md).

From the repository root, run `python3 nuclear/atlas/charge-radii/census.py` to verify the source checksum, rebuild both CSVs offline with the standard library, and print the counts.
