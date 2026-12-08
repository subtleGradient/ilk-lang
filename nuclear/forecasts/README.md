# Forecast ledger: committed predictions for things not yet measured

This is the only fully unseen test in the project ([gap-loop rules](../gap-loop/README.md),
"deployment"). Each entry is a prediction committed *before* any measurement exists. The commit
timestamp is the proof. When a measurement is published, add it with its source, then score it.
Never edit a prediction; supersede it with a new entry.

| # | Observable | Prediction | Model (pin / hash) | Committed | Status |
|---|---|---|---|---|---|
| 1 | ⁴²Si rms charge radius | 2.72823 fm | gap-loop lap-2 bounded-stress extension (ours) of the anchor-Slater calculator; **this extension failed its holdout** ([lap2-holdout](../gap-loop/lap2-holdout.md)) | `9a84de5`, 2026-12-07 | awaiting measurement |

Sealed rows: the heavy-anchor lockbox predictions (`659d9b2`) are predictions of *measured*
quantities that are being withheld from us; they are not forecasts and are tracked in the
[results](../theory/results/anchor-forecast.md).

To add an entry, a worker commits the prediction file first, then appends a row here citing that
commit.
