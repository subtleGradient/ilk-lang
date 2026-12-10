/* q16enc: the c99 tier. The contract is in ../../spec.ilk. */
#include "ilk.h"
#include "_q16.h"

void ilk_q16enc__c99(int32_t *q, const float *x, const float *so, long n)
{
  const double off = so[0], s = so[1];
  for (long i = 0; i < n; i++) q[i] = q16_code(x[i], off, s);
}
