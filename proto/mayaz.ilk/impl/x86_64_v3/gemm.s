# gemm: the x86-64-v3 tier (AVX2 and FMA). The contract is in ../../spec.ilk.
.intel_syntax noprefix
.include "_prelude.inc"

# Stack after the prologue: 32 bytes of locals, six saved registers, the return address, then the arguments past the
# sixth. The callee owns its stack arguments, so the strides are turned into bytes in place.
.equ G_IB, 0                    # first column of this block
.equ G_IE, 8                    # end of this block
.equ G_MX, 16                   # the caller's MXCSR, then scratch
.equ G_K, 88
.equ G_LDC, 96
.equ G_LDZ, 104
.equ G_LDP, 112
.equ G_LDQ, 120
.equ G_PB, 128
.equ G_QB, 136

# dst := byte offset of P(0, i + add) = ((i + add) >> 5) pb + ((i + add) & 31) 4. Clobbers r11.
.macro GEMM_OFFP dst, i, add
  lea     \dst, [\i + \add]
  mov     r11, \dst
  shr     \dst, 5
  imul    \dst, [rsp + G_PB]
  and     r11, 31
  lea     \dst, [\dst + r11 * 4]
.endm
.macro GEMM_LD W, a0, a1, a2, base
  vmovups \a0, [\base]
  .if \W > 1
  vmovups \a1, [\base + 32]
  .endif
  .if \W > 2
  vmovups \a2, [\base + 64]
  .endif
.endm
.macro GEMM_ST W, a0, a1, a2, base
  vmovups [\base], \a0
  .if \W > 1
  vmovups [\base + 32], \a1
  .endif
  .if \W > 2
  vmovups [\base + 64], \a2
  .endif
.endm
.macro GEMM_ZERO W, a0, a1, a2
  vxorps  \a0, \a0, \a0
  .if \W > 1
  vxorps  \a1, \a1, \a1
  .endif
  .if \W > 2
  vxorps  \a2, \a2, \a2
  .endif
.endm
# one row of the tile: Q(k, j + off/4) times the W vectors of P(k, ...)
.macro GEMM_FMA W, c0, c1, c2, off
  vbroadcastss ymm15, [rbx + \off]
  vfmadd231ps \c0, ymm15, ymm12
  .if \W > 1
  vfmadd231ps \c1, ymm15, ymm13
  .endif
  .if \W > 2
  vfmadd231ps \c2, ymm15, ymm14
  .endif
.endm
# The tile at rows j = r14 .. r14 + 3 and columns i = r15 .. r15 + 8W - 1. Row r, vector v accumulates in ymm(3r + v).
.macro GEMM_TILE W
  test    rsi, rsi
  jz      71f
  mov     rax, r14                  # start from Z0 (which may be C: each element is read before it is written)
  imul    rax, [rsp + G_LDZ]
  add     rax, rsi
  lea     rax, [rax + r15 * 4]
  mov     r11, [rsp + G_LDZ]
  lea     rbx, [rax + r11 * 2]
  GEMM_LD \W, ymm0, ymm1, ymm2, rax
  GEMM_LD \W, ymm3, ymm4, ymm5, rax+r11
  GEMM_LD \W, ymm6, ymm7, ymm8, rbx
  GEMM_LD \W, ymm9, ymm10, ymm11, rbx+r11
  jmp     72f
71:
  GEMM_ZERO \W, ymm0, ymm1, ymm2
  GEMM_ZERO \W, ymm3, ymm4, ymm5
  GEMM_ZERO \W, ymm6, ymm7, ymm8
  GEMM_ZERO \W, ymm9, ymm10, ymm11
72:
  GEMM_OFFP rax, r15, 0             # rax: P(0, i); r10, r12: the next vectors' offsets from it (another block's?)
  .if \W > 1
  GEMM_OFFP r10, r15, 8
  sub     r10, rax
  .endif
  .if \W > 2
  GEMM_OFFP r12, r15, 16
  sub     r12, rax
  .endif
  add     rax, rdx
  mov     rbx, r14                  # rbx: Q(0, j); the 4 rows share a 32-wide block (j is a multiple of 4)
  shr     rbx, 5
  imul    rbx, [rsp + G_QB]
  mov     r11, r14
  and     r11, 31
  lea     rbx, [rbx + r11 * 4]
  add     rbx, rcx
  mov     r11, [rsp + G_K]
  test    r11, r11
  jle     74f
