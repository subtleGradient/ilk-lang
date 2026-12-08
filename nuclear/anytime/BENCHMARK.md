# Empirical ground-state charge radii: development benchmark

Use only the curated `dev.csv`. A fold is an integer: **−1 is reserved for
one final dev-only assessment**, and every nonnegative fold is a validation
block in turn. Never use −1 to fit, choose features or hyperparameters, select
a checkpoint, or decide promotion. Reject duplicate coordinates and invalid
folds. No sealed, forecast, challenge or external labels enter this benchmark.

Before opening final outcomes, freeze a deployable model trained on all
nonnegative folds. Use common held-out coordinates for every candidate and
report pooled RMSE and MAE (fm), per-fold errors, and the number of independent
blocks. Compare both the immediate model and a cheap local residual comparator
(same-element neighbors when available, nearby elements otherwise). Promote
only when pooled RMSE strictly improves over both, MAE does not worsen against
either, and RMSE improves on a strict majority of blocks against each. Require
at least two blocks. Otherwise retain the immediate model or comparator under
the same rule against the immediate model alone. Missing or invalid predictions
are failures, never dropped examples. A small development set supports only a
descriptive comparison.

Time model fitting and actual full coordinate-grid inference separately.
Distinguish a model-stage cost curve from cumulative training progress.
All artifacts describe empirical charge radii only, never AMT predictions.
