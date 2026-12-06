/* mask: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_mask__c99(float *b, const int32_t *kb, const int32_t *qb, long M, long N, long ld)
{
  for (long j = 0; j < M; j++) for (long i = 0; i < N; i++) b[j * ld + i] = kb[j] <= qb[i] ? 0.0f : -INFINITY;
}
