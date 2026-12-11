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

## Evidence (in progress, 2026-12-11)

**Started 07:42:04 EST at 47,776 generated tokens** (session `ses_d9c09ed9dffe6xGB1ZSrp3KHIE`, which did `colscale` before).

**The six domains are frozen as of this commit.** This lane has not seen the 48 mutants. The records (`ilk bounded`) are written after the
mutant runs, since those rewrite the result files. The real cells pass, on cake under load (30 to 115 on 10 cores):

| cell | inputs (cases) | outputs judged | time |
|---|---:|---:|---:|
| [expneg](../proto/common.ilk/laws/expneg_bounded.c) | 36,637 | 2,156,254,788 | 18 s |
| [gelu](../proto/common.ilk/laws/gelu_bounded.c) | 67,752 | 4,280,987,648 | 44 s |
| [softmax](../proto/common.ilk/laws/softmax_bounded.c) | 36,494 | 1,203,491,352 | 15 s |
| [ln](../proto/mayaz.ilk/laws/ln_bounded.c) | 68,940 | 1,131,395,072 | 16 s |
| [rope](../proto/mayaz.ilk/laws/rope_bounded.c) | 2,040 | 373,340,160 | 3 s |
| [geglu](../proto/mayaz.ilk/laws/geglu_bounded.c) | 22,684 | 4,353,249,792 | 108 s |

- **Reference:** the law in double, checked against NumPy's `\law` to half a float32 ulp. The harness judges against the double, not its rounding.
- **Shared code:** [float_cell.h](../ilk/bounded/float_cell.h) and [float_cell.py](../ilk/bounded/float_cell.py). `bounded.py` is unchanged, so the
  `bias`, `gather` and `colscale` records stay valid. Each harness pins the hash of the shared files.
- **`bias` stays on its own harness.** Moving it would void its record and cost its 513 M cases again, for no new check.
- `ilk check`'s `\ev` for `expneg` and `gelu` includes every float32. Part C of each harness is the same sweep at the same tolerance.

### Planted faults (this lane's own)

18, all as predicted. 14 were caught. **4 slipped past today's tolerance** (`\ev` and bounded) and are caught by the proposed one: `expneg`'s clamp at
-87.6, `gelu` with 0.09678518 for 0.09678418, `softmax`'s clamp at -30.5, `geglu`'s clamp at -40.5.

### Slack

"Used" is the worst error as a share of the tolerance: 0.05 means 20 times too wide. The last column is the worst of the other tiers measured
(c99 and metal on cake; c99, x86_64_v3 and vulkan on tosh), on fewer inputs, by [slack.py](../proto/notes/bounded-all/slack.py). agx isn't measured: it runs only on gold.

