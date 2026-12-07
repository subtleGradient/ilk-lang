/* column gordon, 4-lane AVX2 instantiation of the c99 tier's _m04vec.h. No FMA (-ffp-contract=off). */
#include "_v3.h"

__attribute__((target("avx2"))) int ilk_gordon__x86_64_v3(void *job) { return m04_v3_gaussquads((m04_job *)job, 1); }
