# Plausible mistakes in `colscale`

Worked out by reading only; nothing was assembled or run.

Conventions: `ceil16(L)` is L rounded up to a multiple of 16. Both loops test at
the bottom, so I assume R >= 1 and L >= 1, and that `r` is readable up to
`ceil16(L)`. None of the failures below depend on R = 0 or L = 0. Each edit
applies to the original on its own.

| # | name | kind of mistake | first goes wrong when |
|---|------|-----------------|-----------------------|
| 1 | r-rewind-hoisted | bad loop-invariant motion | R >= 2 |
| 2 | row-gap-from-L | strength reduction, wrong gap | R >= 2 and L not a multiple of 16 |
| 3 | full-blocks-only | tail handling lost | L > 16 and not a multiple of 16 |
| 4 | inclusive-bound | off-by-one at the boundary | L a multiple of 16 |
| 5 | counter-in-bytes | unit confusion | L > 16 |
| 6 | ld4-for-four-registers | misread instruction | L >= 2 |
| 7 | callee-saved-vectors | ABI violation | caller has a live value in d8-d11 |
| 8 | rows-counted-by-L | dimension mix-up | R != L |

## 1. r-rewind-hoisted

Before:

```asm
     mov  x5, #0
1:   mul  x6, x5, x4
     add  x6, x0, x6
     mov  x7, x1
     mov  x8, #0
```

After:

```asm
     mov  x5, #0
     mov  x7, x1
1:   mul  x6, x5, x4
     add  x6, x0, x6
     mov  x8, #0
```

**Thinking:** "`x1` never changes, so `mov x7, x1` is loop-invariant; set it up
once." The source is invariant, but the destination is not: the post-increment on
the `ld1` further down advances `x7`.

**What goes wrong:** Row 0 is correct. Row k starts reading at
`r[k * ceil16(L)]`, so every later row is scaled by whatever follows `r` in
memory, and the read may fault. R = 1 hides it completely.

## 2. row-gap-from-L

Before:

```asm
     lsl  x4, x4, #2
     mov  x5, #0
1:   mul  x6, x5, x4
     add  x6, x0, x6
     mov  x7, x1
```

and

```asm
     b.lt 2b
     add  x5, x5, #1
```

After:

```asm
     sub  x4, x4, x3
     lsl  x4, x4, #2
     mov  x5, #0
     mov  x6, x0
1:   mov  x7, x1
```

and

```asm
     b.lt 2b
     add  x6, x6, x4
     add  x5, x5, #1
```

**Thinking:** "Drop the multiply. The inner loop already walks `x6` across the
row, so at the end just skip the remaining `ld - L` floats." That is the usual
C idiom, `y += ld - L`. But the inner loop moves `x6` by `ceil16(L)` floats, not L.

**What goes wrong:** With R >= 2 and L not a multiple of 16, row k starts
`k * (ceil16(L) - L)` floats too late. Its first columns stay unscaled (until the
drift is large enough to involve other rows), and the rest are multiplied by the
wrong entries of `r`. The last rows can write past the end of `y`. It is correct
for any `ld` when L is a multiple of 16, and for R = 1.

## 3. full-blocks-only

Before:

```asm
     add  x8, x8, #16
     cmp  x8, x3
     b.lt 2b
```

After:

```asm
     add  x8, x8, #16
     add  x9, x8, #16
     cmp  x9, x3
     b.le 2b
```

**Thinking:** "Only go round again if a whole block of 16 still fits, or the
vector store will run past L." This is the standard `i + 16 <= n` guard, and it
looks like a safety fix. It needs a scalar tail after it, and this routine has
none because the contract allows overrunning into the padding.

**What goes wrong:** The last `L mod 16` columns of every row are left unscaled
when L > 16 is not a multiple of 16 (L = 20 leaves columns 16..19 alone). L <= 16
still works because the first block always runs, and multiples of 16 work too, so
both tiny and round test sizes pass.

## 4. inclusive-bound

Before:

```asm
     cmp  x8, x3
     b.lt 2b
```

After:

```asm
     cmp  x8, x3
     b.le 2b
```

**Thinking:** "The last partial block must be covered, so keep going up to and
including L." Or the author forgets that `x8` has already been advanced, so that
it now holds the next block's first column rather than the last one finished.

