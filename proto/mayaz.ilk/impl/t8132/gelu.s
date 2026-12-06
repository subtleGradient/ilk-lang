// gelu: the M4 tier (AArch64, NEON and AMX; macOS, Mach-O). The code is ../t8103/gelu.s's; the
// contract is in ../../spec.ilk. Mach-O names carry a leading underscore and take no .type or .size.
.include "_prelude.inc"
.text
.globl _ilk_gelu__t8132
.p2align 6
_ilk_gelu__t8132:
        cbz     x2, 2f                        // n = 0: nothing to do (counsel F3)
        EXP_SETUP 9f, x9
        GELU_SETUP 8f, x9
1:      ld1     {v0.4s}, [x1], #16
        GELUV   v0, v0
        st1     {v0.4s}, [x0], #16
        subs    x2, x2, #4
        b.gt    1b
2:      ret
9:
        EXP_TABLE
8:
        GELU_TABLE
