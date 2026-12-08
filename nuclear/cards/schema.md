# Card schema: ids, properties, file formats

Status: v1.2, 2026-12-06 (kinds/fruit, sureness, models). This file is the contract for everything under `nuclear/cards/data/`.
The [cards README](README.md) says why the cards exist; this file says how the data is shaped.

**The data is the deliverable:** the CSV and JSON tables, with explicit columns, units, 1σ uncertainties, source ids and labels. The `site/` directory is a minimal viewer generated from them and is not committed (see §9).

## 1. Card ids

```
card_id := kind "-" body        kind := "nuc" | "atom" | "ion" | "anti" | "exotic"
```

| Pattern | Meaning | Example |
|---|---|---|
| `nuc-<Z>-<N>` | nuclide ground state (Z protons, N neutrons; decimal, no padding) | `nuc-6-6` = ¹²C, `nuc-0-1` = free neutron, `nuc-1-0` = ¹H / proton |
| `nuc-<Z>-<N>-m<i>` | NUBASE2020 non-ground state with state index `i` = 1…7 | `nuc-73-107-m1` = ¹⁸⁰ᵐTa |
| `nuc-<Z>-<N>-ias<k>` | NUBASE2020 isobaric analog state (NUBASE index 8 → `ias1`, 9 → `ias2`) | `nuc-6-6-ias1` = ¹²C 15.1 MeV, T=1 |
| `nuc-<Z>-<N>-L<k>` | ENSDF adopted level number `k` (k ≥ 1, ENSDF order; the ground state is `nuc-Z-N` itself) | `nuc-6-6-L2` = Hoyle state |
| `atom-<Z>` | element (natural isotopic mix): atomic weight, ionization energies, ground level | `atom-26` = iron |
| `atom-<Z>-<N>` | neutral atom whose nucleus is `nuc-<Z>-<N>` | `atom-1-0` = ¹H atom |
| `ion-<Z>-q<c>` | ion of the element with net charge `c`, isotope unspecified (`q1` singly ionized, `qm1` anion) | `ion-26-q25` = Fe XXVI |
| `ion-<Z>-<N>-q<c>` | ion of nuclide (Z,N) | `ion-2-2-q1` = ⁴He⁺ |
| `anti-<name>` | antimatter | `anti-hydrogen`, `anti-proton`, `anti-nuc-1-2` (antitriton: 1 antiproton, 2 antineutrons) |
| `exotic-<name>` | exotic atoms, hypernuclei, leptonic atoms, molecules of note | `exotic-muonic-hydrogen`, `exotic-positronium`, `exotic-hypertriton` |

Excited states of atoms and ions take a suffix after the ground id:

- `-e<k>`: the k-th level in NIST ASD order; k = 1 is the ground level, so `-e1` is never used as an id.
- `-ryd<n>`: a Rydberg state with principal quantum number n, e.g. `atom-1-0-ryd53`.

Rules:

- Element symbols never appear in ids, only Z and N, so ids do not depend on naming conventions.
  Everything is lowercase except the `L` of ENSDF level ids.
- `<name>` is lowercase ASCII `[a-z0-9-]+`, using the most common English name. When a nucleus is meant, embed its nuc id: `exotic-muonic-nuc-2-2` = muonic ⁴He.
- **About `-m<i>`.** NUBASE2020's format note assigns state indices like this: 1, 2 are isomers; 3, 4 are "levels"; 5 is a resonance; 8, 9 are IAS. It adds that 3–6 *can also indicate isomers* when a nuclide has more than two. Because NUBASE does not separate these cleanly, `-m<i>` means only "the NUBASE row with state index i". The row's letter (`m n p q r x`) is kept in `nubase_letter`. `m1` is "first" only in NUBASE's own ordering, which can itself be uncertain (flags `order_uncertain`, `order_reversed`).
- **`-m<i>` and `-L<k>` may name the same physical state.** The ENSDF data links them with the property `same_state_as`, whose value is the other id (flag `delta_keV=` records the energy difference).
- A card exists if any of these exists: a row in `data/measured/properties.csv`, a key in a `data/derived/*.json`, or a dossier `dossiers/<card_id>.md`.

