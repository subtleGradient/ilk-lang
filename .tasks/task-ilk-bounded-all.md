---
id: task-ilk-bounded-all
level: low
status: pending
blocked_by: ["task-ilk-check-registers-and-empty-sizes"]
---

# Bring every AArch64 listing cell to the new bar: bounded run plus blind mutants

[Retro 3](../proto/notes/lawdd-retro-3.md) makes this the default instead of a proof. `bias`, `gather` and `colscale` have a bounded run. Do the
other six: `ln`, `rope`, `geglu`, `softmax`, `expneg`, `gelu`.

- Use [ilk/bounded](../ilk/bounded/): guard pages, registers, stack, every small shape, edge values. Move `bias` onto it too.
- These cells round, so compare with their law at its stated tolerance, against a reference computed in higher precision.
- Eight blind mutants each, written and sealed the way `colscale`'s were, by another model family when one is available. Include
  small numeric ones (a wrong coefficient digit, a dropped term), where a tolerance could hide the fault.
- A mutant that slips is the finding. Widen the tests, and say whether only a proof could have caught it.

Done when each cell is `bounded` on cake, its mutant table is in Evidence, and every slip has an answer.
