/* colscale: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_colscale__c99(float *y, const float *r, long R, long L, long ld)
{
  for (long i = 0; i < R; i++) for (long l = 0; l < L; l++) y[i * ld + l] *= r[l];
}
