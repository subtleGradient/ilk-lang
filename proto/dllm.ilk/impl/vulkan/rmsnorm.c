/* rmsnorm: the dispatch grid for rmsnorm.comp (workgroups of 32 x 8 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_rmsnorm(const ilk_rmsnorm_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 31) / 32;
  g[1] = 1;
  g[2] = 1;
}
