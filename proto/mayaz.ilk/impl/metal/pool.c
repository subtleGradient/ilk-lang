/* pool: the dispatch for pool.metal: one thread per feature, 256 of them. */
#include "ilk_metal.h"

void ilk_grid_pool(const ilk_pool_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = 4;
  g[1] = 1;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
