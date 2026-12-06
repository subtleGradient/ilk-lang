/* gather: the dispatch grid for gather.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_gather(const ilk_gather_pc *p, uint32_t g[3])
{
  g[0] = (p->ldy + 63) / 64;
  g[1] = p->R;
  g[2] = 1;
}
