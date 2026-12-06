/* pool: the dispatch grid for pool.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_pool(const ilk_pool_pc *p, uint32_t g[3])
{
  g[0] = 4;
  g[1] = 1;
  g[2] = 1;
}
