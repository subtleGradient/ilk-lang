/* rope_heads: the dispatch for rope_heads.metal (threadgroups of 64 x 1). */
#include "ilk_metal.h"

void ilk_grid_rope_heads(const ilk_rope_heads_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = p->H * (p->hd / 2);
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
