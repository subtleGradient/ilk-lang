# Atomic data: ionization energies, ground levels, isotopic compositions, atomic weights

Measured atomic-physics data for the card deck, pulled from NIST and CIAAW on
2026-12-06. Ids, labels, and the long format follow the [card schema](../../schema.md).
## Regenerate

The CSVs here, except `sources.csv`, are git-ignored. `parse.py` rebuilds them byte-identically from the committed cached raw responses (under 1 s); only `fetch.py` needs the network.

```sh
python3 -I scripts/fetch.py all     # network: about 120 requests, 1.5 s apart, generic User-Agent
python3 -I scripts/parse.py         # offline: raw/ -> *.csv
```

`raw/manifest.csv` records the exact URL, UTC retrieval time, byte count, and sha256 of
the response body for every cached file. The per-atom level files are gzipped, and
their sha256 is of the uncompressed body.

## Files

| file | rows | what |
|---|---|---|
| `properties_long.csv` | 24753 | shared long format (`card_id,property,value,unc,unit,label,source_id,note_id,flags,raw`) |
| `sources.csv` | 4 | schema §6 source records |
| `ionization_energies.csv` | 6019 | one row per spectrum, H I … Ds; both eV and cm⁻¹ |
| `isotopic_compositions.csv` | 3352 | every isotope on the NIST page: relative atomic mass and representative isotopic composition |
| `atomic_weights.csv` | 118 | CIAAW standard and abridged atomic weights, plus the NIST page's older value for comparison |
| `neutral_atom_levels.csv` | 456 | lowest levels of each neutral atom from ASD, in cm⁻¹ |
| `parse_errors.csv` | 4 | anything that did not parse cleanly (never guessed) |

The build merges only CSVs with the long-format header, so the wide tables above
are skipped.

## Sources and editions

- **`nist-asd-ie`**: NIST Atomic Spectra Database **v5.12** (Kramida, Ralchenko, Reader
  and NIST ASD Team, 2024, doi:10.18434/T4W30F), ionization-energy form, all spectra
  `H-Ds`. Query URLs are in `raw/manifest.csv`. One URL uses `units=1` for eV and
  the other `units=0` for cm⁻¹. ASD stores IEs in cm⁻¹. The eV values carry the
  CODATA conversion uncertainty, which ASD adds in quadrature (ASD ≥ 5.5). The
  help page is cached as `raw/ie_help.html`.
- **`nist-asd-levels`**: the same ASD v5.12 energy-levels form, one query per neutral
  spectrum (`Fe I`, …), cm⁻¹. ASD does not allow a multi-spectrum levels query.
- **`nist-isotopic-compositions`**: NIST SRD 144 "Atomic Weights and Isotopic
  Compositions" (Coursey, Schwab, Tsai and Dragoset), all elements, `isotype=all`,
  ascii output. Column notes are in `raw/nist_compositions_notes.html`.
- **`ciaaw-saw-2021-2024`**: the CIAAW standard atomic weights table at ciaaw.org.
  It is based on "Standard atomic weights of the elements 2021" (Prohaska et al.,
  Pure Appl. Chem. 94, 573 (2022)), with the 2024 CIAAW revisions for Gd, Lu and Zr.
  The page header says "Standard Atomic Weights 2024". The abridged table is cached
  too.

## Card ids and property keys used

Ids follow [schema.md §1](../../schema.md): `atom-<Z>` (element), `atom-<Z>-<N>`
(neutral atom of nuclide Z,N), `ion-<Z>-q<c>` (element ion with charge +c).

| property | card | unit | from |
|---|---|---|---|
| `ionization_energy[n]` | `atom-Z`, n = 1…Z (n-th ionization = spectrum with charge n−1) | eV | ASD IE |
| `ionization_energy[1]` | `ion-Z-qc`, c ≥ 1 (ionization of this ion). It duplicates `atom-Z:ionization_energy[c+1]`, and the flag `same_value_as=` says so. | eV | ASD IE |
| `electron_configuration`, `ground_term` | `atom-Z` (neutral) and `ion-Z-qc` | text | ASD IE ground config / ground level |
| `isotopic_abundance` | `atom-Z-N` | % | NIST compositions (mole fraction × 100, exact decimal shift) |
| `atomic_weight` | `atom-Z`, single-value elements | u | CIAAW |
| `atomic_weight[interval_lower]`, `atomic_weight[interval_upper]` | `atom-Z`, interval elements | u | CIAAW |
| `atomic_weight[abridged]` | `atom-Z`, all with a value | u | CIAAW abridged (5 digits) |
| `atomic_level_energy[k]` | `atom-Z`, k = 1…5, k = 1 is the ground level (0) | cm-1 | ASD levels |
| `atomic_level_designation[k]` | `atom-Z` | text | "configuration term J=…" |

