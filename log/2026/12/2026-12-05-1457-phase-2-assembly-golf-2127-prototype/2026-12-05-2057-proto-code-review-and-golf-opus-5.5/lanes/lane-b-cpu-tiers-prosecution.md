Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/00-manifest-opus-5.5|review manifest]]

# Lane B prosecution: CPU tiers

**Lane.** I'm prosecution lane B, running on opus-5.5 (`claude-opus-5-5`). That's the same lineage as the author, so
my silence counts for less than a different model's would.

**Target.** The frozen snapshot of `proto/` at `3fd3d5b`. I read `mayaz.ilk` (`_prelude`, every `\c99` and `\t8103`
cell, `decide`, `_api`), `build/{c99.c,t8103.s,bind.s,binding.json,libmayaz.so}`, `ilk/ilk.py` (where it judges my
cells), `ref/spec.py`, `counsel/report.md` (F1–F29), `mayaz_ctypes.py` and the ONNX graph dump. All experiments ran on
a copy (`…/scratchpad/lane-b/proto`) against that copy's `libmayaz.so`. The harnesses are in
`/tmp/claude-1000/-home-tom-Work-tries-2026-12-05-assembly-code/2ca0da51-a5e5-45b9-83e7-23c37b44ab4d/scratchpad/lane-b/harness/`.
The minimal reproductions below are inlined, because the scratchpad may be cleared. I made no timing claims.

**Headline.** I found no defect on the path `ilk_decide` actually takes. A sweep of 29 lengths from 1 to 1536, with
K from 1 to 64, matched onnxruntime to at most |Δlogit| 7.9e-6. The results were bit-identical after hostile earlier
calls and with the arena filled with NaN, +inf, −inf, 3e38 or random values. The counsel F1 fix holds. The findings are
of three kinds:
- fixes that were applied to one cell but not to its siblings: zero-extent calls write, and `bias` at Lq = 0 writes
  into the caller's stack frame;
- an unstated bound in a c99 cell that smashes the stack;
- evidence that looks wider than it is: the checker's sampler never runs one of gemm's four block shapes.

There is also one boundary-of-use risk, threads on one handle, that the F2 "fix" only documented.

## 1. Incentive (Hypothesis)

The author's incentive is to make the ledger say PASS and the golden logits agree. Both are measured almost entirely
through `decide`, which always passes `Lp`/`Lq` (multiples of 32/16, ≥ 16). So I expected defects in three places:
- (a) cell behaviour outside the shapes `decide` uses, where the exported `ilk_*` symbols are still callable and the
  `\cap` tiers claim more than the code delivers;
- (b) fixes applied where counsel pointed, but not to the sibling cells with the same pattern;
- (c) `\ev` lines whose listed domains suggest coverage that the checker's sampler doesn't produce.

I also expected AMX/AAPCS64 or arena problems. I attacked those hardest, and they held (see "Checked and found sound").

## 2. Adversarial Attack (Falsification)

### B1 [risky] Zero-extent calls still write; `bias` at Lq = 0 writes into the caller's stack frame (F3/F9/F10 fix incomplete)

**Claim.** Counsel found that `expneg`/`gelu` write at n = 0 (F3) and that `softmax` crashes at M = 0 (F9). The fix
added `cbz` guards to exactly those three cells (`mayaz.ilk:877-878`, `:1045`, `:1071`). Every other t8103 cell has the
same do-while shape and still runs one full step on a zero extent. Their `\cap` lines say otherwise.

`ln` says "writes columns to ceil8(L)" (`:638`), and ceil8(0) = 0. `geglu` says ceil4(L) (`:996`). `colscale` says
ceil16(L) (`:960`). `gemm`'s pre allows "I, J multiples of 16" (`:489`), and 0 is one. `bias`'s pre allows "Lq a
multiple of 4" (`:1176`), and 0 is one.

The `bias` case is the serious one:
- `sub sp, sp, x6` with x6 = ceil16(8·Lq) = 0 allocates nothing (`:1190-1193`).
- The copy loop at `1:` is a do-while (`:1197-1209`), so it stores `pos[0]` (or 0) and then `seg[0]` (or −1) at
  `[sp]`. That word belongs to the **caller's** frame.
