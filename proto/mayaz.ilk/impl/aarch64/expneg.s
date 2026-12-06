// expneg: the aarch64 tier (AArch64, NEON only). The contract is in ../../spec.ilk.
.include "_neon.inc"
CELL ilk_expneg__aarch64
        cbz     x2, 2f                        // n = 0: nothing to do (counsel F3)
        EXP_SETUP 9f, x9
1:      ld1     {v0.4s}, [x1], #16
        EXPV    v0, v1, v2, v3
        st1     {v0.4s}, [x0], #16
        subs    x2, x2, #4
        b.gt    1b
2:      ret
9:
        EXP_TABLE
ENDCELL ilk_expneg__aarch64
