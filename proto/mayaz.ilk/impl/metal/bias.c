/* bias: the dispatch for bias.metal: one thread per (key, query). */
#include "ilk_metal.h"

void ilk_grid_bias(const ilk_bias_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->Lq + 63) / 64;
  g[1] = p->Lq;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
