/* column proj, 4-lane AVX2 instantiation of the c99 tier's _vec.h. No FMA (-ffp-contract=off). */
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

int ilk_proj__x86_64_v3(void *job) { return m05_run((m05_job *)job, 4, m05_v3_rep); }