- It then writes 4 floats to each of `bg` and `bl`, whose declared shape is [0, ld].

Negative `n` also slips past the `cbz` guards in `expneg`/`gelu` (`subs … b.gt`).

**Evidence.**

[RUN] `harness/cells zero` and `harness/cells bias0`. Each test runs in a forked child, and the out buffers are filled
with a sentinel NaN or random values before the call:

```
gemm I=0 J=32 K=4 (law writes nothing): 1024 floats of C written
gemm I=32 J=0 K=4 (law writes nothing): 1024 floats of C written
colscale R=0 L=16 ld=16: 16 floats of y changed (y has 0 rows)
colscale R=4 L=0 ld=16: 64 floats of y changed
ln L=0 ld=32 (cap: writes columns to ceil8(L) = 0): 2048 floats of y written
geglu L=0 ld=8 (cap: writes columns to ceil4(L) = 0): 1536 floats of g written
rope L=0 ld=8 (io x, law rewrites nothing): 4096 floats of x changed
bias L=0 Lq=0 ld=4: bg 4, bl 4 floats written; caller stack [sp..sp+32) = 5a5a5a5affffffff 5a5a5a5a5a5a5a5a … (canary 5a5a…)
bias L=1 Lq=0: caller stack [sp] = 5a5a5a5a00000003 (pos[0]=7, seg[0]=3 land in the caller's frame)
expneg/gelu t8103 n=-4 -> 4 floats of y written (c99: 0)
```

**Reproduction (bias).** An asm shim puts a 32-byte canary at the caller's `[sp]` and calls the cell:

```asm
call_bias_canary:            // x0..x6 = bias args, x7 = uint64 out[4]
  sub sp, sp, #64 ; stp x29, x30, [sp, #32] ; str x7, [sp, #48]
  movz x9, #0x5a5a ; movk x9, #0x5a5a, lsl #16 ; movk x9, #0x5a5a, lsl #32 ; movk x9, #0x5a5a, lsl #48
  stp x9, x9, [sp] ; stp x9, x9, [sp, #16]
  bl ilk_bias__t8103
  ldr x7, [sp, #48] ; ldp x0, x1, [sp] ; stp x0, x1, [x7] ; ldp x0, x1, [sp, #16] ; stp x0, x1, [x7, #16]
  ldp x29, x30, [sp, #32] ; add sp, sp, #64 ; ret
```

Call it with `call_bias_canary(bg, bl, pos, seg, /*L*/0, /*Lq*/0, /*ld*/4, out)`.

**Reach.** `decide` can't reach any of this, because Lq ≥ 16 and every I, J ≥ 16. But these are exported, bound
symbols of the shipped `.so` (`ilk_bias`, `ilk_gemm`, …), and their own `\cap` tiers describe them as safe at these
arguments. `ilk check` can't see it either: no `\ev` domain includes 0 for these cells, and the canary guards sit only
at whole-buffer ends.

**Suggested fix.** Use one prologue in every t8103 cell: `cbz`/`cmp …; b.le` on each extent, returning before
AMX_SET, before `sub sp` and before any store. Write every pre as "positive multiple of N". Add `0` (and −1 where an
`int` can be negative) to every `\ev` extent list.

### B2 [risky] `ln/c99` has an unstated bound L ≤ MAXL + 8: silent wrong output at 1545, stack smash from 1546

**Claim.** The portable tier keeps its per-column statistics in fixed stack arrays, `double s[MAXL + 8], v[MAXL + 8];`
(`mayaz.ilk:640`), and loops to `L` with no check. The `\cap` (`:638-639`) states no bound on L for c99, only t8103
pres. `ln/c99` is the fallback binding whenever `ln/t8103`'s hash or PASS lapses (`ilk.py` `MACHINE = ["t8103", "c99"]`,
`binding()`).

**Evidence.** [RUN] `harness/lnbig2 L`. Each run is `ilk_ln__c99(y, x, g, NULL, L, L)`, compared with a double
reference:

```
ilk_ln__c99 L=1536: max |err| 1.08e-07
ilk_ln__c99 L=1544: max |err| 5.96e-08
ilk_ln__c99 L=1545: max |err| 1.74 at column 1544      <- returns normally, wrong
L=1546, 1552: the process dumps core;  L=1600: *** stack smashing detected ***: terminated (exit 134);  L=4000: SIGSEGV (exit 139)
```

