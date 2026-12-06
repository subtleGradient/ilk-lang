# Opposing counsel: frozen MayaZ interlinear kernel

**Lane.** I'm opposing counsel, running on opus-5.5 (`claude-opus-5-5`) in OpenCode. That is the same model lineage as
the implementer, so we may share blind spots. Weigh what I didn't find with that in mind.

**Target.** `frozen/` (sha256 prefixes): `libmayaz.so` 0f817b70f343136a, `mayaz.ilk` 410a9ce3f16d080b,
`ledger.json` 47def12f0a276a19, `mayaz_ctypes.py` dd9cf34bc27ca9ce. The reference files read were `ilk/ilk.py`
(ca6989fa1eb417e7 at the last run; it was edited by someone else at 19:29 during this session, and the hash checks were
re-run against that version), `ref/spec.py` 061317a7544ef3e1, `golden/items.jsonl` and `golden/weights.f32`. Machine:
Apple M1 (t8103) under Linux 7.3.0-7-1-ARCH, gcc 16.1.1, onnxruntime 1.32.0, numpy 2.5.5. Anything timed ran pinned
with `taskset -c 5`.

**Headline.** On a fresh handle, `ilk_decide` matches onnxruntime on everything I tried, including 17 new items up to
L = 1536, K = 64 and position 511 (max |dlogit| 2.3e-5, no argmax flips). The arena is the problem. `decide` reads padding
columns that the call never writes. After certain earlier calls those columns hold `-inf` mask values. A later decision
then comes back as **all-NaN logits**, and the handle stays poisoned for the calls after it. The text-level
`Model.decide` then reports choice = first key with probability NaN.

The golden check never sees this because it runs the 22 items in file order on one handle, and that order happens to be
clean. The individual t8103 cells also have several out-of-bounds writes and unstated preconditions. `decide` never
reaches them, because it always passes `Lp`, a multiple of 32, for both L and ld.

## Findings

