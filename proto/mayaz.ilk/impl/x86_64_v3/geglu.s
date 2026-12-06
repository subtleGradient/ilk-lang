# geglu: the x86-64-v3 tier (AVX2 and FMA). The contract is in ../../spec.ilk.
.intel_syntax noprefix
.include "_prelude.inc"
.text
.globl ilk_geglu__x86_64_v3
.type ilk_geglu__x86_64_v3, @function
.p2align 6
ilk_geglu__x86_64_v3:
        # g[j] = gelu(gu[j]) * gu[j + 384] for the 384 rows, 8 columns per step, the last step masked to L.
        # Subnormals count as zero (MXCSR_FAST): GELU's negative tail is t exp(-z^2) times 0.5 a, below FLT_MIN.
        # rdi g · rsi gu · rdx L · rcx ld · r8 j · r9 column · r10 bytes from row j to row j + 384 · r11 row j
        test    rdx, rdx
        jle     9f
        FRAME_ENTER
        EXP_SETUP
        GELU_SETUP
        LANES_SETUP
        MXCSR_FAST 32*K_TMP+16
        shl     rcx, 2
        mov     r10, rcx
        imul    r10, r10, 384
        xor     r8d, r8d
1:      mov     r11, r8
        imul    r11, rcx
        xor     r9d, r9d
2:      mov     rax, rdx
        sub     rax, r9
        LEFT    ymm12, rax
        vpcmpgtd ymm12, ymm12, [rsp + 32 * K_IDX]
        lea     rax, [rsi + r11]
        vmaskmovps ymm0, ymm12, [rax + r9 * 4]
        add     rax, r10
        vmaskmovps ymm9, ymm12, [rax + r9 * 4]
        GELU    ymm0, ymm0, ymm1, ymm2, ymm3, ymm4, ymm5, ymm6
        vmulps  ymm0, ymm0, ymm9
        lea     rax, [rdi + r11]
        vmaskmovps [rax + r9 * 4], ymm12, ymm0
        add     r9, 8
        cmp     r9, rdx
        jl      2b
        inc     r8
        cmp     r8, 384
        jl      1b
        vzeroupper
        MXCSR_RESTORE 32*K_TMP+16
        FRAME_LEAVE
9:      ret
.size ilk_geglu__x86_64_v3, .-ilk_geglu__x86_64_v3
.att_syntax prefix
