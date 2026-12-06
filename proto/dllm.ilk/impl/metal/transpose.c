/* transpose: the dispatch for transpose.metal (threadgroups of 32 x 8). */
#include "ilk_metal.h"

void ilk_grid_transpose(const ilk_transpose_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->C + 31) / 32;
  g[1] = (p->R + 31) / 32;
  g[2] = 1;
  t[0] = 32;
  t[1] = 8;
  t[2] = 1;
}
