/* column rprep, 4-lane AVX2 instantiation of the c99 tier's _rprepvec.h. No FMA (-ffp-contract=off). */
#include "_vexp4.h"
#ifndef M05_PVEC_V3
#define M05_PVEC_V3
#define ILK_VW 4
#define ILK_F(x) ilkv4_##x
#define ILK_ATTR __attribute__((target("avx2")))
#include "_rprepvec.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif

int ilk_rprep__x86_64_v3(void *job) { return m05_prep((m05_pjob *)job, ilkv4_ptable); }