## 2. Labels and kinds

Each row has a coarse **`label`**, written by the producer, and a fine **`kind`**, computed by the build. Kinds exist so that measured values, evaluator systematics, semi-empirical values, quoted calculations, conventional models, Binyamin-derived values and fitted values never look alike, in the data or in any chart. Every displayed value is prefixed with its fruit. Charts give each kind its own mark shape, and never put two kinds on one colour scale (see [notes/provenance.md](notes/provenance.md)).

| fruit | `kind` | chart mark | rule (first match wins, `build.py:kind_of`) |
|---|---|---|---|
| 🍏 | `binyamin-derived` | hollow square | `source_id` starts `derived:` and the label is `derived`, with no fit flag |
| 🍍 | `fitted` | cross | `label = fitted`, **or** flag `exp_in_fit_base`/`in_fit`/`fitted` on a `derived:` or `model:` row |
| 🍎 | `conventional-model` | ring | `source_id` starts `model:` (the `model` column shows the name) |
| 🍌 | `measured` | filled square | `label = measured` without flag `estimated` |
| 🥝 | `systematics` | filled diamond | `label = measured` + `estimated` (should not occur), or `label = conventional` with flags `estimated`, `jp_systematics`, `systematics`, `nubase_jp_systematics`, `not_in_nubase` or `not_observed_nubase2020` |
| 🍋 | `semi-empirical` | filled triangle | `label = conventional` + flag `semiempirical` (ASD `[ ]`) |
| 🍊 | `theory-calc` | filled circle | `label = conventional` + flag `theoretical` (ASD `( )`) or `asd_largest_eigenvector_component` |
| ❓ | `unclassified` | dot | nothing matched. The build prints a warning; this is a mapping bug to fix. |

A Binyamin machine that uses measured values only to set its *uncertainty* keeps 🍏, but its calibration-set cards get the flag `unc_calibrated_on_card` and a warning. The build reads that set from the JSON `audit` block (§7).