**Reproduction.** In C: fill `x[256*L]` with U(−1, 3), set `g = 1`, call `ilk_ln__c99(y, x, g, NULL, 1545, 1545)` and
compare column 1544 with a double-precision LayerNorm.

**Reach.** `decide` passes L = Lq ≤ 1536, so the driver is safe under either binding. A direct caller, or a later
MAXL change that forgets this array, is not.

**Suggested fix.** Either state `pre: L ≤ MAXL` in the cell and `return` early when it's violated, or compute the two
statistics per column-block in registers, the way the t8103 cell does, with no L-sized scratch.

### B3 [risky] The gemm evidence covers 30 of 2160 listed combinations and never runs the (I-half, J-half) block (F22/F23 fix incomplete)

**Claim.** After F22/F23, `ilk.py` (`:787-793`) enumerates small domains and "cycles each list in its own shuffled
order" for large ones. For gemm's first `\ev` line (`mayaz.ilk:484`) the lists have lengths I 6, J 6, K 5, lp 2,
lq 2, Z0 3. Case i takes element i mod len from each list. Since 2 and 3 divide 6, i mod 6 fixes I, J, lp, lq **and**
Z0 together, so:
- only 6 (I, J) pairs ever run;
- I always comes with the same lp, and J always with the same lq;
- 30 of 2160 combinations run, counting K.

`GEMM_BLOCK 1, 1` is one of the four macro expansions in the cell (`:557`). It needs I ≡ 16 and J ≡ 16 (mod 32), and
**no checked case runs it**. Nor does any case run "I-half with Z0 = null" or "full/full with a distinct Z0". The second
line is 576 × 768, all full blocks. The decide-level shapes that do run it are the score gemm at Lq ≡ 16 (mod 32) and
the s·v product with K = Lq up to 1536 (the `\ev` stops at K = 384). They get evidence only through `decide`'s golden
logits, at tolerance 1e-4.

Pool's line runs 6 of 36 combinations for the same reason: ld and qs share period 2, and qe and K share period 3.

**Evidence.** [RUN] `harness/ev_plan.py` replays `run_cell`'s plan with the checker's own seeds (1000 + line index):

```
gemm ev line 0: domain size 2160, cases 40, distinct combos run 30
   I-edge half J-edge half Z0 null/rand/=C: 0 cases
   I-edge half J-edge full Z0 null: 0 cases;  I-edge full J-edge full Z0 rand: 0 cases
   (I, lp) pairs seen: [(16, 0), (32, 0), (48, 0), (64, 1), (96, 1), (128, 1)]
   (I, J) pairs seen: [(16, 96), (32, 16), (48, 256), (64, 32), (96, 48), (128, 64)]
pool ev line 0: domain size 36, cases 12, distinct combos run 6
```

**The code itself is correct.** [RUN] `harness/gemm_edges.py` runs every combination: I ∈ {16, 48, 80},
J ∈ {16, 48, 272}, K ∈ {1, 2, 3, 31, 64}, Z0 ∈ {null, rand, =C}, both layouts for P and for Q. That's 540 cases against
the law with canary guards, and it reports `worst excess -1.96e-04, failures []`. Columns I..I+15 of an I-half block
are left untouched. So this is a misleading signal, not a wrong result. The ledger's
`gemm/t8103 pass … rand 40: I ∈ {…}; J ∈ {…}; …` reads as cross-coverage that didn't happen.

**Suggested fix.**
- In `ilk.py`, draw an independent random element per list per case, or use a mixed-radix walk over the product.
- Either way, record in the ledger the set of combinations actually run.
- For gemm, enumerate {full, half}² × {null, distinct, =C} explicitly, and add K = 1536 (the s·v shape).

This overlaps lane A's scope, ilk.py; I file it here because it is my cells' evidence.

### B4 [risky] One handle on two threads still produces finite, wrong logits with status 0 (F2 fix is documentation only)

