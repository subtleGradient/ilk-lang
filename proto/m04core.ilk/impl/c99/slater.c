/* column slater, portable 2-lane build (NEON on arm64, SSE2 on x86-64). */
#include "_c99.h"

int ilk_slater__c99(void *job) { return m04_c99_slater((m04_job *)job); }
