/* rope: the dispatch for rope.metal: one thread per (token, rotated pair). */
#include "ilk_metal.h"

void ilk_grid_rope(const ilk_rope_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = 256;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
