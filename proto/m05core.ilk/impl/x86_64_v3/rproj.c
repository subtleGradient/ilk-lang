/* column rproj, 4-lane AVX2 instantiation of the c99 tier's _rvec.h. No FMA (-ffp-contract=off). */
#include "_vexp4.h"
#ifndef M05_RVEC_V3
#define M05_RVEC_V3
#define ILK_VW 4
#define ILK_F(x) ilkv4_##x
#define ILK_ATTR __attribute__((target("avx2")))
#include "_rvec.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif

int ilk_rproj__x86_64_v3(void *job) { return m05_rrun((m05_rjob *)job, 4, ilkv4_rblock, M05_RSCRATCH); }
