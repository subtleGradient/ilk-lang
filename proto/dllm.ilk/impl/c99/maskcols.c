/* maskcols: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_maskcols__c99(int32_t *cols, const int32_t *x, long L, long lo, long hi, long mask, long ld)
{
  (void)L; (void)ld;
  long n = 0;
  for (long p = lo; p < hi; p++) if (x[p] == mask) cols[n++] = (int32_t)p;
  for (long j = n; j < hi - lo; j++) cols[j] = -1;
}
