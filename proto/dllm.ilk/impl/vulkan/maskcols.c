/* maskcols: the dispatch grid for maskcols.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_maskcols(const ilk_maskcols_pc *p, uint32_t g[3])
{
  g[0] = 1;
  g[1] = 1;
  g[2] = 1;
}
