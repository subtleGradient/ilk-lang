/* rope_gather: the dispatch grid for rope_gather.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_rope_gather(const ilk_rope_gather_pc *p, uint32_t g[3])
{
  g[0] = (p->ld + 63) / 64;
  g[1] = p->hd / 2;
  g[2] = 1;
}
