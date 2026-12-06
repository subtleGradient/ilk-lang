# the x86_64_v3 tier's shared macros (GNU as, Intel syntax). Included by every .s file of this tier; the guard
# makes it once per unit.
.ifndef ILK_X86_64_V3_PRELUDE
.set ILK_X86_64_V3_PRELUDE, 1

# Constants are immediates, broadcast into a 32-byte-aligned frame on the cell's own stack: no data section and no
# %rip-relative reach (ilk cap). Slot n is [rsp + 32 * n] between FRAME_ENTER and FRAME_LEAVE.
.equ K_LOG2E, 0
.equ K_C1, 1
.equ K_C2, 2
.equ K_P0, 3
.equ K_P1, 4
.equ K_P2, 5
.equ K_P3, 6
.equ K_P4, 7
.equ K_P5, 8
.equ K_ONE, 9
.equ K_MIN, 10
.equ K_I127, 11
.equ K_E9, 12
.equ K_E8, 13
.equ K_E7, 14
.equ K_E6, 15
.equ K_E5, 16
.equ K_E4, 17
.equ K_E3, 18
.equ K_E2, 19
.equ K_E1, 20
.equ K_E0, 21
.equ K_HALF, 22
.equ K_RSQRT2, 23
.equ K_TWO, 24
.equ K_ABS, 25
.equ K_IDX, 26                  # int32 lanes 0..7
.equ K_IDX8, 27                 # int32 lanes 8..15
.equ K_TMP, 28
.equ K_NSLOT, 29

.macro FRAME_ENTER
  push    rbp
  mov     rbp, rsp
  and     rsp, -32
  sub     rsp, 32 * K_NSLOT
.endm
.macro FRAME_LEAVE
  mov     rsp, rbp
  pop     rbp
.endm
# slot := the 32-bit pattern in every lane (clobbers eax, ymm15)
.macro BCAST slot, bits
  mov     eax, \bits
  vmovd   xmm15, eax
  vpbroadcastd ymm15, xmm15
  vmovaps [rsp + 32 * \slot], ymm15
.endm
.macro LANES_SETUP
  .irp n, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
  mov     dword ptr [rsp + 32 * K_IDX + 4 * \n], \n
  .endr
.endm
# m := min(left, 16) in every int32 lane (left: a 64-bit register, clobbered). Then `vpcmpgtd m2, m, [K_IDX]`
# gives the lanes below what is left: masked loads read zero there and masked stores leave memory alone, so a cell
# touches exactly its elements.
.macro LEFT m, left
  cmp     \left, 16
  jle     81f
  mov     \left, 16
81:
  mov     [rsp + 32 * K_TMP], \left
  vpbroadcastd \m, dword ptr [rsp + 32 * K_TMP]
.endm

# EXP: Cephes expf, the t8103 macro's method and order: n = round(x log2e), r = x - n ln2 in two parts (fused),
# a degree-5 polynomial by fused steps, then p r^2 + r + 1 unfused, scaled by 2^n.
.macro EXP_SETUP
  BCAST   K_LOG2E, 0x3fb8aa3b   # 1.44269504088896341
  BCAST   K_C1, 0x3f318000      # 0.693359375
  BCAST   K_C2, 0xb95e8083      # -2.12194440e-4
  BCAST   K_P0, 0x39506967      # 1.9875691500e-4
  BCAST   K_P1, 0x3ab743ce      # 1.3981999507e-3
  BCAST   K_P2, 0x3c088908      # 8.3334519073e-3
  BCAST   K_P3, 0x3d2aa9c1      # 4.1665795894e-2
  BCAST   K_P4, 0x3e2aaaaa      # 1.6666665459e-1
  BCAST   K_P5, 0x3f000000      # 5.0000001201e-1 (0.5 in fp32)
  BCAST   K_ONE, 0x3f800000     # 1.0
  BCAST   K_MIN, 0xc2aeac4f     # -87.33654
  BCAST   K_I127, 127
.endm
# x := exp(max(x, -87.33654)). Clobbers n, p, t.
.macro EXP x, n, p, t
  vmaxps  \x, \x, [rsp + 32 * K_MIN]
  vmulps  \n, \x, [rsp + 32 * K_LOG2E]
  vroundps \n, \n, 0
  vfnmadd231ps \x, \n, [rsp + 32 * K_C1]
  vfnmadd231ps \x, \n, [rsp + 32 * K_C2]
  vmovaps \p, [rsp + 32 * K_P0]
  vfmadd213ps \p, \x, [rsp + 32 * K_P1]
  vfmadd213ps \p, \x, [rsp + 32 * K_P2]
  vfmadd213ps \p, \x, [rsp + 32 * K_P3]
  vfmadd213ps \p, \x, [rsp + 32 * K_P4]
  vfmadd213ps \p, \x, [rsp + 32 * K_P5]
  vmulps  \t, \x, \x
  vmulps  \p, \p, \t
  vaddps  \p, \p, \x
  vaddps  \p, \p, [rsp + 32 * K_ONE]
  vcvttps2dq \n, \n
  vpaddd  \n, \n, [rsp + 32 * K_I127]
  vpslld  \n, \n, 23
  vmulps  \x, \p, \n
