/* move: the c99 tier. The contract is in ../../spec.ilk. */
#include "_amt.h"
#include "ilk.h"

void ilk_move__c99(float *n, float *v, float *na, float *ga, const float *g, const float *st, const float *prm,
                   long B, long N)
{
  const long V = N * N * N;
  for (long b = 0; b < B; b++)
    for (long x = 0; x < V; x++)
      amt_move_at(n + b * 3 * V, v + b * 3 * V, na + b * 3 * V, ga + b * 3 * V, g + b * 3 * V, V, N, x,
                  st[4 * b + 1], st[4 * b + 2], prm[4 * b + 2]);
}
