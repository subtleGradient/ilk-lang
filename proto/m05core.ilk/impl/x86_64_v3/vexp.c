/* column vexp, 4-lane AVX2 instantiation. */
#ifndef M05_VEC_V3
#define M05_VEC_V3
#define M05_VW 4
#define M05_F(x) m05_v3_##x
#define M05_ATTR __attribute__((target("avx2")))
#include "_vec.h"
#undef M05_VW
#undef M05_F
#undef M05_ATTR
#endif

__attribute__((target("avx2"))) void ilk_vexp__x86_64_v3(int32_t *w, const float *x, long n) {
    m05_v3_exp_array((double *)w, x, n);
}
