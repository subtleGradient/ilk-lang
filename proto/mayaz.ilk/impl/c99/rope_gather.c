/* rope_gather: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_rope_gather__c99(float *cs, float *sn, const float *tc, const float *ts, const int32_t *pos, long L,
                          long ld)
{
  for (long l = 0; l < L; l++)
    for (long j = 0; j < 32; j++) { cs[j * ld + l] = tc[pos[l] * 32 + j]; sn[j * ld + l] = ts[pos[l] * 32 + j]; }
  for (long j = 0; j < 32; j++) for (long l = L; l < ld; l++) { cs[j * ld + l] = 1.0f; sn[j * ld + l] = 0.0f; }
}
