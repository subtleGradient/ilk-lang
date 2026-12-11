// Scratch drafts behind proto/notes/lawdd-retro-1.md: three dllm cells in the 34 admitted encodings only. Not package cells.
.text
.globl gather, mask, maskcols
.macro ENDC n
.size \n, .-\n
.endm
gather: // x0 y x1 x x2 cols x3 R x4 n x5 ldx x6 ldy
 mov x7,#0
 cmp x7,x3
 b.ge 9f
1: mul x8,x7,x6
 add x9,x0,x8,lsl #2
 mul x8,x7,x5
 add x10,x1,x8,lsl #2
 mov x11,#0
2: cmp x11,x4
 b.ge 3f
 ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
 add x11,x11,#1
 b 2b
3: cmp x11,x6
 b.ge 4f
 str wzr,[x9,x11,lsl #2]
 add x11,x11,#1
 b 3b
4: add x7,x7,#1
 cmp x7,x3
 b.lt 1b
9: ret
ENDC gather
mask: // x0 b x1 kb x2 qb x3 M x4 N x5 ld
 movz w6,#0xFF80,lsl #16
 dup v31.4s,w6
 and x7,x4,#-4
 mov x8,#0
 cmp x8,x3
 b.ge 9f
1: ldr w9,[x1,x8,lsl #2]
 dup v0.4s,w9
 lsl x9,x9,#32
 mul x10,x8,x5
 add x10,x0,x10,lsl #2
 mov x11,x10
 mov x12,x2
 mov x13,#0
2: cmp x13,x7
 b.ge 3f
 ld1 {v1.4s},[x12],#16
 cmge v1.4s,v1.4s,v0.4s
 bic v1.16b,v31.16b,v1.16b
 st1 {v1.4s},[x11],#16
 add x13,x13,#4
 b 2b
3: cmp x13,x4
 b.ge 4f
 ldr w14,[x2,x13,lsl #2]
 lsl x14,x14,#32
 cmp x9,x14
 csetm w14,gt
 and x14,x14,#0xFF800000
 str w14,[x10,x13,lsl #2]
 add x13,x13,#1
 b 3b
4: add x8,x8,#1
 cmp x8,x3
 b.lt 1b
9: ret
ENDC mask
maskcols: // x0 cols x1 x x2 L x3 lo x4 hi x5 mask x6 ld
 lsl x9,x5,#32
 mov x10,#0
 mov x7,x3
1: cmp x7,x4
 b.ge 3f
 ldr w8,[x1,x7,lsl #2]
 lsl x8,x8,#32
 cmp x8,x9
 b.ne 2f
 str w7,[x0,x10,lsl #2]
 add x10,x10,#1
2: add x7,x7,#1
 b 1b
3: sub x11,x4,x3,uxtx
 mov w8,#-1
4: cmp x10,x11
 b.ge 5f
 str w8,[x0,x10,lsl #2]
 add x10,x10,#1
 b 4b
5: ret
ENDC maskcols
