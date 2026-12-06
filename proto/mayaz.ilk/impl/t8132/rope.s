// rope: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/rope.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_rope__t8132
.p2align 6
_ilk_rope__t8132:
        // rotate-half RoPE on 8 heads (q 0-3, k 4-7) of 64 rows, pairs (d, d+32), 8 columns per step
        // x0 x · x1 cs · x2 sn · x3 L · x4 ld
        lsl     x4, x4, #2
        mov     x6, #0
1:      mov     x7, #0
2:      add     x8, x7, x6, lsl #6
        mul     x8, x8, x4
        add     x8, x8, x0                    // row h*64+d
        add     x9, x8, x4, lsl #5            // row h*64+d+32
        mul     x10, x7, x4
        add     x11, x1, x10                  // cs row d
        add     x10, x2, x10                  // sn row d
        mov     x12, #0
3:      ld1     {v0.4s, v1.4s}, [x8]
        ld1     {v2.4s, v3.4s}, [x9]
        ld1     {v4.4s, v5.4s}, [x11], #32
        ld1     {v6.4s, v7.4s}, [x10], #32
        fmul    v16.4s, v0.4s, v4.4s
        fmul    v17.4s, v1.4s, v5.4s
        fmls    v16.4s, v2.4s, v6.4s
        fmls    v17.4s, v3.4s, v7.4s
        fmul    v18.4s, v2.4s, v4.4s
        fmul    v19.4s, v3.4s, v5.4s
        fmla    v18.4s, v0.4s, v6.4s
        fmla    v19.4s, v1.4s, v7.4s
        st1     {v16.4s, v17.4s}, [x8], #32
        st1     {v18.4s, v19.4s}, [x9], #32
        add     x12, x12, #8
        cmp     x12, x3
        b.lt    3b
        add     x7, x7, #1
        cmp     x7, #32
        b.lt    2b
        add     x6, x6, #1
        cmp     x6, #8
        b.lt    1b
        ret
