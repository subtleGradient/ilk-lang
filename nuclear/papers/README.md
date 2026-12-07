# Per-nuclide papers

One paper per nuclide, requested by Binyamin on [#112](https://github.com/lilalittle/asymmetric-tensor/issues/112).

| File | What |
|---|---|
| [template.md](template.md) | the skeleton, with a short guide per section and the tag rules |
| [c11.md](c11.md) | first instance: ¹¹C, measured data only, theory slots empty (Binyamin's pick) |
| [make_paper.py](make_paper.py) | writes the measured half of a paper from the card data files (stdlib only) |

Status: draft, waiting for Binyamin's review and for his M04 Full-K ¹¹B/¹¹C run to fill the theory slots
([task](../../.tasks/task-nuclear-paper-template-c11.md)).

## Generate a paper for another nuclide

1. Fetch the decay radiation (skip for stable nuclides). Save each response as-is:

   ```sh
   for t in bp bm a g e x; do
     curl -sS -o nuclear/cards/data/reference/iaea-decay_rads-<A><el>-$t.csv \
       "https://nds.iaea.org/relnsd/v1/data?fields=decay_rads&nuclides=<A><el>&rad_types=$t"
   done
   ```

   A body of `0` means "valid request, no data"; the script reports those types as "none listed". Each CSV
   carries the ENSDF cut-off, authors and `Extraction_date`.
2. Add the nuclide's prose to `NOTES` in [make_paper.py](make_paper.py): proposed block content, its source,
   the boundary blocks `(Z, N, label)`, the theory run it waits on, and any request-specific data notes.
   Everything else comes from the data.
3. Run from the repo root: `python3 -I nuclear/papers/make_paper.py Z N > nuclear/papers/<a><el>.md`.

The script reads, relative to `nuclear/`:

| Data | File | Gives |
|---|---|---|
| AME2020, NUBASE2020 | `cards/data/measured/nuclides.csv` | masses, B/A, thresholds, Q values, T½, Jπ, decay modes (parent scan), radius, abundance |
| ENSDF levels | `cards/data/ensdf/levels.csv.gz` | level scheme, widths, level decay modes, moments, ENSDF T½ |
| ENSDF gammas | `cards/data/ensdf/gammas.csv.gz` | γ cascades, multipolarities, B(λ) |
| decay radiation | `cards/data/reference/iaea-decay_rads-<A><el>-<type>.csv` | branches, log ft, β/ν/ε/γ energies and intensities |
| mass models | `cards/data/measured/properties-models.csv.gz` | conventional mass-excess comparators |
| viewer | `cards/viz/catalog.js` | whether an architecture picture exists |

Check that [c11.md](c11.md) is current: `python3 -I nuclear/papers/make_paper.py 6 5 | diff - nuclear/papers/c11.md`.

Not automated yet: a cited shell-model comparator for levels, T½ and moments (§8), and the theory columns,
which come only from Binyamin's runs.
