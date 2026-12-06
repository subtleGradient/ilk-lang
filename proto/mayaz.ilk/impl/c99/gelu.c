/* gelu: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_gelu__c99(float *y, const float *x, long n)
{
  for (long i = 0; i < n; i++) y[i] = (0.5f * x[i]) * erfcf(-x[i] / 1.41421354f);
}
