---
id: task-ilk-softmax-sum
level: low
status: done
blocked_by: ["task-ilk-bounded-all"]
---

# `softmax` breaks its law when one key dominates a long column

Found 2026-12-11 by the bounded run's author ([evidence](task-ilk-bounded-all.md)). When every other key is about 16.6 below the top one, each float32 addition
rounds the same way, so the error in the sum grows with M. `r` (one over the sum) leaves its tolerance from M = 54 and reaches 11 times it at
M = 576, a length the model uses. aarch64, c99 and x86_64_v3 all do it; metal and vulkan reach 1.3 times. No `\ev` line draws such a column.

- Find out whether it happens in practice: measure the spread of real softmax inputs in the Mayaz and dllm golden runs, and the effect on the final
  logits. Say plainly if it is harmless there; it is still a broken law.
- Prefer fixing the sum (for example, lane-wise partial sums, pairwise, or compensated) in every CPU tier over weakening the law. Measure the cost
  against `\bud`.
- Add an `\ev` line that draws such columns, and see it fail before the fix.

Changing `softmax` voids its records and the drivers' golden evidence on each platform, gold included, so land it with the other softmax work.

Done when the hostile columns pass at the stated tolerance on every CPU tier, the new `\ev` line guards it, and the speed cost is recorded.

## Evidence (2026-12-11)

**Reached: done on cake and tosh. Not run on gold**, so agx (changed the same way as vulkan) is untested. Scripts and raw figures are in
[proto/notes/softmax-sum](../proto/notes/softmax-sum/).

### 1. Does it happen in practice? Yes, and it was harmless

[practice.py](../proto/notes/softmax-sum/practice.py) runs the golden items with the old cell, then with the same weights added in double. cake:

| golden run | columns | past the old tolerance | worst `r` error | share of the tolerance | bad pattern (1 = full) | largest change to a logit |
|---|---:|---:|---:|---:|---:|---:|
| Mayaz, 22 decisions | 81,920 | 2 | 4.3e-6 | 1.28 (M = 272) | 0.26 | 6.1e-6 |
| dllm, 8 rows | 1,032,192 | 3,363 | 8.9e-6 | 2.88 (M = 1024) | 0.28 | 6.9e-5 |
| dllm, 8 generations | 72,482,816 | 4 | 3.7e-6 | 1.16 (M = 144) | 0.44 | not measured; no token changed |

- No decision, top token or generated token changed. The logit changes are no bigger than each model's own error against its reference (9e-6 and 1.0e-4),
  and that error is the same with either sum.
- "Bad pattern" is the sum's error over (M - 1) 2^-24, for columns of 54 keys or more.
- tosh agrees on Mayaz and the rows (2 and 3,350 columns; 1.30 and 2.88). Its generations weren't run. The GPU tiers' inputs weren't measured.

### 2. The `\ev` line

```
rand 4: M ∈ {576, 4096}; L ∈ {17, 96}; ld = (L + 15) // 16 * 16; s ~ U(-134217766, -134217751.98) · tol abs 0, rel 3e-7
```

Near -2^27 float32 only has multiples of 16. So a few keys sit at the maximum and the others exactly 16 below it, where exp(-16) is just under half an ulp of 2.
No new distribution was added: that would have changed the code of every `rand` check, and voided `bias`, `gather` and their 513 M-case runs.

Before the fix all five tiers of cake and tosh failed this line (then at rel 4e-7) and no other. How far out, as multiples of rel 3e-7, from a NumPy model of both old sums over 20 draws
(`check` stops at a line's first failing case, so it doesn't say):

| M | aarch64, c99, x86_64_v3 | metal, vulkan |
|---:|---:|---:|
| 576 | 100 | 12 |
| 4096 | 700 | 60 |

The comments in the `softmax` sources say "35 times" and "5 times". Those are for rel 4e-7 and milder columns, so they understate it. The files are in the
drivers' unit hash, so correcting the comments would void the golden runs again: do it with the next change to `softmax`.

### 3. The fix

aarch64, c99 and x86_64_v3 add in double. Metal has no double, so metal, vulkan and agx use Kahan's compensated sum. Neither error grows with M, so `\cap` needs no limit on it.

`r`'s worst relative error, in units of 1e-7 ([bench.py](../proto/notes/softmax-sum/bench.py); the same on cake and tosh):

