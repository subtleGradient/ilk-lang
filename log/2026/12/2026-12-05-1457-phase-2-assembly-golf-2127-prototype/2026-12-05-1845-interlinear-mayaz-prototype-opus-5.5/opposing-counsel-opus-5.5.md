Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5/2026-12-05-1845-interlinear-mayaz-prototype-opus-5.5|Interlinear MayaZ-17M prototype]]

# Opposing counsel: what broke, and what each break became

This is the raters' J1 mutation. A separate lane, which did not write the code, attacked a frozen snapshot
(`proto/counsel/frozen/`, with sha256 prefixes in its report) outside the evidence it claimed. It is the **same model
lineage** (opus-5.5) as the implementer and says so itself, so shared blind spots are possible. Its full report and
attack scripts are in [`proto/counsel/report.md`](../../../../../proto/counsel/report.md) and `proto/counsel/attack_*.py`.

## The finding that mattered

**F1: arena poisoning.** It was a wrong result.
- **Symptom:** one handle serving `synthetic/004` (23 tokens) and then `synthetic/020` (565) returned all-NaN logits,
  and the handle stayed poisoned for later calls.
- **Mechanism:** layer 0 reads `xT` with no LayerNorm in front, and `rope` reads `cs`/`sn` across the padded width.
  But `embed` and `rope_gather` wrote only the first L columns. A −∞ left by an earlier call's mask sat in a padding
  key, and `−∞ + NaN` spread through the column softmax.
- **Why the golden set passed:** it ran its 22 items in file order on one handle, and that order happened to be clean.

What changed:
- **The cells and laws.** `embed` now writes zeros to padding columns, and `rope_gather` writes angle 0 there. Both
  laws state it: `xT[:, L:ld] = 0`, `cs[:, L:ld] = 1`, `sn[:, L:ld] = 0`.
- **The evidence.** The driver's `\ev` gained `golden-poisoned` (the arena is set to NaN before every call) and
  `pairs` (all 462 ordered pairs on one handle).
- **The evidence was shown to fail before the fix and pass after it.** On counsel's frozen build, 3 of 462 pairs fail,
  exactly the pairs counsel found; the fixed build has 0 failures.
- **The cage.** The driver's `\cap` now says: "reads no arena value it did not write in the same call", and "one call
  at a time per handle" (F2: two threads on one handle gave wrong results, which is by design but was unstated).

## Everything else, and what was done

| Finding | Was | Now |
|---|---|---|
| F3: `expneg`/`gelu` at n = 0 | a do-while wrote 4 floats past y | `cbz` guard; n = 0 is in `\ev` |
| F4–F8, F10: undeclared write footprints | cells wrote up to ceil8, ceil16 or ceil4 of L | footprints and `ld ≥ …` preconditions declared in `\cap`; `\ev` uses tight strides, so the canaries guard the footprint |
| F9: softmax with M = 0 | SIGSEGV | guard; precondition M ≥ 1 |
| F11: ln with \|x\| ≥ 1e20 | fp32 squares overflowed | precondition \|x\| < 1e18 |
| F12: ln, constant or offset columns | fp32 mean too coarse | corrected two-pass, with the correction kept separate; `\ev` gained N(100, 1) and constant-column lines |
| F13: gelu near FLT_MAX | overflowed to +inf | 0.5·a formed first; the exhaustive domain is now every finite fp32 |
| F14: bias with \|pos\| near 2³¹ | int32 differences wrapped | precondition 0 ≤ pos < 2³⁰ (decide enforces < 512) |
| F15: geglu on the model's real range | A&S erf: absolute 1.5e-7, so relative error was large in the tail | Numerical Recipes erfcc (fractional < 1.2e-7); `\ev` gained N(0, 10) and N(0, 30) |
| F16: gemm with C aliasing P or Q | wrong | precondition stated (only Z0 = C is supported) |
| F17: softmax's masked keys get 1.2e-38 | labeled only in expneg | labeled in softmax's `\cap` |
| F18, F19: boundary lengths, int64 wrap | unchecked | `mayaz_ctypes` refuses mismatched lengths, non-integers and values outside int32 |
| F20: temperature 0 or negative | NaN or inverted output | `mayaz_decide_ids` returns −4 |
| F21: ledger "c99 decide" timing | was the bound build | relabeled "bound build"; a true all-c99 build takes 1.48 s at 565 tokens (counsel's measurement) |
| F22, F23: listed domain values never drawn | sampling gaps | the checker enumerates small domains and cycles every list |
| F24: gelu law loses accuracy in the tail | float64 `1 + erf` rounds to 0 | the law is now `0.5·x·erfc(−x/√2)`; the exhaustive relative figure is reported only where \|want\| exceeds the absolute floor |
| F25–F29 | — | no finding: AMX state survives preemption; boundary refusals, odd rows and the 17 new items all match; ledger hashes and seeds replay |

## What it cost and what it taught

- **Cost.** Relative accuracy in GELU's tail made `geglu` about 50% slower (116 → 180 µs at 23 tokens). Short
  decisions rose from 0.71 to 0.77 ms and the 565-token decision from 16.9 to 18.0 ms. That is fidelity over speed,
  which is the user's stated order.
- **What it taught, about the notation.**
  - F1 was invisible to every cell law, because it lived *between* calls.
  - F4–F10 lived *between* the stated precondition and the footprint the cells actually write.
  - Both point at the same deficiency: the notation states what a cell computes, but not what it owns.
- **What it taught, about the evidence.** The checker passed everything it was given. The bugs were in what it was
  not given. An attacking lane is worth more than more cases of the same kind.
