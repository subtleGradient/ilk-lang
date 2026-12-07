# ENSDF nuclear-structure data (via IAEA LiveChart API)

Evaluated nuclear-structure data (ENSDF adopted levels, γ transitions,
ground-state moments and abundances) for every nuclide served by the IAEA
LiveChart, in tidy CSVs. The format follows the [card schema](../../schema.md).
Fetched 2026-12-07 (UTC).

## Source

- API: `https://nds.iaea.org/relnsd/v1/data?fields=<group>&nuclides=<A><el>`, documented in the
  [LiveChart API guide](https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html).
- Contents according to the guide: ENSDF (the guide says "April 2022 snapshot"); moments from N.J. Stone's IAEA
  tables INDC(NDS)-0794, -0816 (μ) and -0833 (Q); radii from Angeli & Marinova 2013; masses
  from AME2020; half-life seconds and some ground-state fields from NUBASE2020.
- **Edition.** The API does not give one ENSDF edition. The per-nuclide
  `ENSDF_publication_cut-off` dates run from 1990 to 2026, so the data is newer than the "April 2022 snapshot" the guide names.
  Every row keeps `ensdf_cutoff` and `ensdf_authors`. `extraction_date` (as reported by the
  API) is 2026-12-07 for every row.
- `nuclides=all` is accepted only for `ground_states`. For `levels` and `gammas` it silently returns
  the ground-states table, so levels and gammas were fetched one nuclide at a time (6 772
  requests, at most 6 concurrent, with retry).
- **The bulk `ground_states&nuclides=all` table is a different, partly wrong table**, not a
  bulk form of the per-nuclide data (see [the bulk ground-states investigation](../../weird/livechart-bulk-ground-states.md)):
  - for 460 nuclides it carries an older ENSDF cut-off than the per-nuclide `levels` rows, and 76 of
    them have a different Jπ (`bulk_vs_levels_gs.csv`);
  - it has decay modes that ENSDF does not (²²⁹Ra `A 100`);
  - it puts excited-level moments on ground states.

  `parse.py` uses it only as the nuclide index and for abundances, which the `levels`
  group lacks. The bulk abundances are used only where they equal NUBASE2020, which all 288 do;
  those rows carry flags `livechart_bulk_table;equals_nubase2020`. Ground-state Jπ, half-life and moments
  all come from the per-nuclide `levels` L0 row. The guide's return codes, sent as a bare number instead of CSV:
  `0` = valid request with no data, `1`–`5` = request errors, `6` = unknown error.
  Responses with code `0` are cached as `raw/<field>/*.invalid`. A code-`6` response (³⁸Ar gammas, transient) was
  re-fetched successfully.
- `decay_rads` (radiation from decays, by daughter) was not fetched *for this table set*. It was
  fetched later (2026-12-07, 13,992 requests, none failed) for the per-nuclide papers. Fetcher:
  `nuclear/papers/fetch_decay_rads.py`; cache: `nuclear/cards/data/raw/decay_rads/` (gitignored);
  manifest: `nuclear/cards/data/decay_rads_manifest.csv`. The API mixes isomer decays into
  ground-state responses and repeats X-ray lines in the γ response; see
  [the papers README](../../../papers/README.md).

## Reproduce

```sh
python3 -I scripts/fetch.py          # idempotent; fills raw/ and raw/fetch_log.jsonl
python3 -I scripts/parse.py          # writes every CSV below (reads ../../build/raw/nubase_4.mas20.txt)
python3 -I scripts/crosscheck.py     # writes crosscheck_nubase.csv
gzip -n -9 -c levels.csv > levels.csv.gz; gzip -n -9 -c gammas.csv > gammas.csv.gz
```

`parse.py` also reads [`livechart-branch-audit.csv`](../../weird/livechart-branch-audit.csv) for the
`livechart_operator_lost` flags. `levels.csv` and `gammas.csv` are git-ignored; the tracked copies are the
`.gz` files.

`raw/` is git-ignored, following the same convention as `build/raw/`. `manifest.csv` lists every cached file
with its URL, fetch time (UTC), HTTP status, size and sha256, so the cache can be rebuilt and
verified.

## Files

