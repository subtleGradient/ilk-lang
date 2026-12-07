/* the 4-lane AVX2 instantiation, once per translation unit */
#ifndef M04_VEC_V3
#define M04_VEC_V3
#define M05_VW 4
#define M05_F(x) m04_v3_##x
#define M05_ATTR __attribute__((target("avx2")))
#include "../c99/_m04vec.h"
#undef M05_VW
#undef M05_F
#undef M05_ATTR
#endif
