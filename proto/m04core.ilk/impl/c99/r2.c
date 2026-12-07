/* column r2, portable 2-lane build (NEON on arm64, SSE2 on x86-64). */
#include "_c99.h"

int ilk_r2__c99(void *job) { return m04_c99_gaussquads((m04_job *)job, 0); }
