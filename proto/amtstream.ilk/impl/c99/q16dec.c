/* q16dec: the c99 tier. The contract is in ../../spec.ilk. */
#include "ilk.h"
#include "_q16.h"

void ilk_q16dec__c99(float *y, const int32_t *q, const float *so, long n)
{
  const double off = so[0], s = so[1];
  for (long i = 0; i < n; i++) y[i] = q16_value(q[i], off, s);
}
