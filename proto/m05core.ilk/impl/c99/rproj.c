/* column rproj: radius-only projection, portable 2-lane build (NEON on arm64, SSE2 on x86-64). */
#include "_vexp2.h"
#ifndef M05_RVEC_C99
#define M05_RVEC_C99
#define ILK_VW 2
#define ILK_F(x) ilkv2_##x
#define ILK_ATTR
#include "_rvec.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif

int ilk_rproj__c99(void *job) { return m05_rrun((m05_rjob *)job, 2, ilkv2_rblock, M05_RSCRATCH); }
