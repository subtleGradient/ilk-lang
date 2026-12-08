# Development charge radii

[`dev.csv`](dev.csv) contains 647 experimental ground-state rms charge radii from 76 isotopic chains. `Z` is proton number, `N` neutron number, and `r_fm` is the published evaluated rms charge radius in femtometres. The source is the repository’s [frozen Angeli & Marinova table](../atlas/charge-radii/README.md), [ADNDT 99 (2013), 69–95](https://doi.org/10.1016/j.adt.2011.12.006). These are evaluations, some based on relative measurements. The CSV preserves the published central-value decimal strings; preliminary-only entries, missing values, proxies, and theory predictions do not enter it.

| Fold | Use | Rows | Chains |
|---:|---|---:|---:|
| −1 | Integration lead’s single final assessment | 101 | 13 |
| 0 | Inner CV | 119 | 9 |
| 1 | Inner CV | 111 | 15 |
| 2 | Inner CV | 118 | 16 |
| 3 | Inner CV | 144 | 15 |
| 4 | Inner CV | 54 | 8 |

For each CV pass, validate on one nonnegative fold and fit on the other four. A chain’s fold is `int(sha256("anytime-chain-v1:" + decimal_Z).hexdigest()[:8], 16) % 6 - 1`. Counts differ because whole elements move together. Fold −1 is blind **within this benchmark**: exclude it from tuning, diagnostics and model choice, then score the frozen model once under the [benchmark protocol](BENCHMARK.md). The CSV is public; separation is procedural. Prior chart-wide work saw development radii, so this is not a historically unseen measurement test.

## Reproduce

From the repository root, run `python3 nuclear/anytime/data.py` (standard library, offline). It writes the CSV beside [the script](data.py) and prints fold counts only. Expected CSV SHA-256: `a9b3ffed97512c455064cbcd7ffd86c56742aa99f5b4bae3b6fe99d47e185b90`.

1. Start from the 1,471 published `fit_ids` in the [heavy-anchor control manifest](../theory/results/anchor-forecast-ld-fit.json): ground-state, measured-mass development cards with `Z,N >= 8`. Only their IDs establish eligibility; their mass values, fit coefficients, and residuals are not inputs.
2. Recheck the [frozen card split](../gap-loop/holdout.py) and subtract the [lockbox memberships](../gap-loop/lockbox.py), derived from mass coverage metadata and post-2020 IDs. Subtract the twelve heavy-anchor forecast endpoints, all identities in the [upstream observations](../atlas/upstream/observations.csv), the eight [lap-2 endpoints](../gap-loop/lap2-prereg.md), the five [exposed alpha parents](../theory/results/alpha-chartwide-prereg.md), and the pending [⁴²Si forecast](../forecasts/README.md). These exclusions apply to the entire card. The source table, allowlist manifest, and forecast registry are checksum-pinned: a changed edition or pending forecast requires a custody review.
3. For each line of the frozen radius table, parse the ID prefix and discard ineligible lines before parsing the measurement fields. For surviving IDs retain only a nonblank published `radius_val`. Assign the fold from `Z` alone. No split or inclusion decision depends on a residual.

## Custody incidents

- 2026-12-08 (scale-sensitivity worker): two fold −1 rows of `dev.csv` were displayed in a worker's
  terminal output. They were not used for fitting or tuning. Fold −1 had already been consumed by the
  one-time final assessment (`180f33b`, before the exposure), so that score stands. Treat fold −1 as
  **spent**: any future assessment needs a newly reserved fold.
- 2026-12-08 (AMT chart worker): a `head -3 dev.csv` showed the header and the first two rows, both fold −1
  (Z = 8). Nothing was used; fold −1 was already spent. `amt_chart.py compare` skips fold −1 rows unread.
- 2026-12-08 (chart-coverage worker): a second `head dev.csv` showed the same two fold −1 rows (both
  oxygen). Fold −1 was already spent; nothing was used. **Lesson:** `head` of the file shows reserved
  rows because they sort first. Any future reserved fold goes in a separate file, never in `dev.csv`.
- The 52 lockbox cells in `amt_chart.csv` (`f1a218b`) carry model values only, flagged and never compared.
  Committing them before any lockbox opening makes them frozen predictions, which is allowed.
