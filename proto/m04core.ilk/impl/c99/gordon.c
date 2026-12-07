/* column gordon, portable 2-lane build (NEON on arm64, SSE2 on x86-64). */
#include "_c99.h"

int ilk_gordon__c99(void *job) { return m04_c99_gaussquads((m04_job *)job, 1); }
