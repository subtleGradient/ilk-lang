/* the 2-lane instantiation, once per translation unit */
#ifndef M04_VEC_C99
#define M04_VEC_C99
#define M05_VW 2
#define M05_F(x) m04_c99_##x
#define M05_ATTR
#include "_m04vec.h"
#undef M05_VW
#undef M05_F
#undef M05_ATTR
#endif
