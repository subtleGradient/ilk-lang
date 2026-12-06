// ln: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/ln.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_ln__t8132
.p2align 6
_ilk_ln__t8132:
        // LayerNorm down the 256 rows of each column, 8 columns per group: sum · squared deviations · scale.
        // x0 y · x1 x · x2 g · x3 b (or 0) · x4 L · x5 ld
        lsl     x5, x5, #2
        movz    w9, #0x3727, lsl #16
        movk    w9, #0xC5AC
        dup     v30.4s, w9                    // eps = 1e-5f
        fmov    v31.4s, #1.0
        movz    w9, #0x3B80, lsl #16
        dup     v29.4s, w9                    // 1/256
        mov     x6, #0
1:      add     x7, x1, x6, lsl #2
        add     x8, x0, x6, lsl #2
        movi    v0.16b, #0
        movi    v1.16b, #0
        movi    v2.16b, #0
        movi    v3.16b, #0
        mov     x10, x7
        mov     x11, #128
2:      ld1     {v4.4s, v5.4s}, [x10], x5
        ld1     {v6.4s, v7.4s}, [x10], x5
        fadd    v0.4s, v0.4s, v4.4s
        fadd    v1.4s, v1.4s, v5.4s
        fadd    v2.4s, v2.4s, v6.4s
        fadd    v3.4s, v3.4s, v7.4s
        subs    x11, x11, #1
        b.ne    2b
        fadd    v0.4s, v0.4s, v2.4s
        fadd    v1.4s, v1.4s, v3.4s
        fmul    v16.4s, v0.4s, v29.4s         // mean (first estimate)
        fmul    v17.4s, v1.4s, v29.4s
        movi    v0.16b, #0
        movi    v1.16b, #0
        movi    v2.16b, #0
        movi    v3.16b, #0
        movi    v20.16b, #0
        movi    v21.16b, #0
        mov     x10, x7
        mov     x11, #128
3:      ld1     {v4.4s, v5.4s}, [x10], x5
        ld1     {v6.4s, v7.4s}, [x10], x5
        fsub    v4.4s, v4.4s, v16.4s
        fsub    v5.4s, v5.4s, v17.4s
        fsub    v6.4s, v6.4s, v16.4s
        fsub    v7.4s, v7.4s, v17.4s
        fadd    v20.4s, v20.4s, v4.4s         // the deviations' own sum: the mean's correction
        fadd    v21.4s, v21.4s, v5.4s
        fadd    v20.4s, v20.4s, v6.4s
        fadd    v21.4s, v21.4s, v7.4s
        fmla    v0.4s, v4.4s, v4.4s
        fmla    v1.4s, v5.4s, v5.4s
        fmla    v2.4s, v6.4s, v6.4s
        fmla    v3.4s, v7.4s, v7.4s
        subs    x11, x11, #1
        b.ne    3b
        fadd    v0.4s, v0.4s, v2.4s
        fadd    v1.4s, v1.4s, v3.4s
        fmul    v20.4s, v20.4s, v29.4s        // c = sum(d) / 256
        fmul    v21.4s, v21.4s, v29.4s
        fmul    v0.4s, v0.4s, v29.4s          // var = sum(d^2)/256 - c^2  (corrected two-pass)
        fmul    v1.4s, v1.4s, v29.4s
        fmls    v0.4s, v20.4s, v20.4s
        fmls    v1.4s, v21.4s, v21.4s
        fadd    v0.4s, v0.4s, v30.4s
        fadd    v1.4s, v1.4s, v30.4s
        fsqrt   v0.4s, v0.4s
        fsqrt   v1.4s, v1.4s
        fdiv    v18.4s, v31.4s, v0.4s         // 1 / sqrt(var + eps)
        fdiv    v19.4s, v31.4s, v1.4s
        mov     x10, x7
        mov     x12, x8
        mov     x13, x2
        mov     x14, x3
        mov     x11, #256
        cbz     x3, 5f
4:      ld1     {v4.4s, v5.4s}, [x10], x5
        ld1r    {v6.4s}, [x13], #4
        ld1r    {v7.4s}, [x14], #4
        fsub    v4.4s, v4.4s, v16.4s
        fsub    v5.4s, v5.4s, v17.4s
        fsub    v4.4s, v4.4s, v20.4s          // the correction c stays separate: fp32 cannot hold mean + c
        fsub    v5.4s, v5.4s, v21.4s
        fmul    v4.4s, v4.4s, v18.4s
        fmul    v5.4s, v5.4s, v19.4s
        fmul    v4.4s, v4.4s, v6.4s
        fmul    v5.4s, v5.4s, v6.4s
        fadd    v4.4s, v4.4s, v7.4s
        fadd    v5.4s, v5.4s, v7.4s
        st1     {v4.4s, v5.4s}, [x12], x5
        subs    x11, x11, #1
        b.ne    4b
        b       6f
5:      ld1     {v4.4s, v5.4s}, [x10], x5
        ld1r    {v6.4s}, [x13], #4
        fsub    v4.4s, v4.4s, v16.4s
        fsub    v5.4s, v5.4s, v17.4s
        fsub    v4.4s, v4.4s, v20.4s          // the correction c stays separate: fp32 cannot hold mean + c
        fsub    v5.4s, v5.4s, v21.4s
        fmul    v4.4s, v4.4s, v18.4s
        fmul    v5.4s, v5.4s, v19.4s
        fmul    v4.4s, v4.4s, v6.4s
        fmul    v5.4s, v5.4s, v6.4s
        st1     {v4.4s, v5.4s}, [x12], x5
        subs    x11, x11, #1
        b.ne    5b
6:      add     x6, x6, #8
        cmp     x6, x4
        b.lt    1b
        ret
