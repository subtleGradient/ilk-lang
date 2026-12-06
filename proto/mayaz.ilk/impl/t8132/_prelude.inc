// the t8132 tier's shared macros (the t8103 prelude, unchanged: Apple's assembler takes the GNU macro syntax).
// Included by every .s file of this tier; the guard makes it once per unit.
.ifndef ILK_T8132_PRELUDE
.set ILK_T8132_PRELUDE, 1
// AMX instructions (corsix/amx encodings). The operand is a general register number 0..30.
.macro AMX op, reg
  .inst 0x00201000 + (\op << 5) + \reg
.endm
.macro AMX_SET
  nop
  nop
  nop
  .inst 0x00201000 + (17 << 5) + 0
.endm
.macro AMX_CLR
  nop
  nop
  nop
  .inst 0x00201000 + (17 << 5) + 1
.endm
.equ LDX, 0
.equ LDY, 1
.equ LDZ, 4
.equ STZ, 5
.equ FMA32, 12
// One 32x32 output block of gemm at (ib = x11, jb = x12). hi: only the first 16 columns (I edge); hj: only the
// first 16 rows (J edge). Registers as in the gemm cell. FMA operands: x19 t0, x20 t1 (xi 1), x21 t2 (yj 1), x22 t3.
.macro GEMM_BLOCK hi, hj
  cbz     x1, 54f
  mul     x14, x12, x8
  add     x14, x14, x1
  add     x14, x14, x11, lsl #2
  mov     x13, #0
53:
  and     x17, x13, #15
  lsr     x15, x13, #4
  lsl     x15, x15, #1
  add     x17, x15, x17, lsl #2
  lsl     x17, x17, #56
  orr     x17, x17, x14
  .if \hi == 0
  orr     x17, x17, x27
  .endif
  AMX     LDZ, 17
  add     x14, x14, x8
  add     x13, x13, #1
  cmp     x13, #(32 - 16 * \hj)
  b.lt    53b
54:
  lsr     x17, x11, #5
  madd    x14, x17, x29, x2
  lsr     x17, x12, #5
  madd    x15, x17, x30, x3
  orr     x17, x14, x27
  AMX     LDX, 17
  orr     x17, x15, x27
  AMX     LDY, 17
  orr     x17, x19, x16
  AMX     FMA32, 17
  .if \hi == 0
  orr     x17, x20, x16
  AMX     FMA32, 17
  .endif
  .if \hj == 0
  orr     x17, x21, x16
  AMX     FMA32, 17
  .if \hi == 0
  orr     x17, x22, x16
  AMX     FMA32, 17
  .endif
  .endif
  add     x14, x14, x9
  add     x15, x15, x10
  sub     x13, x6, #1
  cmp     x13, #2
  b.lt    56f
