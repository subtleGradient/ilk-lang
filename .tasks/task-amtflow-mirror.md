---
id: task-amtflow-mirror
level: low
status: done
blocked_by: ["task-amtflow-handoff"]
---

# Locate the first mirror discrepancy before buying another verdict run

Follow the [campaign ruling](task-amtflow-campaign.md). On tosh/cake take the stored N192 t = 0 pair (or regenerate that frame), reflect the same field with correct polar/axial signs and periodic cell origin, then compare field, interpolation, seed placement, tracing, ordering and reduction in turn. Report `Gc` and `dmin` against a translated and a reflected control; distinguish this miss from A31 round-off. Test one clean control independent of the offending pair.

Done when a small receipt identifies the first asymmetric operation or a bounded unresolved error, lists which streams permit retracking, and gives a go/no-go for fresh-seed validation. Preserve the [original verdicts](../proto/amtflow/report/night-2026-12-11/verdicts.md); any new inference needs a prospective protocol.

## Evidence (2026-12-12)

[Receipt](../proto/amtflow/diagnose/receipts/mirror-t0.md). Cause: the tracker's Gc (median over 16 stations from the line's first point) and dmin (nearest of 480 points) depend on where the traced line starts, which is not covariant under reflection (translation: 1e-14). Fixed in `cores.py` as an opt-in tracker v2 (loop runs unchanged); [mirror test](../proto/amtflow/diagnose/test_mirror.py) passes; stored `u_trk` can be re-tracked at 0.25 τ0. Go for fresh seeds under a new prereg; frozen verdicts unchanged.
