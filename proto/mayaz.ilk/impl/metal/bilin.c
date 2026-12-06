/* bilin: the dispatch for bilin.metal: one thread per option. */
#include "ilk_metal.h"

void ilk_grid_bilin(const ilk_bilin_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->K + 63) / 64;
  g[1] = 1;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
