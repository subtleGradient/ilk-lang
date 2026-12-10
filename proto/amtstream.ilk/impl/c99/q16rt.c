/* q16rt: the c99 tier (a whole chunk: range, encode, decode). The contract is in ../../spec.ilk. */
#include "ilk.h"
#include "_q16.h"

void ilk_q16rt__c99(float *y, const float *x, long n)
{
  double lo = x[0], hi = x[0];
  for (long i = 1; i < n; i++) {
    if (x[i] < lo) lo = x[i];
    if (x[i] > hi) hi = x[i];
  }
  const double off = (hi + lo) / 2.0;
  double s = (hi - lo) / (2.0 * Q16_MAX);
  if (!(s > 0)) s = 1.0;
  for (long i = 0; i < n; i++) y[i] = q16_value(q16_code(x[i], off, s), off, s);
}
