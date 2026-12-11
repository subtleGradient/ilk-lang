---
id: task-ilk-bounded-all
level: low
status: in-progress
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

## Sealed mutants (orchestrator, 2026-12-11)

Eight per cell, by Claude Opus 5.5, each written in an empty folder outside the repository from the routine and its contract alone. At least
three of each eight are numeric slips. sha256 of each `mutants.md`:

```
f67aaf2555ad7030b33695301b173dab3d3b32f13ba498e080569b0b92c9912c  expneg/mutants.md
0c1103398961344d21686649e384f841b60364be7a7a6f19834b2cee862fa9e3  geglu/mutants.md
429491d72d3f702016871fbf6b56d8dd37bb609c7e1c0de2fa7ab2eabbeaecf5  gelu/mutants.md
b73a67c2cd4977b56495bf45a6d4ced7920c236daa4c50cbd52c6427726d45d3  ln/mutants.md
39a8aab5a968603bd3eebb7d811cda82338549fb4a051c48a0665ffb3c9db74a  rope/mutants.md
59d2f630d7f92b0c4487937b5c351fba928df11fe67c7e2a23d088fb10873cea  softmax/mutants.md
```

The text is added to the lane only after the bounded domains are committed.