| id | target | input | expected per law | got | severity |
|---|---|---|---|---|---|
| F1 | `decide` (arena; `embed` and `rope_gather` write only `[:, :L]`) | one handle: `synthetic/004` (23 tok, Lp 32), then `synthetic/020` (565 tok, Lp 576) | onnx logits of 020 (fresh handle: max \|d\| 2.9e-6) | `[nan nan nan nan nan nan]`. The stale `-inf` comes from 004's `bg` mask, which sits at arena offset 87541 = `xT[151][565]`, a padding column of 020's xT. Layer 0 has no LN, so k_pad becomes non-finite, the masked score is `-inf + NaN = NaN`, and the column softmax propagates it. **Sticky:** 19 of the next 22 golden items come back NaN on that handle. `Model.decide` returns `{'ops': nan, 'finance': nan, 'legal': nan}` with choice `'ops'` (first key). Over all 462 golden pairs on fresh handles, 3 pairs (Lp 32 → Lp 576) go NaN. On 17 new items run in 3 shuffled orders on one handle, 0, 1 and 2 items went NaN. The golden file order is clean (22/22 finite). | **wrong-result** |
| F2 | `decide` (shared arena) | two Python threads, one handle, items 017 and 018, 60 calls each (ctypes drops the GIL) | onnx logits | 017: 56–58 NaN and 2–4 finite-but-wrong; 018: 58–59 NaN and 1–2 finite-but-wrong (two runs). Separate handles: 0 wrong. One thread alternating on one handle: 0 wrong. | wrong-result (unstated precondition: one call at a time per handle) |
| F3 | `expneg`/t8103, `gelu`/t8103 | n = 0. It is a multiple of 4, so it meets the stated pre. y and x point at the end of a buffer. | nothing written | the do-while loop writes 4 floats past y (expneg 1.18e-38, gelu -0.0) and reads 4 past x. c99: nothing. | **out-of-bounds** |
| F4 | `ln`/t8103 | L = 3, ld = 3. No pre ties ld to L. | `y[:, :3] = ln0(x, g)` | values correct (6e-7), but 5 floats written past the end of y. c99 clean. | out-of-bounds (unstated pre: ld ≥ ceil8(L)) |
| F5 | `softmax`/t8103 | M = 5, L = 4, ld = 4 | softmax0 down each column | 4 floats written past the end of s, max err 0.49. c99: 1.7e-7. | out-of-bounds + wrong-result |
| F6 | `rope`/t8103 | L = 5, ld = 5 | `rope_rows(x, cs, sn, 8)` | 3 floats written past the end of x, max err inf. c99: 2e-7. | out-of-bounds + wrong-result |
| F7 | `geglu`/t8103 | L = 7, ld = 7 | `gelu(gu[:384]) * gu[384:]` | 1 float written past the end of g (and 1 read past gu). c99 clean. | out-of-bounds (unstated pre: ld ≥ ceil4(L)) |
| F8 | `bias`/t8103 | (L, Lp) = (5, 5) and (3, 6) | Lp×Lp masks | masks correct, but 3 (resp. 2) floats written past the end of both bg and bl. It also reads its stack copies of pos/seg past Lp. c99 clean. | out-of-bounds (unstated pre: Lp multiple of 4) |
| F9 | `softmax`/t8103 | M = 0, L = 8, ld = 32 | law undefined (max of an empty axis) | SIGSEGV: `subs x7, x1, #1` wraps and the max loop walks off the end. c99 returns. | crash (unstated pre: M ≥ 1) |
| F10 | `ln`, `softmax`, `rope` (t8103) | L = 1, ld = 64 (and L = 0, ld = 32) | the law defines only `[:, :L]`. softmax and rope take s and x as `io`. | they write or rewrite columns L..ceil8(L)−1: 7 columns at L = 1, 8 columns at L = 0. geglu does the same up to ceil4(L). The checker never looks there, since out/io padding is unchecked. | unstated-precondition (undeclared write footprint) |
| F11 | `ln`/t8103 | x ~ N(0, 1e20) and N(0, 1e30), L = 8 | normalized values of order 1 | every output is ±0. The fp32 sum of squares overflows and 1/sqrt(inf) = 0. N(0, 1e18) is still fine. c99 (double) is correct. | wrong-result |
| F12 | `ln`/t8103 | a constant column (variance 0): x = 0.1 / 3.3 / 1000.1 | exactly 0 | \|y\| up to 4.6e-5 / 1.7e-3 / 0.49, against tol 4e-6. x ~ N(100, 1): excess +3.0e-5. N(1000, 1): +5.1e-4. The fp32 mean is too coarse. c99 is exact. Not reached with these weights: \|mean\|/std ≤ 0.17 at every LN for golden 004, 018 and 020. | wrong-result (cell only) |
| F13 | `gelu`/t8103 | x ≥ 1.71e38 (also 3e38, FLT_MAX) | x | +inf, because `(2 − h)·a` overflows before the ×0.5. c99 is correct. ±inf and −3e38 agree with the law. | wrong-result (edge) |
| F14 | `bias`/t8103 | pos = [2³¹−10, −2³¹+10, −2³¹, 0], seg 0 | `bl` = −inf where \|Δpos\| > 64 | 6 entries are 0: `pos_m − pos_l` wraps in 32 bits. c99 (`labs` on long) is correct. Not reachable through decide, which enforces 0 ≤ pos < 512. | wrong-result (cell only; unstated pre on the pos range) |
| F15 | `geglu`/t8103 | gu ~ N(0, 10), L = 96 | within tol abs 3e-6, rel 3e-6 | 120 of 36,864 out of tol, worst excess +3.2e-6 at gate ≈ −3, up ≈ 32. c99: 0. At N(0, 30) both tiers fail (t8103 314, c99 28). On the model's real taps (golden 018/020, all 8 layers; layer 0 reaches \|gate\| 48, \|up\| 68) both tiers have 0 out of tol. | wrong-result on synthetic input only. Evidence gap: the \ev's N(0, 3) does not cover layer 0's real range. |
| F16 | `gemm` (t8103 and c99) | C aliases P (in place; I 32, J 64, K 32) | Q.T @ P(original) | max err 111 (t8103) and 3.1e4 (c99) | unstated-precondition (only Z0 = C aliasing is supported; C must not alias P or Q) |
| F17 | `softmax`/t8103 | column [0, −inf, −inf, −inf] | [1, 0, 0, 0] | [1, 1.18e-38, 1.18e-38, 1.18e-38]: masked keys get exp(−87.33654) | none. Inside tol 1e-7, but the clamp is labeled only in expneg's \cap, not softmax's. It is also why F1's stale padding reaches real tokens at weight 1e-38 instead of 0. |
| F18 | boundary `Model.logits_raw` | `position_ids` of length 5 for a 71-token row, in an array that ends at a PROT_NONE page | an error | SIGSEGV: it reads 66 int32 past the array. Lengths are never cross-checked (L = len(ids), K = len(opt_start)). With heap arrays the read is silent. A short `opt_end` happened to read garbage that decide refused with −3. | out-of-bounds (read) |
| F19 | boundary `_i32` | int64 arrays: ids − 2³², positions + 2³² | refusal (−2) | silently wrapped to int32, accepted, logits bit-identical to the original row. Float positions (+0.9) are silently truncated. | unstated-precondition |
| F20 | `mayaz_decide_ids` | temperature 0, and −0.5 | refusal | returns 0 in both cases. T = 0 gives all-NaN probs. T = −0.5 gives an inverted distribution. | unstated-precondition |
| F21 | ledger `bud` | the "decide synthetic/020: c99 19871 µs, bound 19790 µs" row | a portable-c99 timing | `ilk_decide__c99` and `ilk_decide` are the same address (0x1ec8), so both rows time the bound driver calling t8103 cells. A real all-c99 rebuild of the frozen .ilk takes **1,476,858 µs** median (3 runs, core 5). The bound build: 19,790 µs. | evidence-gap (mislabeled) |
| F22 | ledger `embed` evidence | "L ∈ {1, 9, 32, 71, 565}" | L = 565 was run | seed 1000 never draws L = 565 in 16 cases (6 of 10 (L, V) combinations) | evidence-gap |
| F23 | ledger `gemm` evidence | K = 1 with Z0 = null: the bit-27 first step and no loop | listed in the domain | never drawn: all 4 K = 1 cases are Z0 `=C`. The seeds cover 24 of 960 combinations. I ran this case: correct (2e-7), columns beyond I untouched. | evidence-gap (result ok) |
| F24 | ledger `gelu` exhaustive stats | "max rel 1 … max 1.68e29 ulp" | — | This comes from the \law. In float64, `1 + erf(x/√2)` rounds to 0 for x ≤ −8.374. At x = −8.37439 the law says −0.0, t8103 says −2.352e-16, and the erfc form gives −2.324e-16. In the tail the law is less accurate than the cell, so the exhaustive run can't certify relative accuracy there. | evidence-gap |
| F25 | `gemm`/t8103, AMX under preemption | 4 processes, then 4 threads, all on core 5, 8 s each, I 576, J 768, K 256 with Z0 | bit-identical repeats | 0 of 29,309 (processes) and 0 of 30,668 (threads) differed. This kernel preserves AMX state. | none |
| F26 | `decide` validation and buffers | ids −1 / 50368; pos 512 / −1; os = L; oe = −1; K 0 / 65; L 0 / 1537; qs > qe; qe = L+1; qs = −1 | refusals | −2 −2 −2 −2 −3 −3 −1 −1 −1 −1 −1 −1 −1, all as expected; canaries intact; inputs unmodified. With every caller buffer flush against a PROT_NONE page (004, 018, 020) there are no faults, so no over-read or over-write. | none |
| F27 | `decide` on rows no renderer makes | shared seg 9; question seg −7; reversed spans; spans at 0; qs = qe = L; all pos 511; decreasing pos | onnx on the same row | all accepted; max \|dz\| ≤ 7.9e-6 | none |
| F28 | `decide` vs onnxruntime on 17 new rendered items | long state (maxpos 511) ×2; K 64 ×3 (described, one-token, long → L 1536); near max_tokens (L 1536 ×2, K 29/30); empty question (qs = qe); "?"; JSON state; unicode (CJK, Arabic, emoji, combining marks, ZWJ, ﷽); K = 1; duplicated options (K 2 and K 5); added-token strings in text; empty state; whitespace state | onnx fp32, tol 1e-4 | fresh handles: max \|dlogit\| **2.34e-5** (k64_short), 0 argmax flips; spec(float64) vs decide ≤ 1.9e-5. Duplicated options tie exactly. On one handle the same items go NaN (F1). | none on fresh handles |
| F29 | ledger vs frozen build | — | — | 21/21 cell hashes match `cell_hash(frozen .ilk)`. The binding matches the .so aliases. A rebuild from the frozen .ilk with the same flags gives identical disassembly for all 32 `ilk_` functions. Every rand \ev line replays to pass with the checker's seeds. Exhaustive counts match (expneg 1,118,743,633 + 8 rand = 1,118,743,641; gelu 2,352,513,026). | none |