| columns | M | old | double (taken) | Kahan |
|---|---:|---:|---:|---:|
| one key dominates | 576 | 141 | 0.30 | 0.61 |
| one key dominates | 4096 | 790 | 0.30 | 0.61 |
| drawn as `\ev` line 1 | 576 | 18.7 | 0.69 | 0.99 |

The bounded run's worst for aarch64 is 1.14e-7, over 28 million columns of up to 4,096 keys. On the real inputs above it is 1.1e-7, with no column out.

**Cost.** `\bud` sets no time for `softmax`, only the shapes. Lowest times on busy hosts (load 9 on cake's 10 cores, about 20 on tosh's 8), so a few percent is noise:

| | old | double | | Kahan |
|---|---:|---:|---:|---:|
| aarch64, 96 x 96 | 5.75 us | 6.38 us | +11% | +10% |
| aarch64, 576 x 576 | 139 us | 156 us | +12% | +12% |
| x86_64_v3, 96 x 96 | 12.97 us | 13.55 us | +4% | +2% |
| x86_64_v3, 576 x 576 | 337 us | 364 us | +8% | +5% |

- Double was taken because it is twice as accurate for about the same time on aarch64; on x86_64_v3 Kahan is 2 to 6% faster.
- c99 moved between -9% and +9%. The GPU tiers weren't timed.
- A whole Mayaz decision costs 1 to 7% more on cake and 1 to 4% on tosh ([cost.py](../proto/notes/softmax-sum/cost.py)). dllm's steps are within noise.
- `synthetic/004` is over its 1 ms budget on cake with either sum (lowest 1.044 ms old, 1.083 ms now). cake was busy; the budget was set on gold.

The aarch64 cell keeps its `.s`; the new listing was accepted from it. `fcvtl` and `fcvtn` joined the listing table, checked against GNU as and objdump but not against Arm's XML, which isn't here.

### 4. Tolerances

The other five columns' proposals are adopted as written, and every tier on cake and tosh meets them. `softmax`'s are tighter than proposed:

| `softmax` line | was | proposed | adopted | worst tier needs |
|---|---|---|---|---:|
| 1 | abs 1e-7 + rel 3e-6 | unchanged | rel 1.5e-6 | 1.04e-6 |
| 2, spread 12 | none | rel 6e-6 | rel 4.5e-6 | 3.91e-6 |
| 3, U(-2, 0), now also M = 300 | none | rel 6e-7 | rel 3e-7 | 1.29e-7 (vulkan) |
| 4, dominated | none | none | rel 3e-7 | 1.84e-7 (vulkan) |

"Needs" is over 20 extra sets of draws ([margin.py](../proto/notes/softmax-sum/margin.py)). Lines 3 and 4 leave room for agx's divide. `geglu`'s `\cap` now says \|gu\| <= 1e8.

### 5. The blind mutants under plain `ilk check`

**48 of 48 are caught (44 before).** All 48 still apply. [everyday.py](../proto/notes/softmax-sum/everyday.py) makes each mutated listing the cell's only source and runs
`ilk check PKG --col COL`; the six unchanged cells pass. The mutants are no longer blind evidence: the tolerances were set after seeing them.

### 6. Records

- **cake and tosh:** `common`, `mayaz` and `dllm` were checked in full with no failure, the drivers' golden runs included (all 8 dllm generations exact on CPU and GPU).
  The six cells are `bounded` again on cake, at the adopted tolerances. `softmax`'s domain lost its M <= 50 limit and gained part F, long dominated and nearly equal columns.
- [current.py](../proto/notes/softmax-sum/current.py), run on each host with the merged ledger: no record is stale, and no driver's evidence is for another unit.
- **`bias` and `gather` are unaffected:** same cell hash, same check versions, same bounded entry and proof record. Both are still `proved (draft law)`. `colscale` too.

**gold must redo** (its records already earned nothing before this): `ilk check` on `common`, `mayaz` and `dllm`, golden runs included. Watch `softmax/agx` on lines 3 and 4, and `expneg`, `gelu`, `ln`,
`rope` and `geglu` on agx, where the new tolerances have never run. **Every published `bin/` still holds the old `softmax`** until `ilk build` runs on its platform; nothing was rebuilt here.

Found on the way: [`ilk bud` stops at Mayaz's GPU driver](task-ilk-bud-gpu-handle.md).
