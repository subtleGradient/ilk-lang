/* expneg: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_expneg__c99(float *y, const float *x, long n)
{
  for (long i = 0; i < n; i++) y[i] = expf(fmaxf(x[i], -87.33654f));
}
