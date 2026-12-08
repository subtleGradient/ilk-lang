# Per-nuclide papers

One paper per nuclide, requested by Binyamin on [#112](https://github.com/lilalittle/asymmetric-tensor/issues/112).
There is a paper for every NUBASE2020 ground state: measured data, plus theory and conventional comparator values
where a committed result has one. All other theory cells are empty.

| File | What |
|---|---|
| [index.md](index.md) | every paper by Z, coverage counts and data-note counts |
| `nuc-Z-N.md` | one paper per ground state |
| [c11.md](c11.md) | the first instance, ¹¹C (Binyamin's pick); same text as [nuc-6-5.md](nuc-6-5.md) |
| [template.md](template.md) | the skeleton, with a short guide per section and the tag rules |
| [make_paper.py](make_paper.py) | writes the papers, the index and the data notes (stdlib only) |
| [theory_wiring.py](theory_wiring.py) | reads committed results and comparator tables, and places each value with its tag and source |
| [theory-fill.md](theory-fill.md) | how many cells are filled, by tag, place and source |
| [notes.json](notes.json) | sourced per-nuclide statements that are in no data file (today only ¹¹C) |
| [fetch_decay_rads.py](fetch_decay_rads.py) | fetches the decay radiation and writes the [manifest](../cards/data/decay_rads_manifest.csv) |
| [data-notes.csv](data-notes.csv) | one row per difference between sources or API defect, per nuclide |
| [spot_check.py](spot_check.py), [spot-check.md](spot-check.md) | papers compared with the raw source files |

Status: drafts. The remaining theory slots wait for Binyamin's runs; the ¹¹C paper waits for his review and for the
M04 Full-K ¹¹B/¹¹C run ([task](../../.tasks/task-nuclear-paper-template-c11.md)).

## Regenerate

From the repo root:

```sh
python3 -I nuclear/papers/fetch_decay_rads.py     # network, ~14 000 requests, about 1 h; skips what is cached
python3 -I nuclear/papers/make_paper.py --all     # papers, index.md, data-notes.csv, theory-fill.md
python3 -I nuclear/papers/spot_check.py > nuclear/papers/spot-check.md
python3 -I nuclear/papers/make_paper.py 6 5 | diff - nuclear/papers/c11.md   # one paper on stdout
```

**The 3,558 generated `nuc-*.md` papers are not committed** (about 87 MB, and they change on every
wiring round). They are gitignored; regenerate them with the commands above. Only the generator,
template, the [`c11.md`](c11.md) reference instance, the index and the small data files are tracked (decided
2026-12-07: no large regenerable output in git; anything large that must be kept goes in git-lfs).

The decay radiation cache (`nuclear/cards/data/raw/decay_rads/`) is gitignored. **Without it the generator
still runs, but §5 reads "not fetched"**, so fetch before regenerating. The manifest records URL, fetch time,
status, size and sha256 of every response. A body of `0` means "valid request, no data".

To add sourced prose for one nuclide (proposed block content, the theory run it waits on, request-specific data
notes), add an entry to [notes.json](notes.json). Everything else comes from the data.

| Data | File (under `nuclear/`) | Gives |
|---|---|---|
| AME2020, NUBASE2020 | `cards/data/measured/nuclides.csv` | masses, B/A, thresholds, Q values, T½, Jπ, decay modes (parents, daughters), radius, abundance |
| ENSDF levels | `cards/data/ensdf/levels.csv.gz` | level scheme, widths, level decay modes, moments, ENSDF T½ |
| ENSDF gammas | `cards/data/ensdf/gammas.csv.gz` | γ cascades, multipolarities, B(λ) |
| decay radiation | `cards/data/raw/decay_rads/` (¹¹C: `cards/data/reference/`) | branches, log ft, β/ν/ε/α/γ/electron/X-ray lines |
| mass models | `cards/data/measured/properties-models.csv.gz` | conventional mass-excess comparators |
| viewer | `cards/viz/catalog.js` | whether an architecture picture exists |

## Theory and comparator cells

- **Committed only.** [theory_wiring.py](theory_wiring.py) reads every result and comparator as committed at `HEAD`
  (`git show`), so commit a result before regenerating. A new result needs a few lines there; nothing is picked up
  automatically.
- **Provenance.** Each value ends with its tag (`computed`, `computed-then-tuned`, `conventional`) and a key `[S#]`.
  §8.2 of the paper gives the calculation, pin, results file and verdict. "Tuned" for M05's typed Σ and 1.12 factors
  is our classification: their origin is not stated.
- **Sealed cards** are the gap-loop lockbox. Predictions are shown and the residual reads `SEALED`. The exception is
  a round-1 source (M05, few-body, odd-spins, α) whose results file already reports that comparison. This also covers
  the §8.1 mass-model differences. The other heavy-anchor nuclei were joined in the forecast's lap-end score and are
  no longer sealed.
- **Heavy-anchor forecast:** all six readings, from the committed predictions (`659d9b2`) and score (`c77891b`).
  `†` marks a value whose numerical gate failed. Contrasts with a lockbox endpoint show `SEALED` as the measured value
  too.
- **Failed models stay visible** (block-bond v1/v2, cluster rotor, α-gas-3b and others). Read the verdict in §8.2
  before using a value. The block-bond rows appear in nearly every paper, so a filled cell is not a sign of support.
- A Woods–Saxon value is a single-particle level, matched to the lowest ENSDF level of that Jπ. A β phase space
  factor is an input to a half-life, not a half-life.

## Reading rules

- A value marked "estimated from systematics" (AME2020 or NUBASE2020 `#`) is not a measurement. §8 leaves it
  out of the measured column.
- Radiation rows are those of the **ground-state parent**. `decay_rads` also returns isomer decays, and parents
  at an unknown energy offset (X) that may or may not be the ground state; both are dropped, and the paper says
  how many rows.
- The γ response can repeat X-ray lines with no levels. They are kept as served and labelled.
- Numbers are printed as served, including long floating-point tails in some LiveChart intensities.
- The β⁻ response repeats the column name `unc_me`; the second one belongs to the endpoint energy.
- Long tables are shortened in three places: §5 lists the 10 most intense electron and X-ray lines of each
  type, §7 gives counts instead of rows above 60 incomplete levels, and §8 stops after 12 excited levels.
- Boundary blocks (α, d, t, h) and their removal energies are references, not a proposed block content.

Not automated: a cited shell-model comparator for levels, T½ and moments (§8), and architecture pictures.
