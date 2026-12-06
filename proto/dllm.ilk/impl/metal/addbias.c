/* addbias: the dispatch for addbias.metal (threadgroups of 64 x 1). */
#include "ilk_metal.h"

void ilk_grid_addbias(const ilk_addbias_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = p->R;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
