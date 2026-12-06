/* commit: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   Each choice's rank (how many are more confident, or as confident at a lower j); ranks 0 .. min(k, n) - 1 are
   written in rank order, so a later write to the same position wins, as in the law. */
#include "_prelude.h"
#include "ilk.h"

void ilk_commit__c99(int32_t *x, int32_t *at, const int32_t *cols, const int32_t *top, const float *conf, long L,
                     long n, long k, long step)
{
  (void)L;
  const long kk = k < n ? k : n;
  for (long r = 0; r < kk; r++)
    for (long j = 0; j < n; j++) {
      long rank = 0;
      for (long i = 0; i < n; i++) rank += conf[i] > conf[j] || (conf[i] == conf[j] && i < j);
      if (rank == r) { x[cols[j]] = top[j]; at[cols[j]] = (int32_t)step; break; }
    }
}
