---
id: task-lawdd-bias-crosscheck
level: low
status: pending
blocked_by: []
---

# Earn `cross-checked` for `bias`'s law

The first rung above `draft`, and the first real use of `ilk ratify` on a real law. It needs only gates G1 and G3 of
[the ratification procedure](../ilk/lean/RATIFY.md): `anchors.toml`, `scope.toml`, `xcheck.py` and `reach.toml` in
`proto/mayaz.ilk/laws/bias.ratify/`, and a `--@` anchor line on each clause of
[the law](../proto/mayaz.ilk/laws/bias.ilk.lean). It needs no other model family.

Apply what is already known: the [procedure's dry run](task-lawdd-ratify-sop.md) (which preconditions belong in
`pre_aarch64`), and the [red team's](task-lawdd-ratify-redteam.md) finding that the golden items do not pin the padding
clauses, so those rest on NumPy alone. The law is agent-written and the user has never stated intent for it; say so in
the anchors rather than inventing a quote.

Done when `ilk ratify proto/mayaz.ilk --col bias` on tosh reports the law as `cross-checked` with the remaining gates listed,
a deliberate wrong constant in the law is refused, the reach run's real cost is recorded, and anything awkward about
using the procedure is written down for its next version.
