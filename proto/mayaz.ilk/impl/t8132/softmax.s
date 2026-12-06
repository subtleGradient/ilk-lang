// softmax: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/softmax.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_softmax__t8132
.p2align 6
_ilk_softmax__t8132:
        // 16 columns per group (a 64-byte half of a 128-byte line per row): max · exp and sum; then r = 1/sum
        // x0 s · x1 r · x2 M · x3 L · x4 ld
        cbz     x2, 7f                        // M = 0 or L = 0: nothing to do (counsel F9)
        cbz     x3, 7f
        stp     d8, d9, [sp, #-32]!
        stp     d10, d11, [sp, #16]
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
        fadd    v8.4s, v8.4s, v0.4s
        fadd    v9.4s, v9.4s, v1.4s
        fadd    v10.4s, v10.4s, v2.4s
        fadd    v11.4s, v11.4s, v3.4s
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
        ldp     d10, d11, [sp, #16]
        ldp     d8, d9, [sp], #32
7:      ret
9:
        EXP_TABLE
