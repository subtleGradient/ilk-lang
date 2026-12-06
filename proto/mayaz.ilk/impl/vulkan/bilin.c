/* bilin: the dispatch grid for bilin.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_bilin(const ilk_bilin_pc *p, uint32_t g[3])
{
  g[0] = (p->K + 63) / 64;
  g[1] = 1;
  g[2] = 1;
}
