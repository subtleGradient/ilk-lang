This is an AArch64 routine, `long`-argument C ABI, and its contract.

    colscale(float *y /*x0*/, const float *r /*x1*/, long R /*x2*/, long L /*x3*/, long ld /*x4*/)
    finish the softmax on the small side: scale each query's mixed values by its 1/sum
    law:  y[:R, :L] = y[:R, :L] * r[None, :L]       (y is R rows of ld floats, updated in place)
    leaf; reads r; rewrites y in place; no syscalls, no globals
    precondition: ld >= ceil16(L); columns up to ceil16(L) may be rewritten

         lsl  x4, x4, #2
         mov  x5, #0
    1:   mul  x6, x5, x4
         add  x6, x0, x6
         mov  x7, x1
         mov  x8, #0
    2:   ld1  {v0.4s-v3.4s}, [x6]
         ld1  {v4.4s-v7.4s}, [x7], #64
         fmul v0.4s, v0.4s, v4.4s
         fmul v1.4s, v1.4s, v5.4s
         fmul v2.4s, v2.4s, v6.4s
         fmul v3.4s, v3.4s, v7.4s
         st1  {v0.4s-v3.4s}, [x6], #64
         add  x8, x8, #16
         cmp  x8, x3
         b.lt 2b
         add  x5, x5, #1
         cmp  x5, x2
         b.lt 1b
         ret