| file | rows | content |
|---|---:|---|
| `properties_long.csv` | 11 739 | shared long format (schema §3), **the only file the merger ingests** |
| `levels.csv(.gz)` | 194 983 | one row per ENSDF adopted level (ground state = `level_idx` 0) |
| `gammas.csv(.gz)` | 299 105 | one row per γ transition between adopted levels |
| `moments.csv` | 3 916 | μ and Q for ground states and excited levels, plus an audit of the API's ground-state moment table |
| `abundances.csv` | 288 | natural isotopic abundance |
| `nubase_level_map.csv` | 2 099 | NUBASE2020 non-ground states (not IAS) matched to ENSDF levels by energy |
| `not_in_nubase.csv` | 29 | LiveChart ground states that have no NUBASE2020 entry (see below) |
| `bulk_vs_levels_gs.csv` | 460 | ground states where the bulk table's ENSDF cut-off or Jπ differs from the per-nuclide L0 row (audit only) |
| `crosscheck_nubase.csv` | 567 | ground-state Jπ disagreements with NUBASE2020 (audit only) |
| `parse_errors.csv` | 372 | values that did not parse or are physically impossible; these are left out of `properties_long.csv` |
| `manifest.csv` | 6 773 | raw cache manifest |
| `sources.csv` | 1 | `iaea-livechart-ensdf` (schema §6) |

Coverage: 3 386 ground states. 3 384 nuclides have levels; ²³⁰Rn and ²⁵¹U have none (API code 0).
2 288 nuclides have γ transitions and 1 098 have none.

### Card ids

`nuc-Z-N` for ground states and `nuc-Z-N-L<k>` for excited levels, where `k` = the API's `idx`. The
API's idx is the ENSDF energy ordering, with 0 = ground state. `gammas.csv` links start and end
levels by these ids.

### properties_long.csv

Properties: `spin_parity`, `magnetic_moment` (mu_N), `quadrupole_moment` (b),
`natural_abundance` (%), `ensdf_level_count` (1, counts the ground state too),
`ensdf_max_level_energy` (keV; highest level with an absolute energy), and `same_state_as` (on
`nuc-Z-N-m<i>` cards, value = the matching `nuc-Z-N-L<k>`). The file has ground-state
properties only, plus the `same_state_as` links. Excited-level data stays in `levels.csv`, `moments.csv` and `gammas.csv`.

`source_id` is always `iaea-livechart-ensdf`. `note_id` is always `ensdf-livechart`; that note does not exist in `notes/` yet.

**Labels.** The API has no field that says whether a value is an evaluated experimental value or an evaluator assumption.
For example, ENSDF writes `0+` for even-even nuclides nobody has observed. So the parser uses NUBASE2020 as a guard:

- the card is not in NUBASE2020 → every row on it is `conventional`, flag `not_in_nubase`;
- NUBASE2020 gives no discovery year (the nucleus has not been observed) → `spin_parity` is `conventional`, flag
  `not_observed_nubase2020` (10 rows);
- NUBASE2020 marks the ground-state Jπ with `#` (from systematics) → `spin_parity` is `conventional`, flag
  `nubase_jp_systematics` (240 rows);
