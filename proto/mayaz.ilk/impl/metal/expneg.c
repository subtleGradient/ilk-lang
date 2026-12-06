/* expneg: the dispatch for expneg.metal: one thread per value. */
#include "ilk_metal.h"

void ilk_grid_expneg(const ilk_expneg_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->n + 255) / 256;
  g[1] = 1;
  g[2] = 1;
  t[0] = 256;
  t[1] = 1;
  t[2] = 1;
}
