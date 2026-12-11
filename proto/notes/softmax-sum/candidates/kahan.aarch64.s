// softmax: a candidate that was not taken (Kahan's sum in float32; bench.py): the aarch64 tier (AArch64, NEON only). The contract is in ../../spec.ilk.
.include "_neon.inc"
CELL ilk_softmax__aarch64
        // 16 columns per group (a 64-byte half of a 128-byte line per row): max · exp and sum; then r = 1/sum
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
        fsub    v4.4s, v0.4s, v12.4s
        fadd    v5.4s, v8.4s, v4.4s
        fsub    v12.4s, v5.4s, v8.4s
        fsub    v12.4s, v12.4s, v4.4s
        mov     v8.16b, v5.16b
        fsub    v4.4s, v1.4s, v13.4s
        fadd    v5.4s, v9.4s, v4.4s
        fsub    v13.4s, v5.4s, v9.4s
        fsub    v13.4s, v13.4s, v4.4s
        mov     v9.16b, v5.16b
        fsub    v4.4s, v2.4s, v14.4s
        fadd    v5.4s, v10.4s, v4.4s
        fsub    v14.4s, v5.4s, v10.4s
        fsub    v14.4s, v14.4s, v4.4s
        mov     v10.16b, v5.16b
        fsub    v4.4s, v3.4s, v15.4s
        fadd    v5.4s, v11.4s, v4.4s
        fsub    v15.4s, v5.4s, v11.4s
        fsub    v15.4s, v15.4s, v4.4s
        mov     v11.16b, v5.16b
        st1     {v0.4s, v1.4s, v2.4s, v3.4s}, [x7], x4
        subs    x8, x8, #1
        b.ne    4b
        fdiv    v8.4s, v25.4s, v8.4s
        fdiv    v9.4s, v25.4s, v9.4s
        fdiv    v10.4s, v25.4s, v10.4s
        fdiv    v11.4s, v25.4s, v11.4s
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
