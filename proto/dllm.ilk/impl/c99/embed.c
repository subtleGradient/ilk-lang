/* embed: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_embed__c99(float *x, const float *E, const int32_t *ids, long D, long L, long ld, long V)
{
  (void)V;
  for (long d = 0; d < D; d++) {
    for (long l = 0; l < L; l++) x[d * ld + l] = E[(long)ids[l] * D + d];
    for (long l = L; l < ld; l++) x[d * ld + l] = 0.0f;
  }
}
