Standard Arm64 assembly, one instruction per line. Only the forms below exist,
spelled exactly so (spaces, commas, `#`). No blank lines, no indentation. Labels are L1, L2.. from the top, only if used.
`x0`..`x30` 64-bit registers; `w0`..`w30` their low 32 bits; `xzr`/`wzr` always zero; `sp` stack pointer; `v0`..`v31` vectors.

    mov x0, #5                 x0 = 5 (0..65535)
    mov x0, x1                 x0 = x1
    add x0, x1, x2             x0 = x1 + x2      also: sub
    add x0, x1, x2, lsl #3     x0 = x1 + x2*8    also: sub
    add x0, x1, #7             x0 = x1 + 7 (0..4095)   also: sub
    mul x0, x1, x2             x0 = x1 * x2
    lsl x0, x1, #3             shift left; lsr = shift right
    cmp x0, x1                 compare (also cmp x0, #7); then use a condition:
    csel x0, x1, x2, gt        x0 = x1 if the condition holds, else x2
    b.lt L1                    go to L1 if the condition holds
                               signed: eq ne lt le gt ge   unsigned: cc(<) ls(<=) hi(>) cs(>=)
    cbz x0, L1                 go to L1 if x0 is 0; cbnz = if it is not 0 (x registers only)
    b L1                       go to L1
    ret                        return
    L1:                        a label, alone on its line

    ldr x0, [x1, #8]           load 8 bytes from address x1+8; `ldr x0, [x1]` from x1; str stores
    ldrb w0, [x1, #1]          load 1 byte, rest of x0 becomes 0; strb stores
    ldp x0, x1, [x2, #16]      load 16 bytes into two registers; stp stores
    ld1 {v0.16b}, [x1]         load 16 bytes into a vector; st1 stores
    movi v0.4s, #9             four 32-bit integers, all 9 (0..255)
    movi v0.16b, #0            all 16 bytes 0
    adr x0, L1                 x0 = address of label L1
    svc #0                     Linux system call
    .word 0x6c6c6548           4 bytes of data
    // text                    a comment

Generated lines. The checker rewrites what is between `.gen` and `.endgen`:

    .gen ascii id="msg" text="Hi\n"          the bytes of the text
    .endgen
    .gen movzlen reg="x2" ref="msg"          mov x2, #(length of the text with id msg)
    .endgen

There is no `ldr x0, [x1], #8` and no `w` arithmetic: add to the address separately.
