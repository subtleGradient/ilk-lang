/* gather: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_gather__c99(float *y, const float *x, const int32_t *cols, long R, long n, long ldx, long ldy)
{
  (void)ldx;
  for (long r = 0; r < R; r++) {
    for (long t = 0; t < n; t++) y[r * ldy + t] = x[r * ldx + cols[t]];
    for (long t = n; t < ldy; t++) y[r * ldy + t] = 0.0f;
  }
}
