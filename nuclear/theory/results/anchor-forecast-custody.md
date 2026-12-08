# Heavy-anchor lap-end custody

The orchestrator directed a non-lockbox-only lap-end score after the full prediction
commit. This follows the [frozen ordering of prediction and truth](anchor-forecast-prereg.md).
The original [SHA-256 manifest](anchor-forecast-inputs.json), solver, and cuts stand.

Freeze the [non-lockbox scoring adapter](../machines/anchor_forecast_score_nonlockbox.py)
at SHA-256 `5eadf74c165ce7f7d80064c29d9a89a8d32ba8f515d91fba6e80ebb78594d09a` before any
truth join. It uses the frozen scorer's interval propagation, row tests, split attribution,
and comparator summaries. Its first truth filter excludes all IDs returned by the
[frozen lockbox rule](../../gap-loop/README.md). The public AME binding convention constants
come from the [constant register](../../data/README.md); no auxiliary neutron or hydrogen
card is joined. For Ca gain, use AME covariance between the two open Ca endpoints where
available; add the published free-neutron sigma as a conservative bound on its contribution.

The absolute mass, absolute charge-radius, local neutron-addition, and mean neutron-gain
panels retain their full registered denominators. Report available residuals and
same-row comparator diagnostics, but give these panels no pass/fail verdict until the sealed
rows can be joined. The Ca shift, both skin tests, and prediction-only ordering can be judged.
There is no lockbox opening or ledger entry. The score is the single holdout look for this lap.
