---
id: task-lawdd-bias-ratify
level: low
status: pending
blocked_by: ["task-lawdd-bias-law", "task-lawdd-ratify-tool", "task-lawdd-ratify-redteam", "task-lawdd-ratify-tool-v2", "task-lawdd-bias-crosscheck"]
---

# Ratify `bias`'s formal law by procedure

Run [the ratification procedure](../ilk/lean/RATIFY.md) on
[the drafted law](../proto/mayaz.ilk/laws/bias.ilk.lean). That means
independent drafts from different model families, proven equivalent or
settled by anchors, plus every other gate. The drafter's nine added
preconditions, listed in the [2026-12-09 needs-attention
item](blocked-by-user/needs-attention-2026-12-09.md), are exactly the
assumption-only clauses the gates must bear on. Tick that item as
superseded by this task.

Under procedure v2 this also means writing `laws/bias.aarch64.ilk.lean` (`law_aarch64`, from the draft statement in
`ilk/lean/test/MayazBiasAarch64.hook.lean`, and it must say the run returns). See the notes for this task at the end
of [the red-team round](task-lawdd-ratify-redteam.md).

Done when `ilk ratify` records the ratification and the law's status line
says RATIFIED under procedure v1 (or later), or the procedure has produced
a finding that changed the law. Proof work may go ahead against the draft
meanwhile.
