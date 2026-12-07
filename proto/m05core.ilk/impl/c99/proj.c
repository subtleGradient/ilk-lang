/* column proj: the M05 Stage 2 O(3) projection, portable 2-lane build (NEON on arm64, SSE2 on x86-64). */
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

int ilk_proj__c99(void *job) { return m05_run((m05_job *)job, 2, m05_c99_rep); }
