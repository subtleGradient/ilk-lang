# Regenerable files leave git (2026-12-08)

Decision (the user, 2026-12-08): every trivially regenerable file comes out of git history. This record lists what was verified. The history rewrite is a separate step.

**Test applied.** An in-repo script writes the file, offline, from inputs that stay committed, in under 10 minutes, byte-identically or as a documented deterministic equivalent. Network fetches, long compute receipts, preregistrations, scored results, hand-written files and files that a freeze or forecast hashes stay. In doubt, the file stays.

**How it was checked.** Clean detached worktree at `cc2c25a`, outputs deleted, generators run, `git` blob hashes compared. All 19 files were then rebuilt on `tosh` (x86_64 Linux, Python 3.14.10) and matched the x86_64 Linux build here byte for byte. `build.py` also gave identical output under two different `PYTHONHASHSEED` values. **Not checked on macOS/arm64.** The `.gz` bytes depend on the zlib build; their decompressed content is the equivalent there.

**Size** is the sum over all versions in `origin/master..lane/nuclear`, compressed on disk (uncompressed in brackets). Total: about **43 MB** of the 116 MB.

## Remove

### Tables written by [`cards/build/build.py`](../cards/build/build.py) (about 30 s; 90 s on `tosh` including the other generators)

All under `nuclear/cards/data/measured/`.

| file | in history | compared with the committed copy | readers |
|---|---|---|---|
| `properties.csv` | 17.5 MB (151 MB) | superset: 187,230 → 231,260 rows, none lost or changed | [`gap-loop/ledger.py`](../gap-loop/ledger.py), [`cards/samples/theory_sections.py`](../cards/samples/theory_sections.py) |
| `properties-models.csv.gz` | 16.2 MB (15.7 MB) | identical | [`papers/make_paper.py`](../papers/make_paper.py) |
| `comparison-models.csv.gz` | 5.2 MB (5.0 MB) | identical | `gap-loop/ledger.py` |
| `coverage.csv` | 0.97 MB (9.7 MB) | newer: more cards, 1,389 old rows gain entries | none |
| `comparison.csv` | 0.37 MB (3.1 MB) | superset: 11,543 → 20,216 rows | `gap-loop/ledger.py` |
| `comparison-blind.csv` | 0.31 MB (3.1 MB) | superset: 11,653 → 12,328 rows | none |
| `aliases.csv` | 0.05 MB (0.5 MB) | identical | none |
| `all-sources.csv` | 0.03 MB | superset: 130 → 171 rows | people (cited by the [measured README](../cards/data/measured/README.md)) |
| `apples-summary.csv` | 0.01 MB | newer: 247 → 271 rows, 116 old rows re-counted | people |
| `coverage-summary.csv` | 0.01 MB | newer: counts changed | people |

"Superset" and "newer" mean the committed copy was **stale**: producers were added after it was last built. The new output is what the committed inputs give. The old snapshots will not survive the rewrite.

### Atomic tables, [`cards/data/atomic/scripts/parse.py`](../cards/data/atomic/scripts/parse.py) (0.3 s, all identical)

Inputs are the committed `cards/data/atomic/raw/`. All under `nuclear/cards/data/atomic/`.

| file | in history | readers |
|---|---|---|
| `properties_long.csv` | 0.39 MB (3.5 MB) | `build.py` |
| `ionization_energies.csv` | 0.16 MB (0.66 MB) | people |
| `isotopic_compositions.csv` | 0.09 MB (0.22 MB) | people |
| `atomic_weights.csv`, `neutral_atom_levels.csv`, `parse_errors.csv` | 0.02 MB | people |

`sources.csv` stays: it is the provenance record.

### Others (identical)

| file | in history | generator, time | readers |
|---|---|---|---|
| `nuclear/cards/data/derived/block-bond-geometry.json` | 1.3 MB (4.9 MB) | [`theory/machines/block_bond.py`](../theory/machines/block_bond.py), 11 s | `build.py` |
| `nuclear/atlas/coverage.csv` | 0.03 MB (0.25 MB) | [`atlas/join.py`](../atlas/join.py), 0.1 s | [`atlas/plot_coverage.py`](../atlas/plot_coverage.py) |
| `nuclear/atlas/coverage.svg` | 0.05 MB (0.58 MB) | `atlas/plot_coverage.py`, 0.1 s | people |

## How readers get the files

`tools/ilk-remote` does not sync ignored files, so readers rebuild on demand:

- [`cards/build/ensure.py`](../cards/build/ensure.py) rebuilds a file that is missing or older than an input. `ledger.py`, `theory_sections.py` and `make_paper.py` call it.
- `build.py` rebuilds the atomic tables, the geometry file and the `data/models/` CSVs before merging.
- `plot_coverage.py` runs `join.py` first.
- `ensure.py` passes `--on-demand`, so a reader never rewrites a tracked file.

## Kept, and why

| files | reason |
|---|---|
| `measured/ame-nubase-radii.csv`, `nuclides.csv`, `sources.csv` | need the downloaded, ignored `cards/build/raw/`; the first is also hashed by `anchor-forecast-inputs.json` |
| `cards/data/ensdf/` (including `levels.csv.gz`, `gammas.csv.gz`, `properties_long.csv`) | `parse.py` reads the ignored, network-fetched `raw/` |
| `derived/block-bond-v2-*.json`, `theory/results/block-bond-v2-residuals.csv` | the scorer needs the ignored 24 MB optimiser cache `block-bond-v2-work/` |
| `derived/block-bond-{binding,fit-binding,radius}.json`, `theory/results/block-bond-residuals.csv` | **reproduce byte-identically** (11 s), but they are the scored output of a preregistered run, and the v2 scorer reads the residuals as its v1 baseline. About 1 MB; could go if the user wants |
| `cards/data/comparators/` | `liquid_drop.py`, `woods_saxon.py` and `alpha_decay.py` reproduce byte-identically with NumPy, but these are scored controls (`alpha_decay.csv` is hashed by a prereg). `beta_decay.py` downloads. `liquid_drop.csv` is 0.33 MB and could go if the user wants |
| `cards/viz/catalog.js` | reproduces byte-identically (0.1 s), but needs NumPy and the viewer opens from `file://` on a fresh clone. 0.1 MB |
| `cards/dossiers/` (896 files), `cards/samples/` | hand-written text and draw logs; `theory_sections.py` rewrites only one section |
| `atlas/ground-states.csv`, `atlas/*/results/`, `charge-radii/coverage.csv` | downloads, or hashed by a receipt or freeze |
| `anytime/` (including `amt_chart.csv`), `theory/results/`, `cases/` runs | compute receipts and scored results |
| `cards/data/post2020/`, `models/raw/`, `atomic/raw/`, `decay_rads_manifest.csv` | fetched, curated or scored |
| `repos/`, `proto/ledger.json`, `cards/viz/renders/`, `cards/viz/vendor/` | vendored, checker evidence, or not rebuilt by a script here |

Only files over about 200 KB, directories with many files, and the other outputs of the same generators were examined. Small generated files elsewhere (for example `atlas/reference-overlap.csv`) were left.

## Seen on the way, not changed

- A plain `build.py` run changes the tracked `nuclides.csv` (9 rows are stale), and `post2020/scripts/score.py` changes four tracked score tables. Both were already so.
- `theory_sections.py` needs `ensdf/levels.csv`, which is ignored: `gunzip -k` the committed `.gz` first. Already so.