**Claim.** F2's fix was a `\cap` sentence, "one call at a time per handle … (no locks)" (`mayaz.ilk:1351`), and a
docstring (`mayaz_ctypes.py:81`). Nothing in `ilk_decide` (`:1353-1398`) or in `Model.logits_raw` detects concurrent
use. ctypes drops the GIL, so a threaded server sharing one `Model` gets silent wrong answers. Some are NaN, and some are
finite but wrong, which no downstream check can catch.

**Evidence.** [RUN] `harness/threads.py`: one handle, two threads, golden 017 and 018, 40 calls each:

```
{'synthetic/017': {'ok': 0, 'nan': 28, 'wrong': 12, 'refused': 0},
 'synthetic/018': {'ok': 16, 'nan': 18, 'wrong': 6, 'refused': 0}}
```

**Suggested fix.** Add an `atomic_flag busy` to `mayaz_model`. Set it with test-and-set at the top of `ilk_decide`,
return −5 if it was already set, and clear it on every exit. That's one load and one store per decision, with no lock
and no syscall, so it keeps the "no syscalls, no allocation" cage and turns misuse into a refusal.

### B5 [nit] Nothing checks the output for finiteness; NaN weights load and decide returns NaN logits with status 0

**Claim.** `mayaz_open` validates the **size** of the weights file thoroughly. Truncated, one byte longer, empty and
directory inputs are all refused. It never validates the **values**, and neither `ilk_decide`, `mayaz_decide_ids`
(`:1565-1576`) nor `logits_raw` checks the K output logits. F1's text-level symptom ("choice = first key with
probability NaN") therefore comes back with any upstream fault: bad weights, B4, or a future arena bug. It costs K
`isfinite` tests to refuse instead.

**Evidence.** [RUN] `harness/api_and_nan.py`:

```
mayaz_open(truncated by 4 bytes|1 byte|one extra byte|empty|a directory): NULL (refused)
mayaz_open(all NaN, right size): opened; decide returns 0, logits [nan nan nan]
```

**Suggested fix.** End `decide` with `for o < K: if (!isfinite(z[o])) return -6;`. Optionally, scan the weights once
at open.

### B6 [nit] The c99 `softmax` and `expneg` turn a NaN input into weight 1.2e-38, unlike the law and the t8103 tier

**Claim.** The c99 cells clamp with `fmaxf(x, -87.33654f)` (`mayaz.ilk:872`, `:1044`), and C's `fmaxf` returns the
non-NaN operand. NEON `fmax` (t8103) and the law's `np.maximum` propagate NaN. The c99 softmax also skips NaN in its max
(`s > mx` is false for NaN), so a NaN score turns into a masked-looking weight. Both tiers carry PASS for the same law,
because neither the exhaustive line nor the rand lines feed NaN (`run_exh` filters with `np.isfinite`). Consequence: if
c99 is ever bound for softmax, the golden-poisoned check loses some of its power. It relies on NaN propagating, and a
stale NaN on the key side of a score would be hidden. That is exactly F1's mechanism.

**Evidence.** [RUN] `harness/api_and_nan.py`:

```
ilk_softmax__c99:   column [1, NaN, 0, 0] -> weights [1, 1.1755e-38, 0.368, 0.368], r 0.576
ilk_softmax__t8103: column [1, NaN, 0, 0] -> weights [nan nan nan nan]
ilk_expneg__c99([nan -1 -inf -100])   = [1.1755e-38 0.368 1.1755e-38 1.1755e-38]
ilk_expneg__t8103([nan -1 -inf -100]) = [nan 0.368 1.1755e-38 1.1755e-38];  law: [nan 0.368 1.1755e-38 1.1755e-38]
```

**Suggested fix.** In the c99 cells, use `x != x ? x : fmaxf(...)`, or compute the max with `isnan` propagation. Add a
NaN value to one `\ev` line of `softmax` and `expneg`.

### B7 [nit] The C input cells index with values they never check, and their `\cap` tiers don't say so

`embed/c99` takes `V` but never uses it, and reads `E + ids[l]·256` unchecked (`:1103`). [RUN] `harness/cells embed`
with V = 4 and ids = [4] returns normally after reading one row past `E`. `rope_gather` indexes `tc[pos[l]·32]` with no
range (`:1157`), and `pool` indexes `hT` with `os`, `oe`, `qs`, `qe` unchecked (`:1296-1299`). `decide` validates all of
these (`:1354-1356`; F26 confirmed). The cells' `\cap` tiers say only "leaf · reads …", so the preconditions live in a
different column from the code that relies on them.

