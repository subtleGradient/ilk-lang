/* addbias: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_addbias__c99(float *x, const float *b, long R, long L, long ld)
{
  for (long r = 0; r < R; r++) for (long l = 0; l < L; l++) x[r * ld + l] += b[r];
}
