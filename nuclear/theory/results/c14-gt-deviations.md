# Deviations

The first cake run of [the transition calculator](../machines/c14_gt.py)
computed its raw results in memory, then crashed in `json.dumps` while
encoding `converged`. No receipt was written. The sole restart change was
wrapping the Boolean comparison in Python `bool(...)` so the JSON encoder
accepts it. The comparison and its effect on the stopping condition are
identical. The [pass rules and all other frozen inputs](c14-gt-prereg.md)
remain as committed in `e4efb26`.

| Calculator | SHA-256 of `c14_gt.py` |
|---|---|
| Failed run (reconstructed by reversing that one-line edit) | `fc03e1f7713f3487e0a8ca54995c09dce6815f51e58879fa0acd80a5f45d7d90` |
| Restart | `370795775fa69ac78286dd85632a0ec73bdacceae14666d8548493f83c816aba` |

Diff stat: **1 file changed, 1 insertion(+), 1 deletion(−)**.

**No computed ¹⁴C→¹⁴N matrix element or half-life was printed or seen
before the crash.** The failed job's output contained the traceback and
failed fetch, with no amplitudes, strengths or rates. The half-life scorer
had not run. The separate two-particle control had printed |M| = 2.44949
(√6) before the crash; the published ¹⁴C benchmarks were already recorded
in the preregistration.
