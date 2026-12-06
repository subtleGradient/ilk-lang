/* rope_gather: the dispatch for rope_gather.metal (threadgroups of 64 x 1). */
#include "ilk_metal.h"

void ilk_grid_rope_gather(const ilk_rope_gather_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->ld + 63) / 64;
  g[1] = p->hd / 2;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
