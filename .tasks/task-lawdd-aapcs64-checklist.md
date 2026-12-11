---
id: task-lawdd-aapcs64-checklist
level: low
status: pending
blocked_by: []
---

# Write the AAPCS64 checklist, and have another model family review it

[The ratification procedure](../ilk/lean/RATIFY.md) cites a standard only through a shared checklist,
`ilk/lean/anchors/<std>.toml` (format: the `ilk/ratify.py` docstring, "checklists"). `ilk ratify` makes one mandatory
for every tier that has a `laws/<col>.<T>.ilk.lean`. None exists, so since `law_aarch64` landed, G1 refuses
[`bias`'s law](../proto/mayaz.ilk/laws/bias.ilk.lean) and it is `draft`, though the same law earned `cross-checked` without
that file ([evidence](task-lawdd-bias-crosscheck.md)).

Write `ilk/lean/anchors/aapcs64.toml` with `tiers = ["aarch64"]`: numbered verbatim sentences from a pinned revision of
Arm's AAPCS64. Cover at least: argument registers and their widths, callee-saved x19–x29, SP and the low halves of
v8–v15, the link register, SP alignment at a call, memory below SP, and FPCR (the red team's finding). Include Apple's
rule for x18 as its own source. Then an agent whose family is not the author's reviews it and fills in `[review]`.
A review by the author's own family is `same-family`, which does not pass G1.

Then cite it where `anchors.toml` in `proto/mayaz.ilk/laws/bias.ratify/` now assumes the standard (`aapcs64`, `a64-stack`,
`a64-call`), and re-run `ilk ratify proto/mayaz.ilk --col bias` on tosh.

Done when G1 passes for bias with `law_aarch64` in place and the law is `cross-checked` again.