- otherwise the label is `measured`. Moments (Stone's tables are experimental) and abundances stay `measured`.

### levels.csv

| column | meaning |
|---|---|
| `energy_keV`, `energy_unc_keV` | excitation energy and its 1σ (absolute keV, as served) |
| `energy_shift`, `energy_offset_keV`, `ripl_shift_keV` | for levels at "X+E" (unknown offset X): `energy_keV` is **blank**, the shift letter and E are kept, and RIPL's suggested X is given separately (never added). 16 634 levels are on an unknown offset; 4 214 of them have a RIPL value. |
| `jp`, `jp_order`, `jp_flags` | Jπ verbatim from the API (it prints ENSDF's commas as spaces: `(5+ 6+ 7+)`). Flags: `tentative` (any parentheses), `jp_multiple`, `jp_range` (`TO`), `jp_lower_limit`/`jp_upper_limit` (`GE`/`LE`), `jp_bracketed` (`[...]`), `parity_only`, `jp_no_spin`. |
| `half_life_s`, `half_life_unc_s` | half-life in seconds, converted here from the raw value and unit. The ENSDF compact uncertainty (digits refer to the last printed digits) is made absolute. Year = 365.2422 d (the same year as the API and NUBASE). Asymmetric uncertainties: the larger side goes in `half_life_unc_s`, and `unc_plus=`/`unc_minus=` go in the flags. |
| `half_life_bound_s` | for `GT/GE/LT/LE` limits the bound goes **here only**. `half_life_s` stays blank, with flag `lower_limit`/`upper_limit` (+`inclusive` for GE/LE). A width limit is the opposite bound on T½. |
| `width_keV`, `width_unc_keV` | when ENSDF quotes a width Γ (eV/keV/MeV) instead of T½. T½ = ħ ln2/Γ with ħ = 6.582119569e-16 eV s, flag `from_width`. The T½ uncertainty from a symmetric width uncertainty is first order (`unc_first_order`). |
| `half_life_raw` | operator, value, unit and compact uncertainty exactly as served |
| `half_life_flags` | also `approx` (AP: value kept), `stable`, `raw_unit=`, `unparsed` |
| `decay_modes` | up to three modes as `MODE=%(unc)`. **The API has no operator column for branches**, so ENSDF `LE`, `LT`, `GT`, `>0` and `AP` are served as bare numbers (`>0` becomes `0`). See [the dropped-branch-operators investigation](../../weird/livechart-dropped-branch-operators.md). Do not use these as values, and never sum them. |
| `decay_flags` | `no_branch_operator_in_api` on every row with branches. On L0 rows listed in `livechart-branch-audit.csv` (408 nuclides), also `livechart_operator_lost` and `audit=<detail>` (with `;` written as `|`). No branch value enters `properties_long.csv`; the deck takes branches from NUBASE2020. |
| `isospin`, `magnetic_moment_*`, `quadrupole_moment_*`, `ensdf_*` | as served |

All our half-life conversions agree with the API's own `half_life_sec` to better than 1e-6. The symmetric uncertainties agree to 2 %; `parse.py` flags and logs any disagreement, and none occurred.

### gammas.csv

Transition energy and its uncertainty (keV); `relative_intensity` (relative to the strongest γ from the same start level =
100, as in ENSDF adopted gammas); multipolarity (verbatim, flags `tentative_multipolarity` for
`(...)` and `assumed_multipolarity` for `[...]`); mixing ratio; B(Eλ)/B(Mλ) in Weisskopf units;
total conversion coefficient. Start and end level energies and Jπ are repeated for convenience.
**Caveats:** the API serves no uncertainties for B(…) values (the columns are always blank, so they are
dropped). The gammas group has **no operator columns**, so a limit in ENSDF (e.g. an intensity `<2`)
cannot be told apart from a value here. Treat single gamma values with that in mind. 936
transitions have no end level.

### moments.csv

**API defect: do not use the `ground_states` table's moments.** For about 410 nuclides the
API's `ground_states` group gives a ground-state μ or Q that belongs to an excited state. For example, the ¹²C gs (0⁺)
gets Q = 0.06 b, which is the 2⁺₁ value. ⁵⁶Fe gs (0⁺) gets the 847 keV 2⁺ level's μ = 1.02 and Q = −0.23 b. ¹⁸⁰Ta gs (1⁺) gets
Q = 4.8 b, which is the 9⁻ isomer's value. The `levels` group's L0 row does not have this problem. So:

- Ground-state moments in `properties_long.csv` come **only** from the `levels` group's L0 row
  (931 μ, 593 Q), and only when the stated Jπ allows them.
- `moments.csv` has every `levels`-group moment (`api_table=levels`, `status=adopted_level`), plus
  every `ground_states`-group value that differs from L0 (`api_table=ground_states`), with
  `status` one of:
  - `gs_table_value_of_L<k>` (412): the value equals excited level k's moment;
  - `gs_table_differs_from_levels_L0` (154): both are ground-state values, probably from two
    compilations (e.g. ⁴⁷Ti μ −0.78814 vs −0.7865). The L0 (ENSDF adopted) value is the one used;
  - `gs_table_only` (4): there is no L0 value and no excited match (e.g. ¹⁸⁰Ta μ = 4.814, probably the isomer's).
    These are not used.
- `;forbidden_by_jp` is added when the moment is impossible for every J in the stated Jπ
  (μ needs J ≥ ½, Q needs J ≥ 1; not judged for limits or ranges). Such values are excluded from
  `properties_long.csv` and logged in `parse_errors.csv`. In the `levels` group this happens
  only 5 times (⁷³Ga gs Q with Jπ 1/2⁻; ¹⁵⁴Tb gs μ with Jπ 0; ¹⁹⁶Ir gs μ with Jπ (0⁻); two excited levels).
- The API gives **no reference for each value**. The tables it cites (Stone, INDC(NDS)-0794/0816/0833) hold
  the references. Q is spectroscopic, in barn; μ is in nuclear magnetons. Signs are as served.

### nubase_level_map.csv

For each NUBASE2020 state with index 1–7, the ENSDF level of the same nuclide closest in energy, with
tolerance max(0.5 keV, 3σ combined, 1e-4·E). `match` values:

- `unique` (1 343): one level inside the tolerance. Only these produce `same_state_as` rows.
- `ambiguous` (225): more than one level inside the tolerance.
- `nearest_only` (99): no level inside the tolerance; the nearest is listed.
- `nubase_energy_estimated_or_missing` (318).
- `no_absolute_ensdf_levels` (114): the ENSDF levels are all on an unknown offset.

When energies tie, the match prefers a level with a half-life. The match uses energy only and does not check Jπ;
`nubase_jp`/`ensdf_jp` are side by side for review.

## Nuclides in LiveChart but not in NUBASE2020

These 29 ground states have ENSDF datasets but no NUBASE2020 entry. Most are bare
placeholders: ENSDF mass-chain stubs, some with an assumed `0+`. A few (⁴n, ¹⁸Mg, ¹⁴⁹Lu, ²⁰⁷Th, ²¹⁴U) carry
half-lives or widths and were probably reported after NUBASE2020. All of their rows in
`properties_long.csv` are `conventional` + `not_in_nubase`. Their levels are still in `levels.csv`.

| card | nuclide | Jπ | half-life (raw) | ENSDF cut-off |
|---|---|---|---|---|
| `nuc-0-4` | 4-n | 0+ | 1.75 MeV 37 | 25-Sept-2023 |
| `nuc-0-6` | 6-n | — | — | 15-March-2017 |
| `nuc-12-6` | 18-Mg | 0+ | 0.12 MeV 10 | 2-Feb-2022 |
| `nuc-35-66` | 101-Br | — | — | 31-JAN-2021 |
| `nuc-36-66` | 102-Kr | 0+ | — | 31-JAN-2021 |
| `nuc-37-68` | 105-Rb | — | — | 31-JAN-2021 |
| `nuc-37-69` | 106-Rb | — | — | 31-JAN-2021 |
| `nuc-38-70` | 108-Sr | 0+ | — | 31-JAN-2021 |
| `nuc-39-71` | 110-Y | — | — | 31-JAN-2021 |
| `nuc-39-72` | 111-Y | — | — | 31-JAN-2021 |
| `nuc-40-74` | 114-Zr | 0+ | — | 31-JAN-2021 |
| `nuc-41-76` | 117-Nb | — | — | 31-JAN-2021 |
| `nuc-71-78` | 149-Lu | (11/2-) | 0.45 us +17-10 | 23-Aug-2022 |
| `nuc-72-79` | 151-Hf | — | — | 3-JAN-2020 |
| `nuc-90-117` | 207-Th | — | 10 ms +46-5 | 31-AUG-2022 |
| `nuc-92-122` | 214-U | 0+ | 0.52 ms +95-21 | 1-May-2021 |
| `nuc-92-152` | 244-U | 0+ | — | 31-Aug-2017 |
| `nuc-92-153` | 245-U | — | — | 14-Feb-2023 |
| `nuc-92-154` | 246-U | 0+ | — | 31-Jul-2022 |
| `nuc-92-155` | 247-U | — | — | 23-Jun-2015 |
| `nuc-92-156` | 248-U | 0+ | — | 30-Jun-2024 |
| `nuc-92-157` | 249-U | — | — | 12-Oct-2023 |
| `nuc-92-158` | 250-U | 0+ | — | 23-Jun-2015 |
| `nuc-92-159` | 251-U | — | — | — (no per-nuclide data) |
| `nuc-92-161` | 253-U | — | — | 23-Jun-2015 |
| `nuc-92-162` | 254-U | 0+ | — | 31-Jan-2019 |
| `nuc-92-163` | 255-U | — | — | 23-Jun-2015 |
| `nuc-98-138` | 236-Cf | — | — | 1-Apr-2022 |
| `nuc-116-178` | 294-Lv | 0+ | — | 31-Jan-2019 |

## Other caveats

- ENSDF systematics markers (`#`) never appear in the API's Jπ or level fields. If the evaluator
  used systematics, the API does not show it (see Labels above for the NUBASE guard on ground states).
- Ground-state Jπ differs from NUBASE2020 for 567 of 2 816 nuclides (`crosscheck_nubase.csv`). Most
  differences are tentative in one source and firm in the other, or come from evaluation dates. All 288 abundances match
  NUBASE2020 exactly.
- `parse_errors.csv`: 357 impossible moments (see moments.csv above), four `?` half-lives, two values with no unit (¹³Be gs `0.43 20`, ¹⁷⁵Tm gs
  `15.2 5`), five asymmetric width uncertainties whose lower side reaches zero width (T½ kept,
  uncertainty dropped), and two uncertainties with no value.
- New flag tokens used here, for adding to schema §3: `not_in_nubase`, `not_observed_nubase2020`,
  `nubase_jp_systematics`, `jp_multiple`, `jp_range`, `jp_lower_limit`, `jp_upper_limit`,
  `jp_bracketed`, `parity_only`, `jp_no_spin`, `includes_ground_state`,
  `levels_with_unknown_offset=n`, `delta_keV=x`.
- The moment audit only catches misplaced values that equal another level's value or break the Jπ rule.
  Spot checks are recommended before quoting a single excited-level moment.
