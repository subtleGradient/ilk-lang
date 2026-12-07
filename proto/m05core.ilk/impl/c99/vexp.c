/* column vexp: the kernel's vector exp on n inputs, 2 lanes. */
#ifndef M05_VEC_C99
#define M05_VEC_C99
#define M05_VW 2
#define M05_F(x) m05_c99_##x
#define M05_ATTR
#include "_vec.h"
#undef M05_VW
#undef M05_F
#undef M05_ATTR
#endif

void ilk_vexp__c99(int32_t *w, const float *x, long n) { m05_c99_exp_array((double *)w, x, n); }
