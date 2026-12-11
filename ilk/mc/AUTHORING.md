Standard Arm64 assembly, one instruction per line, between `<ilk-mc ...>` and `</ilk-mc>`. `ilk fmt` reads the file, names every line it
can't read with the nearest line that it can, and otherwise rewrites the file: it adds header lines at the top, renames labels to `L1`, `L2`, ...
and turns `// comments` into `<ilk-note>` lines. Leave the header alone, and read the file again before you edit it.

`x0`..`x30` are 64-bit registers and `w0`..`w30` their low 32 bits: `w0` and `x0` are one register, and writing `w0` clears the upper half of `x0`. `xzr`/`wzr` are always zero,
`sp` is the stack pointer, `v0`..`v31` are vectors. Where `x` is shown for arithmetic, `w` works too, if all registers of the line are `w`.

    add x0, x1, #1   // text    a comment
    mov x0, #5                  x0 = 5 (one 16-bit piece; `movk x0, #1, lsl #16` sets the next piece). Also mov x0, x1
    add x0, x1, x2              x0 = x1 + x2             also: sub, and, orr, eor, mul, udiv, sdiv (udiv: unsigned)
    add x0, x1, #7              x0 = x1 + 7 (0..4095)    also: sub
    add x0, x1, x2, lsl #3      x0 = x1 + x2*8           also: sub, and, orr, eor
    msub x0, x1, x2, x3         x0 = x3 - x1*x2          madd: x0 = x3 + x1*x2
    and x0, x1, #0xff           keep some bits: the number is one run of 1 bits. Also orr, eor
    lsl x0, x1, #3              shift left               lsr: right, asr: right with the sign. Also lsl x0, x1, x2
    neg x0, x1                  x0 = -x1                 mvn: flip all bits
    cmp x0, x1                  compare (also cmp x0, #7, and tst x0, #1), then use a condition:
    b.lt name                   go to the line `name:`   signed: eq ne lt le gt ge   unsigned: lo ls hi hs
    csel x0, x1, x2, gt         x0 = x1 if the condition holds, else x2
    cset x0, eq                 x0 = 1 if the condition holds, else 0
    cbz x0, name                go if x0 is 0            cbnz: if it is not 0
    tbz w0, #3, name            go if bit 3 is 0         tbnz: if it is 1
    b name                      go
    ret                         return
    name:                       a label

    ldr x0, [x1, #8]            load 8 bytes (a w register: 4) from address x1 + 8. str stores
    ldrb w0, [x1]               load 1 byte, the rest of x0 becomes 0. strb stores. ldrh, strh: 2 bytes
    ldrsw x0, [x1]              load 4 bytes and extend the sign
    ldr x0, [x1], #8            load from x1, then add 8 to x1. Also str, ldrb, strb (then #1)
    ldr x0, [x1, x2, lsl #3]    load from x1 + x2*8. For bytes: ldrb w0, [x1, x2]
    ldp x0, x1, [x2]            load 16 bytes into two registers. stp stores
    ld1 {v0.16b}, [x1]          load 16 bytes into a vector. st1 stores
    movi v0.4s, #9              four 32-bit integers, all 9 (0..255)
    adr x0, name                x0 = the address of the line `name:`
    .word 0x6c6c6548            4 bytes of data

A function returns with `ret`. It calls nothing, and keeps `x18`..`x30`, `sp` and `v8`..`v15` as they were.