**What goes wrong:** Only when L is an exact multiple of 16: `x8 == L` triggers
one extra block, which rewrites columns L..L+15 using values past the end of `r`.

- If `ld == L`, those columns are the start of the next row, which gets scaled a
  second time by junk. The last row writes 64 bytes past the matrix.
- If `ld >= L + 16`, the damage lands in columns the contract says are not to be
  touched, so a test that checks only `y[:R, :L]` passes.

For any other L, `x8` never equals L and the code behaves identically.

## 5. counter-in-bytes

Before:

```asm
     st1  {v0.4s-v3.4s}, [x6], #64
     add  x8, x8, #16
```

After:

```asm
     st1  {v0.4s-v3.4s}, [x6], #64
     add  x8, x8, #64
```

**Thinking:** "Everything else in this loop steps by 64, so the counter should
match." The pointers step in bytes, but `x8` is compared with L, which counts
floats. `ld` was converted to bytes at the top, which makes it easy to believe L
was as well.

**What goes wrong:** The loop runs `ceil(L/64)` blocks instead of `ceil(L/16)`.
The pointers still advance correctly, so a contiguous prefix of
`16 * ceil(L/64)` columns is scaled and the rest of each row is untouched. L <= 16
is correct; L = 17 already loses column 16. Since this is the "small side", small
test sizes may well hide it.

## 6. ld4-for-four-registers

Before:

```asm
     ld1  {v4.4s-v7.4s}, [x7], #64
```

After:

```asm
     ld4  {v4.4s-v7.4s}, [x7], #64
```

**Thinking:** "Loading four registers, so `ld4`." The digit is read as a register
count, when it is really the interleave factor. The register list, addressing mode
and byte count are all still valid, so it assembles without complaint.

**What goes wrong:** `r` is de-interleaved while `y` is not. Within each block of
16, column `4a + b` is multiplied by `r[4b + a]` instead of `r[4a + b]`, a 4x4
transpose of the scales. Only block offsets 0, 5, 10 and 15 are right. It shows
when L >= 2 and the swapped scales differ; L = 1 or a constant `r` (for example
all ones) hides it. For small L it also pulls scales from beyond `r[L-1]`.

## 7. callee-saved-vectors

Before:

```asm
     ld1  {v4.4s-v7.4s}, [x7], #64
     fmul v0.4s, v0.4s, v4.4s
     fmul v1.4s, v1.4s, v5.4s
     fmul v2.4s, v2.4s, v6.4s
     fmul v3.4s, v3.4s, v7.4s
```

After:

```asm
     ld1  {v8.4s-v11.4s}, [x7], #64
     fmul v0.4s, v0.4s, v8.4s
     fmul v1.4s, v1.4s, v9.4s
     fmul v2.4s, v2.4s, v10.4s
     fmul v3.4s, v3.4s, v11.4s
```

**Thinking:** "Keep v0-v7 free for `y` so I can unroll to 32 columns later, and
put the scales in the next bank up." The author remembers that a leaf function
need not save anything in the low registers, and forgets that the C ABI makes the
low halves of v8-v15 callee-saved. v16 and up would have been fine.

**What goes wrong:** `y` is always correct. On return, d8-d11 hold pieces of `r`,
so a caller that kept a `float` or `double` there across the call silently gets a
wrong value. Whether it shows depends on the caller's register allocation: it can
pass in an unoptimised test harness and then fail in an optimised caller with
floating-point values live across the call.

## 8. rows-counted-by-L

Before:

```asm
     add  x5, x5, #1
     cmp  x5, x2
     b.lt 1b
```

After:

```asm
     add  x5, x5, #1
     cmp  x5, x3
     b.lt 1b
```

**Thinking:** "The outer loop is per query, and L is the number of queries." The
description says "scale each query's mixed values", which suggests one query per
row. Here the queries are the columns and the outer loop walks the R rows. The
inner loop's `cmp x8, x3` a few lines up makes the copy look consistent.

**What goes wrong:** The routine processes L rows instead of R.

- If L < R, rows L..R-1 are left unscaled.
- If L > R, it scales memory past the last row, corrupting whatever follows `y`
  or faulting. `y[:R, :L]` itself comes out right, so a test without guard data
  after the matrix may pass.

R = L hides it, so square test cases are no help.
