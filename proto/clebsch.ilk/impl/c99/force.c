/* force: the c99 tier. The contract is in ../../spec.ilk. */
#include "_amt.h"
#include "ilk.h"

void ilk_force__c99(float *g, const float *p, const float *n, long B, long N, long hq)
{
  const long V = N * N * N;
  const float h = (float)hq / 1024.0f;
  for (long b = 0; b < B; b++)
    for (long v = 0; v < V; v++) {
      float G[3];
      amt_force_at(p + b * 9 * V, n + b * 3 * V, V, N, v, h, G);
      for (int k = 0; k < 3; k++) g[(b * 3 + k) * V + v] = G[k];
    }
}