**For the schema owner, new keys and flags:** `atomic_weight[interval_*]`,
`atomic_weight[abridged]`, `atomic_level_energy[k]` (unit `cm-1`, not yet in §5;
kept native rather than converting), `atomic_level_designation[k]`. Flags:
`theoretical`, `semiempirical`, `unc_unknown`, `asd_ref=…`, `asd_notation`,
`asd_largest_eigenvector_component`, `same_value_as=…`, `ciaaw_notes=…`,
`ciaaw_unc=…`, `range_unc=…`, `nist_notes=…`, `interval_bound`, `abridged_5_digits`.
The `note_id`s used (`nist-asd-ionization-energy`, `nist-asd-ground-level`,
`nist-asd-levels`, `isotopic-composition`, `standard-atomic-weight`) **do not exist
yet in `notes/`**. This worker may write only under `data/atomic/`, so the draft
texts are in [Proposed notes](#proposed-notes) below.

Isotope-specific ion cards (`ion-Z-N-qc`) are not produced. ASD IEs are element-level.
For most light elements they refer to the most abundant isotope, and for H I to ¹H.
ASD does not say which isotope in the IE output.

## Labels and the meaning of brackets (preserved, never dropped)

ASD marks IEs and level energies in three ways. The sources are `raw/ie_help.html`
and, not cached, https://physics.nist.gov/PhysRefData/ASD/Html/levelshelp.html, which
uses the same wording for levels:

| ASD printing | `value_kind` / flag | label here | ASD meaning |
|---|---|---|---|
| `7.9024681` | `measured` | `measured` | from evaluated experimental data |
| `[5.4702]` | `semiempirical` | `conventional` | "interpolation, extrapolation, or other semi-empirical procedure relying on some known experimental values" |
| `(13.598434599702)` | `theoretical` | `conventional` | "ab-initio calculation, or … otherwise not derived from evaluated experimental data" |

The original printing, brackets included, is kept in the `raw` column and in
`asd_bracket` in the wide table. **Caveat:** "theoretical" in ASD includes QED-grade
values for H- and He-like ions, such as H I 13.598434599702(12) eV and Fe XXVI. These
are more accurate than any experiment, yet `conventional` by our labels. Most
high-charge IEs are theoretical (L582, L8672 and similar large calculations). The
counts are in the final report.

ASD's blank uncertainty means "not given". ASD suggests 2.5 to ~25 units in the last
digit. We leave `unc` blank and flag `unc_unknown`, and estimate nothing.

Ground configurations and terms in ASD are the **largest eigenvector component** of a
calculation. They are names, not direct observables, so they are labelled
`conventional` with flag `asd_largest_eigenvector_component`. Term notation is
ASD's own: `5D<4>` means ⁵D₄, `*` means odd parity, and `<…>` holds J. In the ground-shell
column, `[Ar]` etc. are shell shorthands, not semi-empirical markers.

Levels: a level printed `28647.43+x` belongs to a system not connected to the ground
level (unknown offset x). When the parser meets such a level, it logs the row to
`parse_errors.csv` and stops that atom, so `k` always means the k-th level above the
ground in ASD order (B I is the case seen).

## Uncertainties that are not 1σ (kept out of `unc`)

- **CIAAW standard atomic weights**: `value(u)` means that normal materials lie in
  value ± u "with great certitude". u is not a 1σ, so `unc` is blank and u is in
  `ciaaw_unc=`. Interval elements (H, Li, B, C, N, O, Mg, Si, S, Cl, Ar, Br, Tl, Pb)
  have **no single standard value**. They get two bound rows and no midpoint, which we
  do not invent. The abridged table does give one 5-digit value with ±; that is
  `atomic_weight[abridged]`.
- **NIST representative isotopic compositions**: the uncertainty "covers the range of
  probable variations of the materials as well as experimental errors". It is in
  `range_unc=` (in %), and `unc` is blank.
- **Relative atomic masses** in `isotopic_compositions.csv` are value(unc) as NIST prints
  them, and `#` means from systematics (`mass_from_systematics=yes`). They come from
  AME through NIST. H-1 = 1.00782503223(9) matches AME2016/AME2020, but the ascii page
  does not name the AME edition. Its notes page still mentions "the 2003 AME". The
  nuclear layer already has AME2020 masses, so these are **not** emitted to the long
  format.
- CIAAW notes `g`, `m`, `r` (geological/biological anomalies, modified commercial
  material, range in normal material) are kept as `ciaaw_notes=`. NIST notes
  (`a b c d e f g h i m r w`) are kept as `nist_notes=`.

## Known disagreements between sources

The `nist_standard_atomic_weight` column in `atomic_weights.csv` comes from the NIST
compositions page and is **older** than CIAAW 2021/2024. For example, Ar is `39.948(1)` on
NIST and `[39.792, 39.963]` in CIAAW, and Pb is `207.2(1)` against `[206.14, 207.94]`. For
radioactive elements NIST prints the mass number of the longest-lived isotope in brackets,
e.g. `[98]` for Tc, which is not a measured weight. CIAAW is used for the long format.
The NIST column is kept only for comparison.

The NIST compositions page uses historical symbols: `D`, `T` for ²H, ³H and `Uus`
for Z = 117. The parser keys by Z and A, so the symbols do not matter. `symbol`
stays as printed.

## Proposed notes

- **nist-asd-ionization-energy**: the minimum energy to remove one electron from the
  ground state of the atom/ion, to the ground state of the next ion. It is evaluated
  by NIST from spectral series limits, from photoionization and other experiments, or
  computed (bracket/paren conventions above). Unit eV, converted by ASD from stored cm⁻¹.
- **nist-asd-ground-level**: configuration and term of the largest eigenvector
  component of the ground level, ASD notation.
- **nist-asd-levels**: the lowest energy levels of the neutral atom relative to the
  ground level, in cm⁻¹ (1 cm⁻¹ = 1.239 841 984… × 10⁻⁴ eV, exact in SI 2019).
- **isotopic-composition**: IUPAC representative isotopic composition (mole fraction)
  of commonly encountered terrestrial material, not a universal constant.
- **standard-atomic-weight**: CIAAW standard atomic weight, the mean relative atomic
  mass of the element in normal terrestrial materials. It is an interval or value(u),
  and u is not a 1σ.

## Coverage (2026-12-06 pull)

- **Ionization energies**: 6019 spectra, Z = 1…110, all ionization stages for Z ≤ 103.
  ASD's value kinds are 311 measured, 919 semi-empirical `[ ]`, and 4617 theoretical `( )`.
  172 spectra have no IE in ASD, only the ground state (Rf–Ds). 14 values have no uncertainty
  (`unc_unknown`). For Z ≥ 104 ASD omits some stages. Mt and Ds start at Mt V and Ds V,
  so `atom-109` and `atom-110` have no neutral-atom data. Neutral atoms are 98 measured,
  7 semi-empirical (Pr, Pa, Fm, Md, Sg, Bh, Hs) and 3 theoretical (H, Rf, Db).
- **Isotopic compositions**: 3352 isotope rows (Z = 1…118). 288 isotopes in 84 elements
  have a representative composition, and these become `isotopic_abundance` rows.
- **Atomic weights**: 118 elements. 70 single values, 14 intervals, 34 without a
  standard atomic weight (CIAAW "—").
- **Neutral-atom levels**: 108 atoms (H…Hs), up to 5 levels each, 456 levels in all
  (451 measured, 5 semi-empirical). ASD has only the ground level for Pa and for U…Hs,
  so those atoms have a ground designation and no excited level. Stopped early:
  B I (`+x` level system at level 3), Ce I (unexplained suffix `o` on level 4, not
  documented on the levels help page), Pr I and Tb I (a level with blank energy).
  See `parse_errors.csv`.
- The long table has 24753 rows on 6309 cards. "ion" cards include every charge state in
  ASD, H-like included (`ion-26-q25` = Fe XXVI). There are no bare-nucleus ion cards,
  because ASD has no IE to attach to them.

## Not done

- ASD spectral lines (too large; skipped as instructed).
- Levels of ions.
- Isotope shifts and hyperfine data.
