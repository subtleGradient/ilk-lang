# gelu: the x86-64-v3 tier (AVX2 and FMA). The contract is in ../../spec.ilk.
.intel_syntax noprefix
.include "_prelude.inc"
.text
.globl ilk_gelu__x86_64_v3
.type ilk_gelu__x86_64_v3, @function
.p2align 6
ilk_gelu__x86_64_v3:
        # 8 elements per step, the last step masked to the elements below n. Subnormals count as zero, as in geglu.
        # rdi y · rsi x · rdx n · r9 i
        test    rdx, rdx
        jle     9f
        FRAME_ENTER
        EXP_SETUP
        GELU_SETUP
        LANES_SETUP
        MXCSR_FAST 32*K_TMP+16
        xor     r9d, r9d
1:      mov     rax, rdx
        sub     rax, r9
        LEFT    ymm12, rax
        vpcmpgtd ymm12, ymm12, [rsp + 32 * K_IDX]
        vmaskmovps ymm0, ymm12, [rsi + r9 * 4]
        GELU    ymm0, ymm0, ymm1, ymm2, ymm3, ymm4, ymm5, ymm6
        vmaskmovps [rdi + r9 * 4], ymm12, ymm0
        add     r9, 8
        cmp     r9, rdx
        jl      1b
        vzeroupper
        MXCSR_RESTORE 32*K_TMP+16
        FRAME_LEAVE
9:      ret
.size ilk_gelu__x86_64_v3, .-ilk_gelu__x86_64_v3
.att_syntax prefix
