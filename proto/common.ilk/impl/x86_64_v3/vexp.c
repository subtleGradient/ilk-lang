/* column vexp, 4-lane AVX2 instantiation. No FMA (-ffp-contract=off). */
#include "_vexp4.h"

__attribute__((target("avx2"))) void ilk_vexp__x86_64_v3(int32_t *w, const float *x, long n) {
    ilkv4_exp_array((double *)w, x, n);
}
