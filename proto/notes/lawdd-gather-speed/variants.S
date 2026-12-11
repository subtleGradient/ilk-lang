/* Faster shapes of dllm:gather tried while writing gather/aarch64 (2026-12-11), in the 34 admitted encodings. Evidence for
   .tasks/task-lawdd-gather-cell.md, not package cells. bench.c times them against C99 for every n in 1..64. */
.macro FN n
.p2align 6
#ifdef __APPLE__
.globl _\n
_\n:
#else
.globl \n
\n:
#endif
.endm
.macro COPYTOP
 mov x11,#0
21: cmp x11,x4
 b.ge 22f
 ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
 add x11,x11,#1
 b 21b
22:
.endm
.macro COPYBOT
 mov x11,#0
 cmp x11,x4
 b.ge 22f
21: ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
 add x11,x11,#1
 cmp x11,x4
 b.lt 21b
22:
.endm
.macro COPYBOT2 // two per iteration, then at most one
 mov x11,#0
 cmp x11,x15
 b.ge 22f
21: ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
 add x11,x11,#1
 ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
 add x11,x11,#1
 cmp x11,x15
 b.lt 21b
22: cmp x11,x4
 b.ge 23f
 ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
23:
.endm
.macro ADDR
 mul x8,x7,x6
 add x9,x0,x8,lsl #2
 mul x8,x7,x5
 add x10,x1,x8,lsl #2
.endm
.macro HEAD
 mov x7,#0
 cmp x7,x3
 b.ge 9f
 movi v0.4s,#0
 and x13,x4,#-4
 and x14,x6,#-4
 and x15,x4,#-2
1: ADDR
.endm
.macro TAIL
41: cmp x11,x6
 b.ge 42f
 str wzr,[x9,x11,lsl #2]
 add x11,x11,#1
 b 41b
42:
.endm
.macro NEXT
 add x7,x7,#1
 cmp x7,x3
 b.lt 1b
9: ret
.endm
.macro ZTOP
 add x8,x9,x13,lsl #2
 mov x11,x13
31: cmp x11,x14
 b.ge 32f
 st1 {v0.4s},[x8],#16
 add x11,x11,#4
 b 31b
32:
.endm
.macro ZBOT
 add x8,x9,x13,lsl #2
 mov x11,x13
 cmp x11,x14
 b.ge 32f
31: st1 {v0.4s},[x8],#16
 add x11,x11,#4
 cmp x11,x14
 b.lt 31b
32:
.endm
.macro ZBOT2 // two vectors per iteration; may overshoot? no: x11+8<=x14, then one
 add x8,x9,x13,lsl #2
 mov x11,x13
 cmp x11,x16
 b.ge 32f
31: st1 {v0.4s},[x8],#16
 st1 {v0.4s},[x8],#16
 add x11,x11,#8
 cmp x11,x16
 b.lt 31b
32: cmp x11,x14
 b.ge 33f
 st1 {v0.4s},[x8],#16
 add x11,x11,#4
33:
.endm
.macro COPY4 // four per iteration, then one at a time
 mov x11,#0
 cmp x11,x13
 b.ge 22f
21:
.rept 4
 ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
 add x11,x11,#1
.endr
 cmp x11,x13
 b.lt 21b
22: cmp x11,x4
 b.ge 23f
24: ldr w12,[x2,x11,lsl #2]
 ldr w12,[x10,x12,lsl #2]
 str w12,[x9,x11,lsl #2]
 add x11,x11,#1
 cmp x11,x4
 b.lt 24b
23:
.endm
.text
FN A_top
 HEAD
 ZTOP
 TAIL
 COPYTOP
 NEXT
FN B_bot
 HEAD
 ZBOT
 TAIL
 COPYBOT
 NEXT
FN C_bot_copy2
 HEAD
 ZBOT
 TAIL
 COPYBOT2
 NEXT
FN D_bot2_copy2
 mov x7,#0
 cmp x7,x3
 b.ge 9f
 movi v0.4s,#0
 and x13,x4,#-4
 and x14,x6,#-4
 and x15,x4,#-2
 sub x16,x14,x13,uxtx
 and x16,x16,#-8
 add x16,x16,x13
1: ADDR
 ZBOT2
 TAIL
 COPYBOT2
 NEXT
FN E_bot2_copy1
 mov x7,#0
 cmp x7,x3
 b.ge 9f
 movi v0.4s,#0
 and x13,x4,#-4
 and x14,x6,#-4
 sub x16,x14,x13,uxtx
 and x16,x16,#-8
 add x16,x16,x13
1: ADDR
 ZBOT2
 TAIL
 COPYBOT
 NEXT
FN F_bot2_copy4
 mov x7,#0
 cmp x7,x3
 b.ge 9f
 movi v0.4s,#0
 and x13,x4,#-4
 and x14,x6,#-4
 and x15,x4,#-2
 sub x16,x14,x13,uxtx
 and x16,x16,#-8
 add x16,x16,x13
1: ADDR
 ZBOT2
 TAIL
 COPY4
 NEXT
FN G_D_nomul
 mov x7,#0
 cmp x7,x3
 b.ge 9f
 movi v0.4s,#0
 and x13,x4,#-4
 and x14,x6,#-4
 and x15,x4,#-2
 sub x16,x14,x13,uxtx
 and x16,x16,#-8
 add x16,x16,x13
 mov x9,x0
 mov x10,x1
1:
 ZBOT2
 TAIL
 COPYBOT2
 add x9,x9,x6,lsl #2
 add x10,x10,x5,lsl #2
 NEXT