The producer labels are those of the [cards README](README.md#labels-on-every-value):

| label | meaning |
|---|---|
| `measured` | Published evaluation of experimental data or a direct experiment, with source, edition and 1σ. AME/NUBASE values *without* `#` count as measured, even when the evaluation combines many experiments or rests on reaction Q-value chains rather than a direct mass measurement. |
| `conventional` | Standard-physics estimate, not experimental. Examples: AME/NUBASE `#` values (systematics), NIST ASD `[ ]` semi-empirical and `( )` theoretical values, ASD's largest-eigenvector level names. The `note_id` says which. |
| `derived` | Output of a property machine of the theory that did not use this card's measured value of the same property. |
| `fitted` | Like derived, but the calculation used that measured value. |

A missing value is a **gap**. Gaps are never written as rows; the coverage matrix shows them.

Classifications we compute from measured fields, such as `stability_class` and `existence`, carry the label `measured` and a flag `derived_from=<property>`. They are bookkeeping, not theory.

## 3. Long format: `card_id,property,value,unc,unit,label,source_id,note_id,flags[,raw]`

Every producer of card data writes this format, one file per producer, under its own directory:

| producer file | writer |
|---|---|
| `data/measured/ame-nubase-radii.csv` | `build/measured.py` (AME2020, NUBASE2020, charge radii) |
| `data/ensdf/*.csv` | ENSDF worker |
| `data/atomic/*.csv` | atomic-data worker |
| `data/derived/*.json` | property machines (JSON shape in §7, flattened by the build) |

| `data/post2020/properties_long.csv` | post-2020 worker: measurements published after the AME2020/NUBASE2020 cut-off, all 🍌 with flag `post_ame2020`, paper in `ref`/`ref_url`/`ref_year` |
| `data/models/*.csv` | models worker (published conventional model tables; regenerated from `data/models/raw/` by `data/models/scripts/build.py`, which `build.py` runs when the CSVs are missing) |

`build/build.py` merges every CSV in those directories whose header starts with the 9 columns below (the directory list is `LONG_DIRS`). CSVs in those directories with a different header are ignored. There are two outputs:

- the master table **`data/measured/properties.csv`**, with everything except models;
- **`data/measured/properties-models.csv.gz`**, with the model rows (about 0.9 M, kept apart for size).

Both have these output columns:

`card_id,property,value,unc,unit,label,source_id,note_id,flags,raw,kind,fruit,model,warning,ref,ref_url,ref_year,discovery_year,rel_unc,sureness,origin`

| added column | content |
|---|---|
| `kind`, `fruit` | §2 |
| `model` | model or machine name (`source_id` without `model:` / `derived:`) |
| `warning` | human-readable caution. Rows that get one: `*-HFB-meanfield` tables (not the published mass models); `odd_entry_provenance_unverified`; `+RBF` local corrections trained on measured masses; `unc_calibrated_on_card`. |
| `ref` | reference key. Producers may supply a `ref` column or a flag `nsr=<key>`. ASD `asd_ref=` becomes `ASD-bib:<id>`. |
| `ref_url` | `https://www.nndc.bnl.gov/nsr/nsrlink.jsp?<key>` when `ref` is an NSR keynumber (e.g. `2018Ka15`) |
| `ref_year` | producer `ref_year` column, or the year of an NSR key |
| `discovery_year` | NUBASE discovery year of that card (state-specific for isomers) |
| `rel_unc`, `sureness` | §4b |
| `origin` | file the row came from |

**References for NUBASE/AME rows are blank on purpose.** The NUBASE2020 ASCII files (`nubase_1…4.mas20.txt`, all checked 2026-12-06) carry no NSR keys. The key columns of the printed Table I are not in the machine-readable release. `ensdf_year` (year of the ENSDF file NUBASE consulted) is a property, not a reference year.

Both are git-ignored, like every other table `build.py` writes (§8). Rebuild them offline with §9.

CSV rules:

- UTF-8, comma-separated, RFC 4180 quoting, `\n` line ends.
- The header row is exactly the column names below.
- Extra trailing columns are allowed. The merger keeps `raw` and drops the rest.

| column | required | content |
|---|---|---|
| `card_id` | yes | an id per §1 |
| `property` | yes | a key from §4, optionally qualified as `name[qualifier]`. The qualifier is free text without `,`, `]` or newline, e.g. `branch[B-]`, `ionization_energy[3]`, `atomic_level_energy[2]` |
| `value` | yes | Decimal string as printed by the source; converted only to normalise units, e.g. `1.42006167e24`. Text for categorical properties. Never blank: no value means no row. Unknown branching intensity is the text `?` with a flag. |
| `unc` | no | 1σ standard uncertainty, in the same unit, as a decimal string. Blank means none given, or an uncertainty that is not 1σ (put that in `flags`). Asymmetric: the larger side here, and `unc_plus=…;unc_minus=…` in flags. A limit has no unc and gets a flag. |
| `unit` | yes | from §5; `1` for dimensionless, blank only for text values |
| `label` | yes | `measured`, `conventional`, `derived` or `fitted` |
| `source_id` | yes | a key in a `sources.csv` (§6) |
| `note_id` | no | stem of a file in `notes/` that explains how this kind of value is obtained |
| `flags` | no | `;`-separated tokens, each `key` or `key=value`, with no `;` inside values. Vocabulary below. |
| `raw` | optional | the source's original field or fields, verbatim |

**Duplicates.** A row may carry `same_value_as=<card_id>:<property>` when it repeats a value stored elsewhere. Example: `ion-26-q1:ionization_energy[1]` repeats `atom-26:ionization_energy[2]`. If the target row exists with the same value, unc and unit, the merger stores the value once, under the target, and writes the duplicate to `data/measured/aliases.csv` (`card_id,property,same_as_card,same_as_property,origin`). Coverage, comparisons and card pages still count the value for the alias card; card pages mark it `alias_of=`.

Flag vocabulary. Add tokens freely and document them here.

| flag | meaning |
|---|---|
| `estimated` | source marked the value `#` (systematics); the row label must be `conventional` |
| `lower_limit`, `upper_limit`, `approx` | source printed `>`, `<`, `~` |
| `unc_plus=x`, `unc_minus=y` | asymmetric uncertainty, in `unit` |
| `unc_as_printed` | NUBASE decay or abundance uncertainty printed with a decimal point, taken as absolute instead of ENSDF last-digit style |
| `raw_unit=…` | original unit before normalisation (NUBASE half-lives) |
| `tentative` | parenthesised assignment, e.g. `(3/2-)` |
| `jp_direct` | NUBASE `*`: spin directly measured |
| `jp_systematics` | NUBASE `#`: J^π from systematics or theory (always with `estimated`) |
| `jp_keyword=high\|low\|am\|spmix\|fsmix` | NUBASE J^π keywords |
| `fragmented` | NUBASE `frg` in the J^π field (IAS); meaning not defined in the NUBASE2020 text read |
| `order_uncertain`, `order_reversed` | NUBASE `*` and `&` on ground/isomer ordering |
| `origin=MD\|RQ\|AD\|BD\|p\|2p\|IT\|Nm` | NUBASE origin of an isomer's excitation energy |
| `existence_code=EU\|RN` | NUBASE: existence under discussion, or reported non-existent |
| `allowed_not_observed` | NUBASE `A ?`: decay mode energetically allowed but not observed (value `?`) |
| `observed_intensity_unknown` | NUBASE `A=?`: mode observed, intensity unknown (value `?`) |
| `bracket=…` | NUBASE bracket note on a branch, e.g. `bracket=gs=0,m=100` |
| `sign_flipped=q_beta_minus:<card>` | value is minus a tabulated quantity of another card: Q_EC(Z,A) = −Q_β−(Z−1,A) |
| `preliminary` | the radius table's preliminary column |
| `derived_from=<property>` | our classification computed from another measured property |
| `same_value_as=<card>:<property>`, `alias_of=…` | duplicate bookkeeping (see above) |
| `delta_keV=…` | ENSDF↔NUBASE energy difference on `same_state_as` |
| ENSDF worker: `includes_ground_state`, `jp_multiple`, `jp_bracketed`, `jp_lower_limit`, `jp_no_spin`, `jp_range`, `parity_only`, `levels_with_unknown_offset` | see `data/ensdf/` |
| atomic worker: `theoretical`, `semiempirical`, `unc_unknown`, `asd_ref=…`, `asd_notation`, `asd_largest_eigenvector_component`, `ciaaw_notes=…`, `ciaaw_unc=…`, `range_unc=…`, `nist_notes=…`, `interval_bound`, `abridged_5_digits` | see [data/atomic/README.md](data/atomic/README.md) |

## 3b. Post-2020 measurements (policy)

- AME2020/NUBASE2020 (and the radii table, ENSDF, ASD) remain the **primary** 🍌 row and the **default comparison target**. `build.py:best_obs` never picks a row flagged `post_ame2020`. Post-2020 rows are extra 🍌 rows on the same card, marked **post-2020** next to the primary row on card pages. They never replace it.
- `nuclides.csv` gains `newest_<p>`, `_unc`, `_unit`, `_source`, `_ref` and `_year` for `mass_excess`, `charge_radius` and `half_life`. The value is the most recent post-2020 measurement (by `ref_year`, excluding `superseded`/`gs_isomer_mixture`), or else the evaluation (year 2020, or 2013 for radii).
- `coverage.csv` gains `post2020_measured` (properties with a post-2020 row) and `ame2020_estimate_now_measured` (properties whose primary value was 🥝 `#` and that now have a post-2020 🍌). `coverage-summary.csv` counts both.
- **Blind mode** (`comparison-blind.csv`, `apples-summary.csv` with `mode = blind_post2020`): every apple is scored against one post-2020 measurement per card and property.
  - The measurement is the `blind_scoring_pick` row, else the one with the smallest uncertainty.
  - Rows flagged `likely_in_ame2020`, `superseded`, `gs_isomer_mixture` or `isomer_misassigned` are excluded.
  - The AME2020/NUBASE/radii value itself is scored as a baseline (`theory_source` = its source id).
  - Mass excesses are also converted to B/A in the AME convention, (Z·Δ(¹H) + N·Δ(n) − Δ)/A, with flag `converted_from=mass_excess`, so B/A machines are scored too.
  - Subsets: `blind`; `blind_clean` (also without `gs_reassigned`, `derived_via_alpha_decay`, `derived_via_q2p`); `was_estimate_in_ame2020` (AME2020 had only `#`).
  - Sign convention throughout: diff = observed − theory.

## 4. Property keys

Canonical units are in §5.

**From AME2020 / NUBASE2020 / radii** (`build/measured.py`):

| key | meaning | unit | cards |
|---|---|---|---|
| `mass_excess` | atomic mass excess Δ = (M − A·u)c² (AME for ground states, NUBASE for other states) | keV | all NUBASE rows |
| `mass_excess_status`, `excitation_energy_status` | NUBASE text instead of a number (`non-exist`) | text | |
| `atomic_mass` | neutral atomic mass | micro-u | gs |
| `binding_energy_per_nucleon` | AME B/A from atomic masses (electron binding not removed; see [binding-energy](notes/binding-energy.md)) | keV | gs, A ≥ 2 |
| `s_n`, `s_p` | one-nucleon separation energies (AME rct2) | keV | gs |
| `s_2n`, `s_2p` | two-nucleon separation energies (AME rct1) | keV | gs |
| `q_alpha`, `q_2beta_minus`, `q_ec_p`, `q_beta_minus_n` | AME rct1 Q-values | keV | gs |
| `q_4beta_minus`, `q_d_alpha`, `q_p_alpha`, `q_n_alpha` | AME rct2 Q-values | keV | gs |
| `q_beta_minus` | Q_β− (mass_1) | keV | gs |
| `q_ec` | Q_EC = −Q_β−(Z−1,A) (mass_1) | keV | gs |
| `excitation_energy` | energy above the ground state | keV | non-gs |
| `half_life` | half-life in seconds (the NUBASE text is in `raw`) | s | |
| `half_life_limit` | limit printed in NUBASE's uncertainty field | s | |
| `half_life_bound_stable` | lower bound for a state NUBASE lists as `stbl` | s | |
| `stability` | `stable` (NUBASE `stbl`) or `particle_unstable` (`p-unst`) | text | |
| `stability_class` | coarse class for maps (§7) | text | all NUBASE rows |
| `decay_modes` | the NUBASE decay field, verbatim | text | |
| `branch[<mode>]` | branching ratio of a mode (NUBASE symbols: `B-`, `B+`, `EC`, `A`, `IT`, `SF`, `p`, `2p`, `n`, `B-n`, `B+p`, `24Ne`, …), or `?` | % | |
| `natural_abundance` | NUBASE `IS=` | % | |
| `spin_parity` | J^π text; the `*` and `#` markers are moved into flags | text | |
| `isospin` | NUBASE `T=` | 1 | |
| `discovery_year`, `ensdf_year` | NUBASE | year | |
| `existence` | `observed` or `estimated_only` (§7) | text | gs |
| `nubase_letter`, `nubase_existence_code` | NUBASE bookkeeping | text | |
| `charge_radius` | rms nuclear charge radius (Angeli & Marinova 2013) | fm | gs |
| `charge_radius_preliminary` | that table's preliminary column, kept separate | fm | gs |
| `charge_ms_radius` | signed mean-square charge radius | fm2 | `nuc-0-1` only |

**From the ENSDF worker** (`data/ensdf/`): `spin_parity`, `magnetic_moment` (mu_N), `quadrupole_moment` (b), `natural_abundance`, `same_state_as`, `ensdf_level_count`, `ensdf_max_level_energy` (keV). Reserved for that worker: `level_energy[L<k>]`, `level_jp[L<k>]`, `level_half_life[L<k>]`, `level_width[L<k>]`, `gamma_energy[L<i>->L<j>]`, `gamma_intensity[...]`.

**From the atomic worker** (`data/atomic/`):

| key | cards | unit |
|---|---|---|
| `ionization_energy[n]` | `atom-Z` (n-th ionization) | eV |
| `ionization_energy[1]` | `ion-Z-qc` (alias of `atom-Z:ionization_energy[c+1]`) | eV |
| `electron_configuration`, `ground_term`, `isoelectronic_sequence` | `atom-Z`, `ion-Z-qc` | text |
| `atomic_weight` | `atom-Z` | u |
| `atomic_weight[interval_lower]`, `atomic_weight[interval_upper]`, `atomic_weight[abridged]` | `atom-Z` | u |
| `atomic_level_energy[k]`, `atomic_level_designation[k]` (k = 1 is the ground level) | `atom-Z` | cm-1 / text |
| `isotopic_abundance` | `atom-Z-N` | % |

**From the models worker** (`data/models/`, all 🍎/🍍, ground states only; conventions in [data/models/README.md](data/models/README.md)). Shared keys are `mass_excess`, `binding_energy_per_nucleon` (AME convention, electron binding included), `s_n`, `s_p`, `s_2n`, `s_2p`, `q_alpha`, `q_beta_minus`, `charge_radius` and `spin_parity`. New keys:

| key | unit | meaning |
|---|---|---|
| `nuclear_binding_energy` | keV | DFT *nuclear* binding energy, verbatim (no electron term) |
| `deformation_beta2`, `_beta3`, `_beta4`, `_beta6`, `_beta30`, `_beta32` | 1 | model shape parameters; **not interchangeable across models** |
| `deformation_epsilon2`, `_epsilon3`, `_epsilon4`, `_epsilon6` | 1 | FRDM Nilsson parameters |
| `deformation_gamma` | deg | BSkG3 triaxiality |
| `shell_correction`, `shell_plus_pairing_correction`, `microscopic_energy`, `deformation_energy` | keV | model energy terms |
| `charge_radius_r4` | fm | ⟨r_c⁴⟩^¼ (BSkG3) |
| `rms_point_proton_radius`, `rms_point_neutron_radius`, `neutron_skin` | fm | point-nucleon radii, r_n − r_p |
| `partial_half_life[<mode>]` | s | partial (not total) half-life, modes `B-`, `B+/EC`, `A` |
| `beta_delayed_neutron_probability[PJn]` | % | exactly J neutrons emitted after β⁻ |
| `beta_delayed_neutron_mean_energy` | keV | |
| `beta_delayed_neutron_multiplicity` | 1 | |
| `pairing_gap_p[LN]`, `pairing_gap_n[LN]` | keV | Lipkin–Nogami Δ + λ₂ |

Model flags:

| flag | meaning |
|---|---|
| `exp_in_fit_base` | the nuclide's measured mass was in the model's fit set → 🍍 fitted |
| `q_from_ame2012`, `q_from_frdm2012` | which masses fed a model Q value |
| `deformed_assignment`, `spherical_assignment`, `parity_not_good_quantum_number` | FRDM J^π rule |
| `odd_entry_provenance_unverified` | BMEX odd-A/odd-odd entries not tied to a paper (→ `warning`) |

## 4b. `rel_unc` and `sureness`

Both are computed by the build **only from what the source states**. Nothing is inferred about the number of experiments, methods or labs.

`rel_unc` = `unc` / |value|. The one exception is `mass_excess`, which is an offset quantity: there `rel_unc` = `unc` / (A·u·c² + Δ), the relative uncertainty of the whole atomic mass, with u·c² = 931 494.10372 keV (CODATA 2022). `rel_unc` is blank when either number is missing. For other offset quantities near zero (Q-values, separation energies), a large `rel_unc` says the value is small, not that it is poorly measured. Read `unc` itself for those.

`sureness` is the first matching rule:

| grade | rule |
|---|---|
| `unknown` | value is `?` (branch intensity unknown or mode not observed) |
| `limit` | flag `upper_limit`, `lower_limit` or `interval_bound` |
| `systematics` | kind 🥝 |
| `tentative` | flag `tentative` or `jp_bracketed` |
| `stated` | text value without the flags above |
| `no-unc` | number with no stated uncertainty |
| `exact` | stated uncertainty 0 (e.g. ¹²C mass, a definition) |
| `A` | rel_unc ≤ 1e-6 |
| `B` | rel_unc ≤ 1e-4 |
| `C` | rel_unc ≤ 1e-2 |
| `D` | rel_unc ≤ 1e-1 |
| `E` | rel_unc > 1e-1 |

The bands are a reading aid fixed in advance, not a quality judgement on the experiments.

## 5. Units

| quantity | units |
|---|---|
| energy | `keV` (nuclear); `eV` and `cm-1` (atomic) |
| mass | `micro-u`, `u` |
| time | `s` |
| length, area | `fm`, `fm2` |
| moments | `mu_N` (magnetic), `b` (quadrupole) |
| other | `%`, `year`, `1` (dimensionless) |

For comparisons the build converts only within these families: {eV, keV, MeV}, {u, micro-u}, {fm, m} and {s}. `cm-1` is not converted to eV. Values in any other units are compared only when the units match exactly.

## 6. Sources: `sources.csv`

Columns: `source_id,citation,url,edition,retrieved,sha256,notes`. Each producer directory keeps its own `sources.csv`. The build merges them into `data/measured/all-sources.csv`. A `source_id` defined twice with different content stops the build. Derived machines get `derived:<machine>` automatically.

Measured-layer ids:

| source_id | what |
|---|---|
| `ame2020-mass` | AME2020 `mass_1.mas20.txt` (Wang et al., Chin. Phys. C 45, 030003 (2021); Huang et al., 030002) |
| `ame2020-rct1` | AME2020 `rct1.mas20.txt`: S2n, S2p, Qα, Q2β−, Qεp, Qβ−n |
| `ame2020-rct2` | AME2020 `rct2_1.mas20.txt`: Sn, Sp, Q4β−, Q(d,α), Q(p,α), Q(n,α) |
| `nubase2020` | NUBASE2020 `nubase_4.mas20.txt` (Kondev et al., Chin. Phys. C 45, 030001 (2021)) |
| `radii-angeli-marinova-2013` | Angeli & Marinova, ADNDT 99 (2013) 69; IAEA CSV frozen in `atlas/charge-radii/` |

## 7. Derived values, comparisons, classes

**Derived JSON** (`data/derived/<machine>.json`, one property per file):

```json
{
  "machine": "be-geometric",
  "property": "binding_energy_per_nucleon",
  "upstream_rev": "git revision of the theory code/text used",
  "assumptions": ["assumption ids from ../theory/assumptions.md"],
  "label": "derived",
  "values": {
    "nuc-6-6": {"value": 7.70, "unc": 0.01, "unit": "MeV"},
    "nuc-2-2": {"value": 1112.0, "unc": null, "unit": "keV"}
  }
}
```

- `label` is `derived` or `fitted`.
- `value` may be a string for text properties (e.g. spin-parity).
- `property` may carry a qualifier (`branch[A]`).

- Optional per value: `"in_fit": true` when this card's measured value of the property was used to set the value. The row becomes 🍍 fitted.
- Optional `audit` block. If `audit.split` reads `calibration A <= K, …` and `audit.rel_unc_q68` is set, the cards with A ≤ K that are listed in `audit.residuals` had their **uncertainty** calibrated on their own measured value. If `audit.n_calibration` is present, the build checks that count against those cards. Those rows get the flag `unc_calibrated_on_card`, a warning, and a note in comparisons (z is not independent there). Other audit forms are reported, not interpreted.

The build flattens each file into long-format rows with `source_id = derived:<machine>` and flags `upstream_rev=…;assumption=…`.

**Comparisons.** For every theory row (🍏, 🍍, 🍎) of a card, the build pairs the row with the card's best observed value of the same property, preferring 🍌 > 🥝 > 🍋 > 🍊.

- If the card has no observed value, the build falls back to the element-level card (`atom-Z-N` → `atom-Z`, `ion-Z-N-qc` → `ion-Z-qc`). The note then says *observed value is element-level (isotope unspecified)*.
- Each row gives diff = observed − theory, in the observed unit, and z = diff / √(σ_obs² + σ_th²). z is blank when that is 0.
- The `observed_fruit`/`observed_kind` and `theory_fruit`/`theory_kind` columns say exactly what was compared with what.
- Text properties are compared for equality.

Outputs:

- `comparison.csv`: Binyamin machines.
- `comparison-models.csv.gz`: models.
- `apples-summary.csv`: per mode × subset × theory source × property (modes: `vs_ame2020_nubase2020`, `blind_post2020`, §3b), **against 🍌 measured only, never pooled across sources**. Columns: n, rms, median |Δ|, mean Δ, the same split into in-fit (🍍) and out-of-fit, rms z where z exists, text agreement, and warnings.

**`stability_class`** (coarse, for maps): `stable`, `t_ge_1y`, `t_1s_1y`, `t_1ms_1s`, `t_lt_1ms`, `particle_unstable` (NUBASE `p-unst`), `limit_only` (only a bound), `estimated` (only a `#` value), `no_value`.

**`existence`** (ground states):

- `observed`: NUBASE gives a discovery year.
- `estimated_only`: the nuclide is in AME/NUBASE without a discovery year.

Cells absent from the tables have no card and are drawn as unknown. No drip line is drawn, because beyond the measured masses one needs a mass model, i.e. a conventional or derived property.

## 8. Generated data files (`data/measured/`)

Only `ame-nubase-radii.csv`, `nuclides.csv` and `sources.csv` are committed: regenerating them needs the downloaded `build/raw/`. Every other file below is git-ignored and rebuilt by `build.py`.

| file | what |
|---|---|
| `ame-nubase-radii.csv` | measured layer, long format (`build/measured.py`) |
| `nuclides.csv` | wide summary, one row per NUBASE2020 state: ids, Z, N, A, main values, uncertainties and labels |
| `sources.csv` | measured-layer sources (§6) |
| `properties.csv` | **master table**: all producers plus derived (no models), output columns of §3 (`build/build.py`) |
| `properties-models.csv.gz` | model rows, same columns |
| `all-sources.csv` | merged sources of all producers |
| `aliases.csv` | duplicate rows stored once (§3) |
| `coverage.csv` | card × property matrix. A cell lists the kinds present as letters `M` 🍌, `S` 🥝, `E` 🍋, `T` 🍊, `D` 🍏, `F` 🍍, `C` 🍎, joined with `+`; blank means gap. `scope` is `gs`, `state` or `other`. Properties are base names: `branch[B-]` counts as `branch`. |
| `coverage-summary.csv` | per scope and property: cards, the count per kind, measured_and_binyamin, no_measured, no_value_of_any_kind |
| `comparison.csv`, `comparison-models.csv.gz`, `apples-summary.csv` | §7 (default mode `vs_ame2020_nubase2020`) |
| `comparison-blind.csv` | §3b blind mode, with `was_estimate_in_ame2020`, `clean` and `observed_ref` |

## 9. Rebuild

```sh
python3 -B nuclear/cards/build/fetch.py     # once: download the 4 pinned AME/NUBASE files to build/raw/ (git-ignored)
python3 -B nuclear/cards/build/build.py     # measured layer (if raw present) + merge + coverage + site
python3 -B nuclear/cards/build/build.py --no-site
python3 -B nuclear/cards/build/ensure.py    # Regenerate only the git-ignored files, if missing or stale (offline)
```

The build uses only the Python standard library and runs offline once `build/raw/` is filled. Without `build/raw/` it reuses the committed `ame-nubase-radii.csv`.

**Regenerate.** The `data/atomic/` CSVs (not `sources.csv`), `data/derived/block-bond-geometry.json` and the tables of §8 are not committed ([list and checks](../decision-records/regenerable-files-2026-12-08.md)). `build.py` rebuilds the first two when missing. Code that reads a built table calls `ensure.tables()` from [`build/ensure.py`](build/ensure.py) first, because `tools/ilk-remote` does not sync ignored files. `ensure.py` leaves tracked files alone; a plain `build.py` run also refreshes the `newest_*` columns of the committed `nuclides.csv`. The models' CSVs are regenerated from `data/models/raw/` by `data/models/scripts/build.py` when missing (the build runs it). The site (`site/index.html`, `site/card/<id>.html`, `site/notes/`) is generated, about 350 MB with model rows on every card, and git-ignored. It works from `file://`; the chart state is in the URL hash (`index.html#prop=s_n&view=diff&vs=WS4`).
