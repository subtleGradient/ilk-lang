/* rope_gather: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_rope_gather__c99(float *cs, float *sn, const float *tc, const float *ts, long hd, long p0, long L, long ld,
                          long P)
{
  (void)P;
  const long h2 = hd / 2;
  for (long j = 0; j < h2; j++) {
    for (long l = 0; l < L; l++) { cs[j * ld + l] = tc[(p0 + l) * h2 + j]; sn[j * ld + l] = ts[(p0 + l) * h2 + j]; }
    for (long l = L; l < ld; l++) { cs[j * ld + l] = 1.0f; sn[j * ld + l] = 0.0f; }
  }
}
