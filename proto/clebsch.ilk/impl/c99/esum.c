/* esum: the c99 tier (binary64 accumulation, in point order). The contract is in ../../spec.ilk. */
#include "ilk.h"

void ilk_esum__c99(float *E, const float *e, long B, long N, long hq)
{
  const long V = N * N * N;
  const double h = (double)hq / 1024.0;
  for (long b = 0; b < B; b++) {
    double s = 0.0;
    for (long v = 0; v < V; v++) s += e[b * V + v];
    E[b] = (float)(s * h * h * h);
  }
}
