---
id: task-lawdd-ratify-redteam-xfamily
level: low
status: pending
blocked_by: ["task-lawdd-ratify-redteam", "task-needs-attention-2026-12-11"]
---

# Red-team the ratification procedure again, from another model family

Round 1 ([task-lawdd-ratify-redteam](task-lawdd-ratify-redteam.md)) was run by Claude Fable, the same family as the
procedure's author, under a waiver recorded in [RATIFY-LOG.md](../ilk/lean/RATIFY-LOG.md) (v2). An agent from a
family that is not `anthropic` in [ratify.toml](../ilk/lean/ratify.toml) repeats the task against
[RATIFY.md](../ilk/lean/RATIFY.md) v2 or later: try to get a **wrong** law ratified, report concrete attacks with
the gate each defeats, and propose the smallest amendments. Start from round 1's attack list and look for what it
missed, above all errors Claude models would share. The procedure's owner applies or rejects each, logs the round,
and removes the waiver note.

Done when the attack list and dispositions are in Evidence, and RATIFY-LOG has the round with no family waiver.

Also take the friction list in [task-lawdd-bias-crosscheck](task-lawdd-bias-crosscheck.md)'s Evidence (13 items, from the first
use on a real law). Two matter most: adding a tier's `law_<T>` takes `cross-checked` away from the hardware-neutral law, and
G5 can pass without ever mutating `sees` and `near`, the actual mask rules. Fixing the first loosens a check, so it needs
the `trusted_base` route in RATIFY.md, not a quiet edit.
