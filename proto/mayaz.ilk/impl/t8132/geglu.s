// geglu: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/geglu.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_geglu__t8132
.p2align 6
_ilk_geglu__t8132:
        // g = gelu(gu[0:384]) * gu[384:768], 4 columns per step (GELUV: erf by A&S 7.1.26)
        // x0 g · x1 gu · x2 L · x3 ld
        EXP_SETUP 9f, x9
        GELU_SETUP 8f, x9
        lsl     x3, x3, #2
        mov     x10, #384
        mul     x10, x10, x3
        mov     x4, #0
1:      mul     x5, x4, x3
        add     x6, x1, x5
        add     x7, x6, x10
        add     x8, x0, x5
        mov     x11, #0
2:      ld1     {v0.4s}, [x6], #16
        ld1     {v1.4s}, [x7], #16
        GELUV   v0, v0
        fmul    v0.4s, v0.4s, v1.4s
        st1     {v0.4s}, [x8], #16
        add     x11, x11, #4
        cmp     x11, x2
        b.lt    2b
        add     x4, x4, #1
        cmp     x4, #384
        b.lt    1b
        ret
9:
        EXP_TABLE
8:
        GELU_TABLE