**Fix.** Add `pre: 0 ≤ ids < V` (and similar) to each `\cap`, or `if` guards in the cells, which are cheap in c99.

### B8 [nit] The committed `build/bind.s` contradicts the shipped binding

`build/bind.s` is tracked in git (`git ls-files`; last touched in `8dac1e2`, the same commit as `libmayaz.so`). It
binds **every** column to `__c99` and lacks `colscale`, `expneg` and `gelu`. `ilk.py` at HEAD no longer writes this
file: `write_build` appends the binding to `t8103.s`. The real binding (`binding.json`, the tail of `t8103.s`, and
`nm -D libmayaz.so`, where `ilk_gemm == ilk_gemm__t8103` at 0x8e40) is t8103 for nine columns. Anyone auditing "what
is bound" from `bind.s` gets the wrong answer. Delete it, or have `write_build` remove stale outputs. This overlaps
lanes A and D.

## 3. Simplicity (Stability)

- **One guard idiom would close B1 everywhere.** The cells hand-roll do-while loops and three got a `cbz` patch. A
  shared prelude macro, `ENTRY_GUARD xN, …` that returns on any non-positive extent, would make the zero-extent rule
  structural rather than per-cell memory. `bias` also allocates on the stack in a leaf. A fixed `MAXL`-sized scratch
  in the arena, or computing seg/pos padding inline (`l < L ? seg[l] : -1` costs one compare per 4 lanes), would
  remove the only `sp` arithmetic outside the prologues, and with it the B1 stack write.
- **The footprint claims are prose.** "Writes columns to ceil8(L)" is never checked: canaries sit only at whole-buffer
  ends, and `\ev` sets ld = ceilN(L). Have the checker fill the padding columns L..ld−1 of out/io arrays with a
  sentinel and verify that nothing beyond the declared footprint changed. B1 would have failed `ilk check` on day one.
- **gemm uses x29 and x30 as data** (`pb`, `qb`; `mayaz.ilk:512-513`). That's AAPCS64-legal, because both are
  saved and restored. For the gemm's duration the frame-pointer chain is broken, though. [RUN] gdb still unwinds a
  SIGBUS inside the gemm correctly, through prologue analysis. Frame-pointer samplers would not; that part is
  unverified, since no `perf` is installed. Every other general register is already live (x0–x17, x19–x28), and
  x18 is the platform register, so moving pb and qb off x29/x30 would cost a reload from the stack. It's a nit.
- The arena formula reserves five 256·Lp slabs where `decide` carves four (`:1552` vs `:1359-1360`). It's harmless
  slack, but the formula and the carve should be one expression, so they can't drift apart.

## 4. Reversibility (Safety)

- Every finding above is cell-local or boundary-local. Their fixes change no `decide` arithmetic, so the golden,
  poisoned and pairs evidence carries over unchanged. The cell hashes will change, which by design forces a re-check.
- B4's busy flag and B5's finiteness check change the API only by adding new negative return codes, which callers
  already treat as refusals (`logits_raw` raises on any nonzero code).
- B3's sampler fix changes which cases run for every multi-list `\ev` line, so past PASS records aren't comparable.
  Store the run combinations in the ledger so the change is auditable.