Notes:
- F3–F10 can't be reached through `decide`, which always passes `Lp` (a multiple of 32) as both L and ld. They are
  real for any other caller of the exported `ilk_*__t8103` symbols, and the \cap tiers don't exclude them.
- `decide` calls the bound cells through the PLT, so the binding the ledger certifies is settled by the dynamic linker.
  An earlier-loaded `ilk_gemm` (LD_PRELOAD, say) would replace it. This is not a finding; it's where "bound" actually
  takes effect.

## Minimal reproductions

From `proto/counsel/`, with `PY='../.venv-ref/bin/python -I -B'` (`-B` so nothing writes `__pycache__` into `frozen/`):

```sh
# F1: arena poisoning. Prints good logits, then NaN for the same item after one small call
$PY -c "import sys; sys.path.insert(0,'.'); import counsel_common as cc
it={i['id']:i for i in cc.items()}; m=cc.model()
print(m.logits(it['synthetic/020'])); m.logits(it['synthetic/004']); print(m.logits(it['synthetic/020']))"
taskset -c 5 $PY attack_arena.py         # pair sweep, stickiness, Model.decide, golden-order control
$PY attack_arena_mech.py                 # shows the -inf at xT[151][565] before the call

# F2: one handle, two threads
$PY -c "import sys; sys.path.insert(0,'.'); import attack_boundary as a; a.threads()"

# F3: expneg/gelu t8103 at n = 0 write 4 floats past y
$PY -c "import sys,ctypes; sys.path.insert(0,'.'); import counsel_common as cc; from counsel_common import Arr
y,x=Arr((4,),fill=7.0),Arr((4,),fill=-1.0); f=cc.lib().ilk_expneg__t8103; f.restype=None
f(ctypes.c_void_p(y.a.ctypes.data+16),ctypes.c_void_p(x.a.ctypes.data+16),ctypes.c_long(0)); print(y.guards())"

# F3–F17: every cell attack (S5 runs the M = 0 crash in a child process)
taskset -c 5 $PY attack_cells.py                    # or: attack_cells.py ln softmax rope geglu bias gemm unary_n0 gelu_huge
$PY attack_real_taps.py                             # F15 on the model's own gu taps
taskset -c 5 $PY attack_amx.py 4 8                  # F25

# F18–F20, F26–F27: the boundary
taskset -c 5 $PY attack_boundary.py

# F28: 17 new items vs onnxruntime (fresh handles, then one handle in shuffled order)
taskset -c 5 $PY attack_decide.py                   # rows also in attack_decide.out.json

# F21–F24, F29: ledger vs frozen build (rebuilds into counsel/rebuild/, nowhere else)
taskset -c 5 $PY attack_ledger.py                   # sections: H B X R N T
```

