/* cell: the c99 tier. The contract is in ../../spec.ilk. */
#include "_amt.h"
#include "ilk.h"

void ilk_cell__c99(float *e, float *p, const float *n, const float *prm, long B, long N, long hq)
{
  const long V = N * N * N;
  const float h = (float)hq / 1024.0f;
  for (long b = 0; b < B; b++)
    for (long v = 0; v < V; v++) {
      float P[9] = {0};
      float ee = 0.0f;
      if (amt_is_cell(v, N)) ee = amt_cell_at(n + b * 3 * V, V, N, v, h, prm[4 * b], prm[4 * b + 1], prm[4 * b + 3], P);
      e[b * V + v] = ee;
      for (int k = 0; k < 9; k++) p[(b * 9 + k) * V + v] = P[k];
    }
}
