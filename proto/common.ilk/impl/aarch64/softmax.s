// softmax: the aarch64 tier (AArch64, NEON only). The contract is in ../../spec.ilk.
.include "_neon.inc"
CELL ilk_softmax__aarch64
        // 16 columns per group (a 64-byte half of a 128-byte line per row): max · exp and sum; then r = 1/sum.
        // The sum is in double: in float32 its error grows with M, 35 times the tolerance when one key dominates 576
        // x0 s · x1 r · x2 M · x3 L · x4 ld
        cbz     x2, 7f                        // M = 0 or L = 0: nothing to do (counsel F9)
        cbz     x3, 7f
        stp     d8, d9, [sp, #-64]!
        stp     d10, d11, [sp, #16]
        stp     d12, d13, [sp, #32]
        stp     d14, d15, [sp, #48]
        EXP_SETUP 9f, x9
        lsl     x4, x4, #2
        mov     x5, #0
1:      add     x6, x0, x5, lsl #2
        mov     x7, x6
        ld1     {v28.4s, v29.4s, v30.4s, v31.4s}, [x7], x4
        subs    x8, x2, #1
        b.eq    3f
2:      ld1     {v0.4s, v1.4s, v2.4s, v3.4s}, [x7], x4
        fmax    v28.4s, v28.4s, v0.4s
        fmax    v29.4s, v29.4s, v1.4s
        fmax    v30.4s, v30.4s, v2.4s
        fmax    v31.4s, v31.4s, v3.4s
        subs    x8, x8, #1
        b.ne    2b
3:      movi    v8.16b, #0
        movi    v9.16b, #0
        movi    v10.16b, #0
        movi    v11.16b, #0
        movi    v12.16b, #0
        movi    v13.16b, #0
        movi    v14.16b, #0
        movi    v15.16b, #0
        mov     x7, x6
        mov     x8, x2
4:      ld1     {v0.4s, v1.4s, v2.4s, v3.4s}, [x7]
        fsub    v0.4s, v0.4s, v28.4s
        fsub    v1.4s, v1.4s, v29.4s
        fsub    v2.4s, v2.4s, v30.4s
        fsub    v3.4s, v3.4s, v31.4s
        EXPV    v0, v4, v5, v6
        EXPV    v1, v4, v5, v6
        EXPV    v2, v4, v5, v6
        EXPV    v3, v4, v5, v6
        fcvtl   v4.2d, v0.2s
        fcvtl2  v5.2d, v0.4s
        fadd    v8.2d, v8.2d, v4.2d
        fadd    v9.2d, v9.2d, v5.2d
        fcvtl   v4.2d, v1.2s
        fcvtl2  v5.2d, v1.4s
        fadd    v10.2d, v10.2d, v4.2d
        fadd    v11.2d, v11.2d, v5.2d
        fcvtl   v4.2d, v2.2s
        fcvtl2  v5.2d, v2.4s
        fadd    v12.2d, v12.2d, v4.2d
        fadd    v13.2d, v13.2d, v5.2d
        fcvtl   v4.2d, v3.2s
        fcvtl2  v5.2d, v3.4s
        fadd    v14.2d, v14.2d, v4.2d
        fadd    v15.2d, v15.2d, v5.2d
        st1     {v0.4s, v1.4s, v2.4s, v3.4s}, [x7], x4
        subs    x8, x8, #1
        b.ne    4b
        fcvtl   v4.2d, v25.2s
        fdiv    v8.2d, v4.2d, v8.2d
        fdiv    v9.2d, v4.2d, v9.2d
        fdiv    v10.2d, v4.2d, v10.2d
        fdiv    v11.2d, v4.2d, v11.2d
        fdiv    v12.2d, v4.2d, v12.2d
        fdiv    v13.2d, v4.2d, v13.2d
        fdiv    v14.2d, v4.2d, v14.2d
        fdiv    v15.2d, v4.2d, v15.2d
        fcvtn   v8.2s, v8.2d
        fcvtn2  v8.4s, v9.2d
        fcvtn   v9.2s, v10.2d
        fcvtn2  v9.4s, v11.2d
        fcvtn   v10.2s, v12.2d
        fcvtn2  v10.4s, v13.2d
        fcvtn   v11.2s, v14.2d
        fcvtn2  v11.4s, v15.2d
        add     x7, x1, x5, lsl #2
        st1     {v8.4s, v9.4s, v10.4s, v11.4s}, [x7]
        add     x5, x5, #16
        cmp     x5, x3
        b.lt    1b
        ldp     d14, d15, [sp, #48]
        ldp     d12, d13, [sp, #32]
        ldp     d10, d11, [sp, #16]
        ldp     d8, d9, [sp], #64
7:      ret
9:
        EXP_TABLE
ENDCELL ilk_softmax__aarch64