## \ev domains I would add

- **decide**
  - Run every ordered pair of golden items on one handle (462 pairs), plus a shuffled run of at least 200 decisions
    mixing Lp from 32 to 1536. Require finite logits within 1e-4 of the fresh-handle result.
  - Add an "arena hostile" line: fill `ws` with NaN and ±inf before every call. A correct `decide` must not depend on
    arena contents, which would catch F1 directly.
  - Use the new rendered set as golden items: L = 1536 (×3), K = 64, position 511, qs = qe, K = 1, duplicated options,
    JSON state, unicode. The current golden set stops at L 565 and Lp 576.
  - State "one call at a time per handle" in \cap, or test two threads on one handle.
- **ln, softmax, rope, geglu, bias**
  - ld ∈ {L, ceil4(L), ceil8(L)} with L ∉ 8ℤ, with canaries at the exact buffer end.
  - Check that out/io columns L..ld−1 are untouched, or declare the ceil8 (ceil4) write footprint in \cap.
  - L = 0. softmax: M ∈ {0, 1}, or state "pre: M ≥ 1".
- **expneg, gelu**: n ∈ {0, 4} with the buffer ending exactly at n. Or change the pre to "n a positive multiple of 4".
- **ln**
  - x ~ N(μ, σ) with μ/σ ∈ {10, 100, 1000}; |x| scale ∈ {1e18, 1e20}; constant columns.
  - The model's real LN inputs from `spec.forward` on golden items.
- **geglu**: gu ~ N(0, 10), plus the real layer-0 taps (|gate| up to 48, |up| up to 68).
- **gelu**
  - x ∈ [1e38, FLT_MAX] and ±inf.
  - Write the law as `0.5·x·erfc(−x/√2)` if relative accuracy in the negative tail is meant to be evidence (F24).
- **bias**: pos ~ ints(−2³¹, 2³¹−1), or a stated pre such as 0 ≤ pos < 2³⁰; Lp ∉ 4ℤ.
- **gemm**
  - K = 1536 with I = J = 1536 (the s·v product at max Lp; I ran it and it is within tol).
  - Z0 as a real −inf/0 mask (passes).
  - K = 1 with Z0 = null, enumerated rather than left to the sampler.
  - A stated pre that C does not alias P or Q.
- **All cells**: where the domain product is small, enumerate it instead of sampling with "rand N": ln 16, rope 5,
  geglu 4, embed 10, softmax 20, pool 36. Then every value a ledger line names is actually run (F22, F23).
- **bud**: label the decide rows by binding ("bound", "all-c99 build") rather than by the driver's tier (F21).

## Side effects

- Everything I wrote is in `proto/counsel/`: the `attack_*.py` scripts, `counsel_common.py`, `attack_decide.out.json`,
  and `rebuild/` (the extracted sources plus `libmayaz.so` and `liballc99.so`, built from the frozen .ilk).
- Before I switched to `-B`, early runs created `frozen/__pycache__/` (I removed it). Imports from `ilk/`, `ref/` and
  `refs/mayaz-src/` may also have refreshed bytecode files in their `__pycache__/` folders. I edited no source, ledger or
  build file outside `counsel/`.
- I did not read `log/`.