| cell | outputs | today | used | proposed | aarch64 uses | worst other tier |
|---|---|---|---:|---|---:|---|
| expneg | x in [-87.33654, 0] | rel 3e-07 | 0.74 | rel 2.5e-07 | 0.88 | 0.34 metal |
| expneg | x < -87.33654 (clamped) | abs 1e-38 + rel 3e-07 | 2.6e-07 | rel 2.5e-07 | 0.88 | 0.88 x86_64_v3 |
| gelu | x >= 0 | abs 1e-20 + rel 1e-05 | 0.045 | abs 2e-38 + rel 5.5e-07 | 0.83 | 0.91 vulkan |
| gelu | x in [-1, 0) | abs 1e-20 + rel 1e-05 | 0.048 | abs 2e-38 + rel 5.5e-07 | 0.87 | 0.86 vulkan |
| gelu | x in [-2, -1) | abs 1e-20 + rel 1e-05 | 0.061 | abs 2e-38 + rel 8e-07 | 0.76 | 0.76 x86_64_v3 |
| gelu | x in [-4, -2) | abs 1e-20 + rel 1e-05 | 0.18 | abs 2e-38 + rel 2e-06 | 0.88 | 0.86 x86_64_v3 |
| gelu | x in [-6, -4) | abs 1e-20 + rel 1e-05 | 0.37 | abs 2e-38 + rel 4.2e-06 | 0.88 | 0.87 x86_64_v3 |
| gelu | x in [-8, -6) | abs 1e-20 + rel 1e-05 | 0.53 | abs 2e-38 + rel 6.5e-06 | 0.89 | 0.86 metal |
| gelu | x in [-10, -8) | abs 1e-20 + rel 1e-05 | 0.47 | abs 2e-38 + rel 9e-06 | 0.79 | 0.79 x86_64_v3 |
| gelu | x < -10 | abs 1e-20 + rel 1e-05 | 5.3e-08 | abs 1e-37 + rel 1.5e-05 | 0.94 | 0.52 metal |
| softmax | s, d in [-16, 0] | abs 1e-07 + rel 3e-06 | 0.048 | rel 1.5e-06 | 0.37 | 0.37 metal |
| softmax | s, d in [-87.33654, -16) | abs 1e-07 + rel 3e-06 | 1.1e-06 | rel 6e-06 | 0.64 | 0.17 vulkan |
| softmax | s, d below the clamp | abs 1e-07 + rel 3e-06 | 2.6e-38 | rel 3e-07 | 0.74 | 0.74 x86_64_v3 |
| softmax | r, parts A and B (ev's words) | abs 1e-07 + rel 3e-06 | 0.75 | rel 3e-06 | 0.78 | 0.86 x86_64_v3 |
| softmax | r, parts C and D | abs 1e-07 + rel 3e-06 | 0.9 | keep |  |  |
| ln | A, B (ev's words), b null | abs 4e-06 + rel 4e-06 | 0.075 | abs 1e-06 + rel 1e-06 | 0.3 | 0.22 metal |
| ln | A, B (ev's words), b given | abs 4e-06 + rel 4e-06 | 0.2 | abs 1e-06 + rel 1e-06 | 0.8 | 0.59 metal |
| ln | B, g up to 10.2 | abs 4e-06 + rel 4e-06 | 0.21 | keep |  |  |
| ln | C, D: b null, \|mean\| <= 2 std | abs 4e-06 + rel 4e-06 | 0.86 | keep |  |  |
| ln | C, D: b given, \|mean\| <= 2 std | abs 4e-06 + rel 4e-06 | 0.9 | keep |  |  |
| ln | C, D: b null, \|mean\| in 2..100 std | abs 4e-06 + rel 4e-06 | 0.87 | keep |  |  |
| ln | C, D: b given, \|mean\| in 2..100 std | abs 4e-06 + rel 4e-06 | 0.88 | keep |  |  |
| ln | C, D: std < 1e-4 | abs 4e-06 + rel 4e-06 | 0.022 | abs 1e-07 + rel 4e-06 | 0.86 | 0.18 metal |
| ln | E: constant column | abs 1e-06 | none | keep |  |  |
| rope | parts A and B (ev's words) | abs 2e-06 + rel 1e-06 | 0.077 | abs 7e-07 | 0.66 | 0.65 c99 |
| rope | part C, \|x\| <= 8 | abs 2e-06 + rel 1e-06 | 0.12 | abs 1.2e-06 | 0.6 | 0.79 c99 |
| rope | part D, quarter turns, any finite x | abs 2e-06 + rel 1e-06 | none | abs 2e-38 | 0 | 0 vulkan |
| geglu | a >= 0 | abs 3e-06 + rel 3e-06 | 0.12 | abs 3e-36 + rel 6e-07 | 0.84 | 0.82 vulkan |
| geglu | a in [-1, 0) | abs 3e-06 + rel 3e-06 | 0.15 | abs 3e-36 + rel 6e-07 | 0.87 | 0.8 vulkan |
| geglu | a in [-2, -1) | abs 3e-06 + rel 3e-06 | 0.19 | abs 3e-36 + rel 8.5e-07 | 0.73 | 0.69 metal |
| geglu | a in [-4, -2) | abs 3e-06 + rel 3e-06 | 0.16 | abs 3e-36 + rel 2.1e-06 | 0.83 | 0.82 metal |
| geglu | a in [-6, -4) | abs 3e-06 + rel 3e-06 | 0.0082 | abs 3e-36 + rel 4.3e-06 | 0.86 | 0.84 metal |
| geglu | a in [-8, -6) | abs 3e-06 + rel 3e-06 | 8.2e-07 | abs 3e-36 + rel 6.6e-06 | 0.87 | 0.85 metal |
| geglu | a in [-10, -8) | abs 3e-06 + rel 3e-06 | 1.1e-12 | abs 3e-36 + rel 9e-06 | 0.79 | 0.77 metal |
| geglu | a < -10 | abs 3e-06 + rel 3e-06 | 2.2e-20 | abs 1.3e-35 + rel 1.5e-05 | 0.94 | 0.92 x86_64_v3 |

### Found in the real cells, and left out of the domains

1. **`softmax`: `r` breaks its law when one key dominates.** The sum is in float32. With one key at 0 and the others near d = -16.6, where exp(d) is half
   an ulp of 1, every addition rounds the same way. `r` is off by (M - 1) 2^-24: past the tolerance from M = 54, and **11 times it at M = 576**, a length
   the model uses. c99, aarch64 and x86_64_v3 all do it; metal and vulkan add in slices and reach 1.3 times. `\ev` never draws such a column.
2. **`ln`: past its tolerance, by 6%, where `b` cancels `y g` near 3** and \|mean\| is close to 100 std. The model's `b` is at most 0.02, so the domain takes \|b\| <= 1.

