/* softmax: the dispatch for softmax.metal: 32 columns per threadgroup of 32 x 8. */
#include "ilk_metal.h"

void ilk_grid_softmax(const ilk_softmax_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->L + 31) / 32;
  g[1] = 1;
  g[2] = 1;
  t[0] = 32;
  t[1] = 8;
  t[2] = 1;
}