.endm

# MXCSR with FTZ (bit 15) and DAZ (bit 6), the caller's restored on exit (MXCSR_RESTORE): subnormal operands and
# results count as zero, so no instruction takes the microcode assist x86 needs for them (tens to hundreds of cycles
# each). The column's \cap declares it (`mxcsr`, checked by ilk cap). [rsp + off]: the caller's MXCSR, kept until
# MXCSR_RESTORE; [rsp + off + 4]: scratch. Clobbers eax.
.macro MXCSR_FAST off
  stmxcsr dword ptr [rsp + \off]
  mov     eax, [rsp + \off]
  or      eax, 0x8040
  mov     [rsp + \off + 4], eax
  ldmxcsr dword ptr [rsp + \off + 4]
.endm
.macro MXCSR_RESTORE off
  ldmxcsr dword ptr [rsp + \off]
.endm

# GELU (exact-erf form) via Numerical Recipes erfcc, as the t8103 macro: fractional error < 1.2e-7 for every z.
.macro GELU_SETUP
  BCAST   K_E9, 0x3e2ef945      # 0.17087277
  BCAST   K_E8, 0xbf527892      # -0.82215223
  BCAST   K_E7, 0x3fbe87b0      # 1.48851587
  BCAST   K_E6, 0xbf914e5d      # -1.13520398
  BCAST   K_E5, 0x3e8ec7cc      # 0.27886807
  BCAST   K_E4, 0xbe3ec24c      # -0.18628806
  BCAST   K_E3, 0x3dc636c9      # 0.09678418
  BCAST   K_E2, 0x3ebf88fb      # 0.37409196
  BCAST   K_E1, 0x3f8000c7      # 1.00002368
  BCAST   K_E0, 0xbfa1fc4e      # -1.26551223
  BCAST   K_HALF, 0x3f000000    # 0.5
  BCAST   K_RSQRT2, 0x3f3504f3  # 0.70710678118654752
  BCAST   K_TWO, 0x40000000     # 2.0
  BCAST   K_ABS, 0x7fffffff
.endm
# o := 0.5 a (a < 0 ? erfc(z) : 2 - erfc(z)), z = |a|/sqrt2, erfc(z) = t exp(P(t) - z^2), t = 1/(1 + z/2).
# 0.5 a is formed first, so nothing overflows below FLT_MAX. o may be a. Clobbers z, t, p, e, n, q. Needs EXP_SETUP.
# The select reads a's sign bit, where t8103 compares a < 0: they differ only at a = -0, where both give -0.
.macro GELU a, o, z, t, p, e, n, q
  vandps  \z, \a, [rsp + 32 * K_ABS]
  vmulps  \z, \z, [rsp + 32 * K_RSQRT2]
  vmulps  \t, \z, [rsp + 32 * K_HALF]
  vaddps  \t, \t, [rsp + 32 * K_ONE]
  vmovaps \p, [rsp + 32 * K_ONE]
  vdivps  \t, \p, \t
  vmovaps \p, [rsp + 32 * K_E9]
  vfmadd213ps \p, \t, [rsp + 32 * K_E8]
  vfmadd213ps \p, \t, [rsp + 32 * K_E7]
  vfmadd213ps \p, \t, [rsp + 32 * K_E6]
  vfmadd213ps \p, \t, [rsp + 32 * K_E5]
  vfmadd213ps \p, \t, [rsp + 32 * K_E4]
  vfmadd213ps \p, \t, [rsp + 32 * K_E3]
  vfmadd213ps \p, \t, [rsp + 32 * K_E2]
  vfmadd213ps \p, \t, [rsp + 32 * K_E1]
  vfmadd213ps \p, \t, [rsp + 32 * K_E0]
  vfnmadd231ps \p, \z, \z
  EXP     \p, \n, \e, \q
  vmulps  \p, \p, \t
  vmovaps \e, [rsp + 32 * K_TWO]
  vsubps  \e, \e, \p
  vblendvps \e, \e, \p, \a
  vmulps  \z, \a, [rsp + 32 * K_HALF]
  vmulps  \o, \e, \z
.endm
.endif
