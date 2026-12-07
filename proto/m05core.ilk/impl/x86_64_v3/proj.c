/* column proj, 4-lane AVX2 instantiation of the c99 tier's _vec.h. No FMA (-ffp-contract=off). */
#include "_vexp4.h"
#ifndef M05_VEC_V3
#define M05_VEC_V3
#define ILK_VW 4
#define ILK_F(x) ilkv4_##x
#define ILK_ATTR __attribute__((target("avx2")))
#include "_vec.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif

int ilk_proj__x86_64_v3(void *job) { return m05_run((m05_job *)job, 4, ilkv4_rep); }
