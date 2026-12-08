# Spot check of the generated papers

Written by [spot_check.py](spot_check.py) (regenerate; do not hand-edit). It compares paper text with the raw AME2020 and NUBASE2020 files, the raw LiveChart ENSDF responses and the cached `decay_rads` responses (hashes against the [manifest](../cards/data/decay_rads_manifest.csv)). It does not check the arithmetic rows, mass models, moments, β rows or electron and X-ray rows.

## 10 random papers (seed 20261207)

`ok` = matches; `n/a` = nothing to compare; **FAIL** = mismatch.

| Paper | mass excess (AME2020) | B/A (AME2020) | T½ (NUBASE2020) | Jπ (NUBASE2020) | decay modes (NUBASE2020) | parents (NUBASE2020) | levels (ENSDF) | γ transitions (ENSDF) | radiation γ and α lines (decay_rads) |
|---|---|---|---|---|---|---|---|---|---|
| [nuc-21-38](nuc-21-38.md) | ok | ok | ok | ok | ok | ok | ok | n/a | ok |
| [nuc-27-31](nuc-27-31.md) | ok | ok | ok | ok | ok | n/a | ok | ok | ok |
| [nuc-27-38](nuc-27-38.md) | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| [nuc-28-48](nuc-28-48.md) | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| [nuc-45-62](nuc-45-62.md) | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| [nuc-46-68](nuc-46-68.md) | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| [nuc-48-60](nuc-48-60.md) | ok | ok | ok | ok | ok | ok | ok | ok | n/a |
| [nuc-80-95](nuc-80-95.md) | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| [nuc-85-119](nuc-85-119.md) | ok | ok | ok | ok | ok | ok | ok | ok | ok |
| [nuc-96-149](nuc-96-149.md) | ok | ok | ok | ok | ok | ok | ok | ok | ok |

What was compared:

- `nuc-21-38`: mass excess (AME2020): -10829.55 ± 249.64 keV; AME -10829.55 ± 249.64; T½ (NUBASE2020): 12# ms >620ns = 0.012 s; NUBASE 12# ms; levels (ENSDF): 1 shown, 1 raw, 0 mismatched; radiation γ and α lines (decay_rads): 0 shown, 0 raw
- `nuc-27-31`: mass excess (AME2020): -59847.292 ± 1.153 keV; AME -59847.292 ± 1.153; T½ (NUBASE2020): 70.844 d 0.020 = 6120921.6 ± 1728 s; NUBASE 70.844 d; levels (ENSDF): 340 shown, 340 raw, 0 mismatched; γ transitions (ENSDF): 237 shown, 237 raw; radiation γ and α lines (decay_rads): 9 shown, 9 raw
- `nuc-27-38`: mass excess (AME2020): -59185.205 ± 2.083 keV; AME -59185.205 ± 2.083; T½ (NUBASE2020): 1.16 s 0.03 = 1.16 ± 0.03 s; NUBASE 1.16 s; levels (ENSDF): 24 shown, 24 raw, 0 mismatched; γ transitions (ENSDF): 39 shown, 39 raw; radiation γ and α lines (decay_rads): 13 shown, 13 raw
- `nuc-28-48`: mass excess (AME2020): -42190 ± 300 keV; AME -42190.0 ± 300.0 #; T½ (NUBASE2020): 234.6 ms 2.7 = 0.2346 ± 0.0027 s; NUBASE 234.6 ms; levels (ENSDF): 9 shown, 9 raw, 0 mismatched; γ transitions (ENSDF): 8 shown, 8 raw; radiation γ and α lines (decay_rads): 0 shown, 0 raw
- `nuc-45-62`: mass excess (AME2020): -86863.711 ± 12.051 keV; AME -86863.711 ± 12.051; T½ (NUBASE2020): 21.7 m 0.4 = 1302 ± 24 s; NUBASE 21.7 m; levels (ENSDF): 84 shown, 84 raw, 0 mismatched; γ transitions (ENSDF): 155 shown, 155 raw; radiation γ and α lines (decay_rads): 45 shown, 45 raw
- `nuc-46-68`: mass excess (AME2020): -83490.346 ± 6.948 keV; AME -83490.346 ± 6.948; T½ (NUBASE2020): 2.42 m 0.06 = 145.2 ± 3.6 s; NUBASE 2.42 m; levels (ENSDF): 63 shown, 63 raw, 0 mismatched; γ transitions (ENSDF): 118 shown, 118 raw; radiation γ and α lines (decay_rads): 11 shown, 11 raw
- `nuc-48-60`: mass excess (AME2020): -89252.423 ± 1.123 keV; AME -89252.423 ± 1.123; T½ (NUBASE2020): stable (no decay seen; limit >410Py); NUBASE stbl ; levels (ENSDF): 307 shown, 307 raw, 0 mismatched; γ transitions (ENSDF): 783 shown, 783 raw
- `nuc-80-95`: mass excess (AME2020): -7969.443 ± 81.085 keV; AME -7969.443 ± 81.085; T½ (NUBASE2020): 10.2 ms 0.3 = 0.0102 ± 0.0003 s; NUBASE 10.2 ms; levels (ENSDF): 7 shown, 7 raw, 0 mismatched; γ transitions (ENSDF): 6 shown, 6 raw; radiation γ and α lines (decay_rads): 1 shown, 1 raw
- `nuc-85-119`: mass excess (AME2020): -11875.252 ± 22.668 keV; AME -11875.252 ± 22.668; T½ (NUBASE2020): 9.12 m 0.11 = 547.2 ± 6.6 s; NUBASE 9.12 m; levels (ENSDF): 15 shown, 15 raw, 0 mismatched; γ transitions (ENSDF): 13 shown, 13 raw; radiation γ and α lines (decay_rads): 67 shown, 67 raw
- `nuc-96-149`: mass excess (AME2020): 61004.524 ± 1.149 keV; AME 61004.524 ± 1.149; T½ (NUBASE2020): 8.25 ky 0.07 = 260344639500 ± 2208984820 s; NUBASE 8.25 ky; levels (ENSDF): 58 shown, 58 raw, 0 mismatched; γ transitions (ENSDF): 61 shown, 61 raw; radiation γ and α lines (decay_rads): 34 shown, 34 raw

## Same checks over all 3558 papers

| Check | ok | FAIL | n/a | Failing (first 10) |
|---|---|---|---|---|
| mass excess (AME2020) | 3558 | 0 | 0 | — |
| B/A (AME2020) | 3556 | 0 | 2 | — |
| T½ (NUBASE2020) | 3458 | 0 | 100 | — |
| Jπ (NUBASE2020) | 3373 | 0 | 185 | — |
| decay modes (NUBASE2020) | 3373 | 0 | 185 | — |
| parents (NUBASE2020) | 3006 | 0 | 552 | — |
| levels (ENSDF) | 3356 | 0 | 202 | — |
| γ transitions (ENSDF) | 2288 | 0 | 1270 | — |
| radiation γ and α lines (decay_rads) | 3305 | 0 | 253 | — |
