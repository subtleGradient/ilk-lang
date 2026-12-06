/* mask: the dispatch grid for mask.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_mask(const ilk_mask_pc *p, uint32_t g[3])
{
  g[0] = (p->N + 63) / 64;
  g[1] = p->M;
  g[2] = 1;
}
