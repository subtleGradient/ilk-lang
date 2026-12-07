/* the 2-lane instantiation, once per translation unit */
#include "_vexp2.h"
#ifndef M04_VEC_C99
#define M04_VEC_C99
#define ILK_VW 2
#define ILK_F(x) ilkv2_##x
#define ILK_ATTR
#include "_m04vec.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif
