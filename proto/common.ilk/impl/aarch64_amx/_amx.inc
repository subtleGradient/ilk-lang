// the aarch64_amx tier's shared macros: Apple's AMX encodings and the gemm block. Included by every .s file of
// this tier; the guard makes it once per unit. The object-format adapter is the aarch64 tier's.
.ifndef ILK_AARCH64_AMX
.set ILK_AARCH64_AMX, 1
.include "../aarch64/_abi.inc"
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
.endif