73:
  vmovups ymm12, [rax]
  .if \W > 1
  vmovups ymm13, [rax + r10]
  .endif
  .if \W > 2
  vmovups ymm14, [rax + r12]
  .endif
  GEMM_FMA \W, ymm0, ymm1, ymm2, 0
  GEMM_FMA \W, ymm3, ymm4, ymm5, 4
  GEMM_FMA \W, ymm6, ymm7, ymm8, 8
  GEMM_FMA \W, ymm9, ymm10, ymm11, 12
  add     rax, rbp
  add     rbx, r13
  dec     r11
  jnz     73b
74:
  mov     rax, r14
  imul    rax, [rsp + G_LDC]
  add     rax, rdi
  lea     rax, [rax + r15 * 4]
  mov     r11, [rsp + G_LDC]
  lea     rbx, [rax + r11 * 2]
  GEMM_ST \W, ymm0, ymm1, ymm2, rax
  GEMM_ST \W, ymm3, ymm4, ymm5, rax+r11
  GEMM_ST \W, ymm6, ymm7, ymm8, rbx
  GEMM_ST \W, ymm9, ymm10, ymm11, rbx+r11
.endm

.text
.globl ilk_gemm__x86_64_v3
.type ilk_gemm__x86_64_v3, @function
.p2align 6
ilk_gemm__x86_64_v3:
        # C[j][i] = Z0[j][i] + sum_k Q(k, j) P(k, i), in tiles of 4 rows by 24 or 16 columns (8 only when 8 are
        # left): per k, 3 loads of P, 4 broadcasts of Q and 12 FMAs into 12 accumulators (16 columns: 8 FMAs into
        # 8, still enough to keep both FMA ports busy). Columns go in blocks of 96, so a block's K x 96 slice of P
        # stays in L2 while every row tile streams past it. Subnormals count as zero (MXCSR_FAST): masked attention
        # weights times values underflow, and each such instruction would take a microcode assist.
        # rdi C · rsi Z0 · rdx P · rcx Q · r8 I · r9 J · stack: K ldc ldz ldp ldq pb qb
        # rbp ldp bytes · r13 ldq bytes · r14 j · r15 i · rax rbx r10 r11 r12 per tile
        push    rbx
        push    rbp
        push    r12
        push    r13
        push    r14
        push    r15
        sub     rsp, 32
        MXCSR_FAST G_MX
        shl     qword ptr [rsp + G_LDC], 2
        shl     qword ptr [rsp + G_LDZ], 2
        shl     qword ptr [rsp + G_PB], 2
        shl     qword ptr [rsp + G_QB], 2
        mov     rbp, [rsp + G_LDP]
        shl     rbp, 2
        mov     r13, [rsp + G_LDQ]
        shl     r13, 2
        mov     qword ptr [rsp + G_IB], 0
1:      mov     rax, [rsp + G_IB]           # a block of columns
        cmp     rax, r8
        jge     9f
        lea     rbx, [rax + 96]
        cmp     rbx, r8
        cmovg   rbx, r8
        mov     [rsp + G_IE], rbx
        xor     r14d, r14d
2:      cmp     r14, r9                     # a tile of 4 rows
        jge     8f
        mov     r15, [rsp + G_IB]
3:      mov     rax, [rsp + G_IE]           # a tile of columns: 24, but 16 + 16 for the last 32; 8 when 8 are left
        sub     rax, r15
        jle     7f
        cmp     rax, 32
        je      5f
        cmp     rax, 24
        jge     4f
        cmp     rax, 16
        jge     5f
        GEMM_TILE 1
        add     r15, 8
        jmp     3b
4:      GEMM_TILE 3
        add     r15, 24
        jmp     3b
5:      GEMM_TILE 2
        add     r15, 16
        jmp     3b
7:      add     r14, 4
        jmp     2b
8:      add     qword ptr [rsp + G_IB], 96
        jmp     1b
9:      vzeroupper
        MXCSR_RESTORE G_MX
        add     rsp, 32
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbp
        pop     rbx
        ret
.size ilk_gemm__x86_64_v3, .-ilk_gemm__x86_64_v3
.att_syntax prefix
