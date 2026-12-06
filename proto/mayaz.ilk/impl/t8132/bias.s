// bias: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/bias.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_bias__t8132
.p2align 6
_ilk_bias__t8132:
        // additive masks, 4 columns per step: bg (global) and bl (local, |dpos| <= 64); 0 = may meet, -inf = may not
        // x0 bg · x1 bl · x2 pos · x3 seg · x4 L · x5 Lq · x6 ld. Padded copies (pos 0, seg -1 beyond L) on the stack.
        lsl     x11, x6, #2                   // row bytes
        lsl     x6, x5, #3
        add     x6, x6, #15
        and     x6, x6, #-16
        sub     sp, sp, x6
        mov     x7, sp
        add     x8, x7, x5, lsl #2
        mov     x9, #0
1:      cmp     x9, x4
        b.ge    2f
        ldr     w10, [x2, x9, lsl #2]
        str     w10, [x7, x9, lsl #2]
        ldr     w10, [x3, x9, lsl #2]
        str     w10, [x8, x9, lsl #2]
        b       3f
2:      str     wzr, [x7, x9, lsl #2]
        mov     w10, #-1
        str     w10, [x8, x9, lsl #2]
3:      add     x9, x9, #1
        cmp     x9, x5
        b.lt    1b
        movz    w10, #0xFF80, lsl #16
        dup     v31.4s, w10                   // -inf
        movi    v30.4s, #64
        movi    v29.4s, #0
        mov     w10, #1
        mov     v29.s[1], w10
        mov     w10, #2
        mov     v29.s[2], w10
        mov     w10, #3
        mov     v29.s[3], w10                 // 0 1 2 3
        movi    v28.4s, #4
        mov     x9, #0
4:      ldr     w10, [x8, x9, lsl #2]
        dup     v0.4s, w10                    // seg_m
        cmp     w10, #0
        csetm   w12, ge
        dup     v16.4s, w12                   // seg_m >= 0
        csetm   w12, eq
        dup     v17.4s, w12                   // seg_m == 0
        ldr     w10, [x7, x9, lsl #2]
        dup     v1.4s, w10                    // pos_m
        dup     v2.4s, w9                     // m
        mov     v3.16b, v29.16b               // l .. l+3
        mul     x12, x9, x11
        add     x13, x0, x12
        add     x14, x1, x12
        mov     x15, x7
        mov     x16, x8
        mov     x17, #0
5:      ld1     {v4.4s}, [x16], #16
        ld1     {v5.4s}, [x15], #16
        cmeq    v6.4s, v4.4s, #0
        cmeq    v7.4s, v4.4s, v0.4s
        orr     v6.16b, v6.16b, v7.16b
        orr     v6.16b, v6.16b, v17.16b
        cmge    v7.4s, v4.4s, #0
        and     v6.16b, v6.16b, v7.16b
        and     v6.16b, v6.16b, v16.16b
        cmeq    v7.4s, v3.4s, v2.4s           // eye
        orr     v6.16b, v6.16b, v7.16b        // global
        sub     v5.4s, v5.4s, v1.4s
        abs     v5.4s, v5.4s
        cmge    v5.4s, v30.4s, v5.4s
        orr     v5.16b, v5.16b, v7.16b
        and     v5.16b, v5.16b, v6.16b        // local
        bic     v6.16b, v31.16b, v6.16b
        bic     v5.16b, v31.16b, v5.16b
        st1     {v6.4s}, [x13], #16
        st1     {v5.4s}, [x14], #16
        add     v3.4s, v3.4s, v28.4s
        add     x17, x17, #4
        cmp     x17, x5
        b.lt    5b
        add     x9, x9, #1
        cmp     x9, x5
        b.lt    4b
        add     sp, sp, x6
        ret
