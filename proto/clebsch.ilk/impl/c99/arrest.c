/* arrest: the c99 tier. The contract is in ../../spec.ilk. */
#include "_amt.h"
#include "ilk.h"

void ilk_arrest__c99(float *st, const float *E, const float *prm, long B, long hq)
{
  for (long b = 0; b < B; b++) amt_arrest_one(st + 4 * b, E[b], prm[4 * b + 2], (float)hq / 1024.0f);
}