55:
  prfm    pldl2strm, [x15, #2048]
  orr     x17, x14, x27
  AMX     LDX, 17
  orr     x17, x15, x27
  AMX     LDY, 17
  add     x14, x14, x9
  add     x15, x15, x10
  orr     x17, x14, x28
  AMX     LDX, 17
  orr     x17, x15, x28
  AMX     LDY, 17
  add     x14, x14, x9
  add     x15, x15, x10
  AMX     FMA32, 19
  .if \hi == 0
  AMX     FMA32, 20
  .endif
  .if \hj == 0
  AMX     FMA32, 21
  .if \hi == 0
  AMX     FMA32, 22
  .endif
  .endif
  AMX     FMA32, 23
  .if \hi == 0
  AMX     FMA32, 24
  .endif
  .if \hj == 0
  AMX     FMA32, 25
  .if \hi == 0
  AMX     FMA32, 26
  .endif
  .endif
  sub     x13, x13, #2
  cmp     x13, #2
  b.ge    55b
56:
  cbz     x13, 57f
  orr     x17, x14, x27
  AMX     LDX, 17
  orr     x17, x15, x27
  AMX     LDY, 17
  AMX     FMA32, 19
  .if \hi == 0
  AMX     FMA32, 20
  .endif
  .if \hj == 0
  AMX     FMA32, 21
  .if \hi == 0
  AMX     FMA32, 22
  .endif
  .endif
57:
  mul     x14, x12, x7
  add     x14, x14, x0
  add     x14, x14, x11, lsl #2
  mov     x13, #0
58:
  and     x17, x13, #15
  lsr     x15, x13, #4
  lsl     x15, x15, #1
  add     x17, x15, x17, lsl #2
  lsl     x17, x17, #56
  orr     x17, x17, x14
  .if \hi == 0
  orr     x17, x17, x27
  .endif
  AMX     STZ, 17
  add     x14, x14, x7
  add     x13, x13, #1
  cmp     x13, #(32 - 16 * \hj)
  b.lt    58b
.endm
// Shared NEON macros. Constants live in a table inside each cell (read with adr, never adrp: no global reach).
// EXP: v16 log2e · v17 C1 · v18 C2 · v19-v24 p0..p5 · v25 1.0 · v26 -87.33654 · v27 int 127
.macro EXP_SETUP tab, reg
  adr     \reg, \tab
  ld1r    {v16.4s}, [\reg], #4
  ld1r    {v17.4s}, [\reg], #4
  ld1r    {v18.4s}, [\reg], #4
  ld1r    {v19.4s}, [\reg], #4
  ld1r    {v20.4s}, [\reg], #4
  ld1r    {v21.4s}, [\reg], #4
  ld1r    {v22.4s}, [\reg], #4
  ld1r    {v23.4s}, [\reg], #4
  ld1r    {v24.4s}, [\reg], #4
  ld1r    {v25.4s}, [\reg], #4
  ld1r    {v26.4s}, [\reg], #4
  ld1r    {v27.4s}, [\reg], #4
.endm
.macro EXP_TABLE
  .p2align 2
  .float 1.44269504088896341, 0.693359375, -2.12194440e-4
  .float 1.9875691500e-4, 1.3981999507e-3, 8.3334519073e-3, 4.1665795894e-2, 1.6666665459e-1, 5.0000001201e-1
  .float 1.0, -87.33654
  .word 127
.endm
// x := exp(max(x, -87.33654)) (Cephes expf: n = round(x log2e), r = x - n ln2 in two parts, degree-6 polynomial)
.macro EXPV x, n, p, t
  fmax    \x\().4s, \x\().4s, v26.4s
  fmul    \n\().4s, \x\().4s, v16.4s
  frintn  \n\().4s, \n\().4s
  fmls    \x\().4s, \n\().4s, v17.4s
  fmls    \x\().4s, \n\().4s, v18.4s
  mov     \p\().16b, v20.16b
  fmla    \p\().4s, v19.4s, \x\().4s
  mov     \t\().16b, v21.16b
  fmla    \t\().4s, \p\().4s, \x\().4s
  mov     \p\().16b, v22.16b
  fmla    \p\().4s, \t\().4s, \x\().4s
  mov     \t\().16b, v23.16b
  fmla    \t\().4s, \p\().4s, \x\().4s
  mov     \p\().16b, v24.16b
  fmla    \p\().4s, \t\().4s, \x\().4s
  fmul    \t\().4s, \x\().4s, \x\().4s
  fmul    \p\().4s, \p\().4s, \t\().4s
  fadd    \p\().4s, \p\().4s, \x\().4s
  fadd    \p\().4s, \p\().4s, v25.4s
  fcvtzs  \n\().4s, \n\().4s
  add     \n\().4s, \n\().4s, v27.4s
  shl     \n\().4s, \n\().4s, #23
  fmul    \x\().4s, \p\().4s, \n\().4s
.endm
// GELU (exact-erf form) via erfc from Numerical Recipes erfcc: fractional error < 1.2e-7 for every z, so GELU keeps
// relative accuracy in its negative tail (counsel F15). v28 c9 c8 c7 c6 · v29 c5 c4 c3 c2 · v30 c1 c0 0.5 1/sqrt2
.macro GELU_SETUP tab, reg
  adr     \reg, \tab
  ld1     {v28.4s, v29.4s, v30.4s}, [\reg]
.endm
.macro GELU_TABLE
  .p2align 2
  .float 0.17087277, -0.82215223, 1.48851587, -1.13520398
  .float 0.27886807, -0.18628806, 0.09678418, 0.37409196
  .float 1.00002368, -1.26551223, 0.5, 0.70710678118654752
.endm
// o := 0.5 a (1 + erf(a/sqrt2)) = 0.5 a (a < 0 ? erfc(z) : 2 - erfc(z)), z = |a|/sqrt2,
// erfc(z) = t exp(-z^2 + P(t)), t = 1/(1 + z/2). 0.5 a is formed first, so nothing overflows below FLT_MAX (F13).
// Clobbers v2-v7.
.macro GELUV a, o
  fabs    v2.4s, \a\().4s
  fmul    v2.4s, v2.4s, v30.s[3]
  fmul    v6.4s, v2.4s, v30.s[2]
  fadd    v6.4s, v6.4s, v25.4s
  fdiv    v6.4s, v25.4s, v6.4s
  dup     v3.4s, v28.s[1]
  fmla    v3.4s, v6.4s, v28.s[0]
  dup     v7.4s, v28.s[2]
  fmla    v7.4s, v3.4s, v6.4s
  dup     v3.4s, v28.s[3]
  fmla    v3.4s, v7.4s, v6.4s
  dup     v7.4s, v29.s[0]
  fmla    v7.4s, v3.4s, v6.4s
  dup     v3.4s, v29.s[1]
  fmla    v3.4s, v7.4s, v6.4s
  dup     v7.4s, v29.s[2]
  fmla    v7.4s, v3.4s, v6.4s
  dup     v3.4s, v29.s[3]
  fmla    v3.4s, v7.4s, v6.4s
  dup     v7.4s, v30.s[0]
  fmla    v7.4s, v3.4s, v6.4s
  dup     v3.4s, v30.s[1]
  fmla    v3.4s, v7.4s, v6.4s
  fmls    v3.4s, v2.4s, v2.4s
  EXPV    v3, v4, v5, v7
  fmul    v3.4s, v3.4s, v6.4s
  fadd    v2.4s, v25.4s, v25.4s
  fsub    v2.4s, v2.4s, v3.4s
  fcmlt   v4.4s, \a\().4s, #0.0
  bit     v2.16b, v3.16b, v4.16b
  fmul    v5.4s, \a\().4s, v30.s[2]
  fmul    \o\().4s, v2.4s, v5.4s
.endm
.endif
