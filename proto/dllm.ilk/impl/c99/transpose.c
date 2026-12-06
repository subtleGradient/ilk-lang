/* transpose: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_transpose__c99(float *y, const float *x, long R, long C, long ldx, long ldy)
{
  for (long c = 0; c < C; c++) for (long r = 0; r < R; r++) y[c * ldy + r] = x[r * ldx + c];
}
