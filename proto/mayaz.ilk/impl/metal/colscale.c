/* colscale: the dispatch for colscale.metal: one thread per (column, row). */
#include "ilk_metal.h"

void ilk_grid_colscale(const ilk_colscale_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = p->R;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
