/* qknorm: the dispatch for qknorm.metal (threadgroups of 32 x 8). */
#include "ilk_metal.h"

void ilk_grid_qknorm(const ilk_qknorm_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->L + 31) / 32;
  g[1] = p->H;
  g[2] = 1;
  t[0] = 32;
  t[1] = 8;
  t[2] = 1;
}
