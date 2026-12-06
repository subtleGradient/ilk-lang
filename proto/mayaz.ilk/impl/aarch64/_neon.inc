// the aarch64 tier's shared macros: the object-format adapter and the NEON exp and GELU macros. Included by every
// .s file of this tier (and the AMX tier's prelude includes _abi.inc); the guard makes it once per unit.
.ifndef ILK_AARCH64_NEON
.set ILK_AARCH64_NEON, 1
.include "_abi.inc"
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
