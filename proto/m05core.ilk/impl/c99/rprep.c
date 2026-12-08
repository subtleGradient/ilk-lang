/* column rprep: the radius-only configuration preparation, portable 2-lane build. */
#include "_vexp2.h"
#ifndef M05_PVEC_C99
#define M05_PVEC_C99
#define ILK_VW 2
#define ILK_F(x) ilkv2_##x
#define ILK_ATTR
#include "_rprepvec.h"
#undef ILK_VW
#undef ILK_F
#undef ILK_ATTR
#endif

int ilk_rprep__c99(void *job) { return m05_prep((m05_pjob *)job, ilkv2_ptable); }
