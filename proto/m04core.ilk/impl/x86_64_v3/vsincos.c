/* column vsincos, 4-lane AVX2 instantiation. */
#include "_v3.h"

__attribute__((target("avx2"))) void ilk_vsincos__x86_64_v3(int32_t *w, const float *x, long n) {
    m04_v3_sincos_array((double *)w, x, n);
}
