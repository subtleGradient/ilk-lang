/* the 4-lane AVX2 instantiation, once per translation unit */
#include "_vexp4.h"
#ifndef M04_VEC_V3
#define M04_VEC_V3
#define ILK_VW 4
#define ILK_F(x) ilkv4_##x
#define ILK_ATTR __attribute__((target("avx2")))
#include "../c99/_m04vec.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif
