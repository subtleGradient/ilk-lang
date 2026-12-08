/* the 4-lane AVX2 instantiation of ../c99/_vexp.h, once per translation unit */
#ifndef ILK_VEXP4_H
#define ILK_VEXP4_H
#define ILK_VW 4
#define ILK_F(x) ilkv4_##x
#define ILK_ATTR __attribute__((target("avx2")))
#include "../c99/_vexp.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif
