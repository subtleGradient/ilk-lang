/* the 2-lane instantiation of _vexp.h, once per translation unit */
#ifndef ILK_VEXP2_H
#define ILK_VEXP2_H
#define ILK_VW 2
#define ILK_F(x) ilkv2_##x
#define ILK_ATTR
#include "_vexp.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif
