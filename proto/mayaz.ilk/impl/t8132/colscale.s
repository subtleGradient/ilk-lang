// colscale: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/colscale.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_colscale__t8132
.p2align 6
_ilk_colscale__t8132:
        // 16 columns per step; x0 y · x1 r · x2 R · x3 L · x4 ld
        lsl     x4, x4, #2
        mov     x5, #0
1:      mul     x6, x5, x4
        add     x6, x0, x6
        mov     x7, x1
        mov     x8, #0
2:      ld1     {v0.4s, v1.4s, v2.4s, v3.4s}, [x6]
        ld1     {v4.4s, v5.4s, v6.4s, v7.4s}, [x7], #64
        fmul    v0.4s, v0.4s, v4.4s
        fmul    v1.4s, v1.4s, v5.4s
        fmul    v2.4s, v2.4s, v6.4s
        fmul    v3.4s, v3.4s, v7.4s
        st1     {v0.4s, v1.4s, v2.4s, v3.4s}, [x6], #64
        add     x8, x8, #16
        cmp     x8, x3
        b.lt    2b
        add     x5, x5, #1
        cmp     x5, x2
        b.lt    1b
        ret
