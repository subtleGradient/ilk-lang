// gemm: dllm's aarch64_amx override of common.ilk's AMX gemm (the contract is common.ilk's spec.ilk). The same
// 32x32 block (GEMM_BLOCK, from common's _amx.inc) in the other loop order: weight blocks (jb) outer, tokens (ib)
// inner, so each 32-wide weight panel is read from memory once per call and reused over every token block from
// cache, while the activations (Lq x K: 0.5 MB at L = 128, 2 MB at 512) stay in L2.
.include "_amx.inc"
.ifndef CHUNK
.equ CHUNK, 256                       // tokens per chunk: their activations stay in L2 while every weight panel passes
.endif
CELL ilk_gemm__aarch64_amx
        // AMX fp32. Output in 32x32 blocks = four interleaved 16x16 Z tiles: z[4j+t][i] += x[i]*y[j], t = xi + 2yj;
        // an edge block of 16 drops the tiles it does not need (GEMM_BLOCK in the prelude).
        // k unrolled by 2 over X/Y pairs 0-1, 2-3.
        // x0 C · x1 Z0 · x2 P · x3 Q · x4 I · x5 J · x6 K · x7 ldc · stack: ldz ldp ldq pb qb
        stp     x19, x20, [sp, #-112]!
        stp     x21, x22, [sp, #16]
        stp     x23, x24, [sp, #32]
        stp     x25, x26, [sp, #48]
        stp     x27, x28, [sp, #64]
        stp     x29, x30, [sp, #80]
        ldr     x8, [sp, #112]                // ldz
        ldr     x9, [sp, #120]                // ldp
        ldr     x10, [sp, #128]               // ldq
        ldr     x29, [sp, #136]               // pb: elements between P's 32-wide blocks
        ldr     x30, [sp, #144]               // qb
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
        str     xzr, [sp, #96]                // c0: the first token of this chunk of CHUNK tokens
0:      mov     x12, #0                       // jb: weight blocks outer, ib (tokens of the chunk) inner
1:      ldr     x11, [sp, #96]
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
30:     add     x11, x11, #32
        cmp     x11, x4
        b.ge    31f
        ldr     x17, [sp, #96]
        sub     x17, x11, x17
        cmp     x17, #CHUNK
        b.lt    2b
31:     add     x12, x12, #32
        cmp     x12, x5
        b.lt    1b
        ldr     x17, [sp, #96]
        add     x17, x17, #CHUNK
        str     x17, [sp, #96]
        cmp     x17, x4
        b.lt    0b
        AMX_CLR
        ldp     x29, x30, [sp, #80]
        ldp     x27, x28, [sp, #64]
        ldp     x25, x26, [sp, #48]
        ldp     x23, x24, [sp, #32]
        ldp     x21, x22, [sp, #16]
        ldp     x19, x20, [sp], #112
        ret
ENDCELL ilk_gemm__aarch64_amx
