/* addbias: the dispatch grid for addbias.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_addbias(const ilk_addbias_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = p->R;
  g[2] = 1;
}