- Risk if nothing changes: anyone who reuses the exported `ilk_*` cells as a library (the store invites it: "every
  matrix is row-major…") inherits B1 and B2. Both are memory-safety failures under arguments the `\cap` tiers call
  legal.

## Checked and found sound

- **End-to-end `decide`, arena hostility.** [RUN] `harness/sweep_decide.py` covered L ∈ {1, 2, 3, 15, 16, 17, 31, 32,
  33, 47, 48, 49, 63, 64, 65, 100, 255, 256, 257, 511, 512, 513, 767, 1023, 1024, 1025, 1279, 1535, 1536} with K from
  {1, 2, 5, 17, 33, 64}, on renderer-shaped rows with positions capped at 511. It compared one handle poisoned with NaN
  before every call against a second handle. Before each call the second handle ran a prior decision of length 1, 33
  or 1536, and then had its whole arena filled with NaN, +inf, −inf, 3e38 or N(0, 1e4). All results were
  **bit-identical**. Max |Δlogit| vs onnxruntime fp32 was **7.9e-6**, with every argmax equal. The F1 fix (embed and
  rope_gather write padding; bias pads with pos 0, seg −1; everything else reads only < Lq or loads unused AMX lanes)
  is complete for every Lp up to 1536.
- **Arena layout.** Every carve is a multiple of 32 floats from a 128-byte `posix_memalign`. All strides (Lp, 32, 64,
  256) are multiples of 32. `v + h·64` is 256-byte aligned. The packed weights are 128-aligned, with `take()` rounding
  to 32. The total carve at Lp = 1536 fits `ws_floats` with ≥ 1 slab of slack, which covers the gemm's
  read-to-next-32. In the head, qn columns 8..31 and u columns 8..31 are stale but sit only in AMX lanes that `bilin`
  never reads (column 0 only).
- **AAPCS64.** I checked every t8103 cell by reading it and grepping `t8103.s`:
  - gemm saves and restores x19–x30 in a 96-byte, 16-aligned frame, and reads the 5 stack args at sp+96…128.
  - softmax saves d8–d11, the only callee-saved vector registers any cell touches.
  - No cell touches x18 or v12–v15.
  - bias keeps sp 16-aligned and allocates before storing. There's no red zone on AArch64 Linux, so a signal frame
    can't clobber its copies.
  - All integer arguments are `long` in the generated prototypes (`c99.c:35-50`), so there's no upper-half garbage
    from `int` arguments.
  - `.note.GNU-stack` is absent from `t8103.s`, but binutils 2.46 still links GNU_STACK RW (checked with
    `readelf -lW`).
- **AMX.**
  - AMX_SET/AMX_CLR bracket the gemm's only path; it has no early return.
  - The FMA32 operand constants decode to the intended (xoff, yoff, tile) for all 8 registers.
  - The LDZ/STZ row index 4j + 2·(j ≥ 16) with the pair bit matches the z[4j+t] layout.
  - [RUN] `harness/cells align`: P or C only 64-byte aligned gives **SIGBUS**, not silent garbage, so the `@layout`
    claim "pair loads fault" holds.
  - [RUN] `harness/cells sig`: a SIGALRM handler running its own `ilk_gemm` (AMX_SET … AMX_CLR) 673 times during 400
    big gemms left **0 of 400** results different. The kernel preserves AMX state across signal delivery, and nested
    SET/CLR doesn't break the interrupted gemm. F25 covers preemption and threads.
- **Numerics.**
  - [RUN] `harness/ln_ratio.py`: across all 22 golden items, |mean|/std at every LayerNorm input the t8103 cell sees
    (attn/mlp/final/head/norm_q/norm_v) is ≤ 0.144. The embedding LN is c99, in double, at 0.243. That's far inside
    the stated pre of ≤ 100.
  - EXPV's clamp keeps 2^n ≥ 2^-126 and p ≥ 0.70, so it never makes a denormal.
  - The ONNX mask includes the diagonal (`Equal(Range, Range)` OR'd in, graph nodes 29–32), so softmax never sees an
    all-masked column. ONNX's `IsNaN → 0` branch is dead for this model, and the law's softmax is faithful apart from
    the labeled 1.2e-38 clamp.
  - The q pre-scale by exactly 1/8 versus ONNX's √(1/8)·√(1/8) is an fp32 rounding-level difference.
  - [RUN] `INV_FREQ` in `_prelude` is bitwise equal to the graph's `/encoder/Constant_1_output_0`.
- **Validation and the build.**
  - `decide`'s refusals are as F26 reported.
  - The renderer caps `max_positions` at 512 and `max_tokens` at 1536 (`refs/mayaz-src/…/render.py:31-32`), so
    MAXP and MAXL match what it can produce.
  - [RUN] `build/t8103.s` and `build/c99.c` are exactly `ilk.extract` of the frozen `.ilk`. A rebuild with the
    ledger's flags gives identical disassembly for gemm, ln, softmax, bias, `decide__c99` and `mayaz_open`.
  - `mayaz_open` frees everything on every failure path I traced. The only gap is an unchecked `calloc` result at
    `:1515`, which is a nit.
