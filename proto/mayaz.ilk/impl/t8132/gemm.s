// gemm: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/gemm.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_gemm__t8132
.p2align 6
_ilk_gemm__t8132:
        // AMX fp32. Output in 32x32 blocks = four interleaved 16x16 Z tiles: z[4j+t][i] += x[i]*y[j], t = xi + 2yj;
        // an edge block of 16 drops the tiles it does not need (GEMM_BLOCK in the prelude).
        // Tokens (ib) outer so the P block stays in L1 while Q blocks stream; k unrolled by 2 over X/Y pairs 0-1, 2-3.
        // x0 C · x1 Z0 · x2 P · x3 Q · x4 I · x5 J · x6 K · x7 ldc · stack: ldz ldp ldq pb qb
        stp     x19, x20, [sp, #-96]!
        stp     x21, x22, [sp, #16]
        stp     x23, x24, [sp, #32]
        stp     x25, x26, [sp, #48]
        stp     x27, x28, [sp, #64]
        stp     x29, x30, [sp, #80]
        ldr     x8, [sp, #96]                 // ldz
        ldr     x9, [sp, #104]                // ldp
        ldr     x10, [sp, #112]               // ldq
        ldr     x29, [sp, #120]               // pb: elements between P's 32-wide blocks
        ldr     x30, [sp, #128]               // qb
        lsl     x7, x7, #2
        lsl     x8, x8, #2
        lsl     x9, x9, #2
        lsl     x10, x10, #2
        lsl     x29, x29, #2
        lsl     x30, x30, #2
        mov     x19, #0                       // fma32 operands: yoff | xoff << 10 | tile << 20
        movz    x20, #0x11, lsl #16           //   xoff 64, tile 1
        movz    x21, #0x40
        movk    x21, #0x20, lsl #16           //   yoff 64, tile 2
        movz    x22, #0x40
        movk    x22, #0x31, lsl #16           //   yoff 64, xoff 64, tile 3
        movz    x23, #0x80
        movk    x23, #0x2, lsl #16            //   second pair: yoff 128, xoff 128, tile 0
        movz    x24, #0x80
        movk    x24, #0x13, lsl #16
        movz    x25, #0xC0
        movk    x25, #0x22, lsl #16
        movz    x26, #0xC0
        movk    x26, #0x33, lsl #16
        movz    x27, #0x4000, lsl #48         // pair load into register 0 (bit 62)
        movz    x28, #0x4200, lsl #48         // pair load into register 2
        movz    x16, #0x800, lsl #16          // bit 27: the first step ignores Z ...
        cmp     x1, #0
        csel    x16, x16, xzr, eq             // ... only when there is no Z0
        AMX_SET
        mov     x11, #0                       // ib: output columns (tokens) outer, jb inner
1:      mov     x12, #0
2:      sub     x17, x4, x11                  // 16 columns left? then the I-edge half block
        cmp     x17, #16
        b.eq    20f
        sub     x17, x5, x12
        cmp     x17, #16
        b.eq    11f
        GEMM_BLOCK 0, 0
        b       30f
11:     GEMM_BLOCK 0, 1
        b       30f
20:     sub     x17, x5, x12
        cmp     x17, #16
        b.eq    21f
        GEMM_BLOCK 1, 0
        b       30f
21:     GEMM_BLOCK 1, 1
30:     add     x12, x12, #32
        cmp     x12, x5
        b.lt    2b
        add     x11, x11, #32
        cmp     x11, x4
        b.lt    1b
        AMX_CLR
        ldp     x29, x30, [sp, #80]
        ldp     x27, x28, [sp, #64]
        ldp     x25, x26, [sp, #48]
        ldp     x23, x24, [sp, #32]
        ldp     x21, x22, [sp, #16]
        ldp     x19, x20, [sp], #96
        ret
