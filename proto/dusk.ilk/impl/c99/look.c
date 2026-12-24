/* look: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "ilk.h"

void ilk_look__c99(float *y, const float *x, const float *w, const float *s, long n)
{
  for (long i = 0; i < n; i++) {
    double sum = 0;
    for (long j = 0; j < n; j++) sum += (double)w[i * n + j] * x[j];
    y[i] = (float)(s[0] * sum);
  }
}
