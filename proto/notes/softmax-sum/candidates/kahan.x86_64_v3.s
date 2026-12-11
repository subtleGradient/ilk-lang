# softmax: a candidate that was not taken (Kahan's sum in float32; bench.py): the x86-64-v3 tier (AVX2 and FMA). The contract is in ../../spec.ilk.
.intel_syntax noprefix
.include "_prelude.inc"
.text
.globl ilk_softmax__x86_64_v3
.type ilk_softmax__x86_64_v3, @function
.p2align 6
ilk_softmax__x86_64_v3:
        # 16 columns per group (two ymm, masked to the columns below L): max · exp and sum · r = 1/sum
        # rdi s · rsi r · rdx M · rcx L · r8 ld · r9 first column · r10 the group's column · rax r11 rows
        test    rdx, rdx                    # M = 0 or L = 0: nothing to do
        jle     9f
        test    rcx, rcx
        jle     9f
        FRAME_ENTER
        EXP_SETUP
        LANES_SETUP
        shl     r8, 2
        xor     r9d, r9d
1:      mov     rax, rcx
        sub     rax, r9
        LEFT    ymm12, rax
        vpcmpgtd ymm13, ymm12, [rsp + 32 * K_IDX8]
        vpcmpgtd ymm12, ymm12, [rsp + 32 * K_IDX]
        lea     r10, [rdi + r9 * 4]
        vmaskmovps ymm2, ymm12, [r10]       # the column maxima, from row 0 on
        vmaskmovps ymm3, ymm13, [r10 + 32]
        mov     rax, r10
        mov     r11, rdx
        dec     r11
        jz      3f
2:      add     rax, r8
        vmaskmovps ymm0, ymm12, [rax]
        vmaskmovps ymm1, ymm13, [rax + 32]
        vmaxps  ymm2, ymm2, ymm0
        vmaxps  ymm3, ymm3, ymm1
        dec     r11
        jnz     2b
3:      vxorps  ymm4, ymm4, ymm4            # sums, in row order
        vxorps  ymm5, ymm5, ymm5
        vxorps  ymm14, ymm14, ymm14
        vxorps  ymm15, ymm15, ymm15
        mov     rax, r10
        mov     r11, rdx
4:      vmaskmovps ymm0, ymm12, [rax]
        vmaskmovps ymm1, ymm13, [rax + 32]
        vsubps  ymm0, ymm0, ymm2
        vsubps  ymm1, ymm1, ymm3
        EXP     ymm0, ymm6, ymm7, ymm8
        EXP     ymm1, ymm9, ymm10, ymm11
        vsubps  ymm6, ymm0, ymm14
        vaddps  ymm7, ymm4, ymm6
        vsubps  ymm14, ymm7, ymm4
        vsubps  ymm14, ymm14, ymm6
        vmovaps ymm4, ymm7
        vsubps  ymm6, ymm1, ymm15
        vaddps  ymm7, ymm5, ymm6
        vsubps  ymm15, ymm7, ymm5
        vsubps  ymm15, ymm15, ymm6
        vmovaps ymm5, ymm7
        vmaskmovps [rax], ymm12, ymm0
        vmaskmovps [rax + 32], ymm13, ymm1
        add     rax, r8
        dec     r11
        jnz     4b
        vmovaps ymm0, [rsp + 32 * K_ONE]
        vdivps  ymm4, ymm0, ymm4
        vdivps  ymm5, ymm0, ymm5
        lea     rax, [rsi + r9 * 4]
        vmaskmovps [rax], ymm12, ymm4
        vmaskmovps [rax + 32], ymm13, ymm5
        add     r9, 16
        cmp     r9, rcx
        jl      1b
        vzeroupper
        FRAME_LEAVE
9:      ret
.size ilk_softmax__x86_64_v3, .-ilk_softmax__x86_64_v3
.att_syntax prefix
