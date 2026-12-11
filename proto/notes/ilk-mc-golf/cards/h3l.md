Arm64 machine code, one instruction per line: OP, then operands separated by one space, destination first.
A number is glued to the register before it: `add a b7`. Extra spaces, commas, `#7` and blank lines are accepted too.
A register is one letter: a-z = registers 0-25, A-E = 26-30, F = always zero (or the stack pointer, in an address).
    a=0 b=1 c=2 d=3 e=4 f=5 g=6 h=7 i=8 j=9 k=10 l=11 m=12 n=13 o=14 p=15 q=16 r=17   (vectors use the same letters)
lowercase ops work on 64-bit registers, UPPERCASE on vectors of four 32-bit integers, Capitalised on four floats.
A label may have any name. The file is tidied when all tests pass (labels become G, H, I..).

    mov a5                     a = 5 (0..65535)
    mov a b                    a = b
    add a b c                  a = b + c      also: sub
    add a b c<<3               a = b + c*8    also: sub
    add a b7                   a = b + 7 (0..4095)   also: sub
    mul a b c                  a = b * c
    lsl a b3                   shift left; shr = shift right
    cmp a b                    compare (also cmp a7); then use a condition:
    sel a b c gt               a = b if the condition holds, else c
    if lt G                    go to G if the condition holds
                               signed: eq ne lt le gt ge   unsigned: cc(<) ls(<=) hi(>) cs(>=)
    if a G                     go to G if a is not 0; unless a G = if it is 0
    go G                       go to G
    ret                        return
    G:                         a label, alone on its line

    ldr a b8                   load 8 bytes from address b+8; `ldr a b` from b; str stores
    ldb a b1                   load 1 byte from b+1, rest of a becomes 0; stb stores
    ldp a b c16                load 16 bytes from c+16 into a and b; stp stores
    LD a b                     load 16 bytes from address b into vector a; ST stores
    MOV a9                     vector a = four 32-bit integers, all 9 (0..255)
    adr a G                    a = address of label G
    svc                        Linux system call
    .w 6c6c6548                4 bytes of data, 8 hex digits
    # text                     a comment, alone on its line

Generated lines. The checker rewrites what is between `.gen` and `.endgen`:

    .gen ascii id="msg" text="Hi\n"          the bytes of the text
    .endgen
    .gen movzlen reg="c" ref="msg"           mov c(length of the text with id msg)
    .endgen
