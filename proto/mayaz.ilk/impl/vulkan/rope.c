/* rope: the dispatch grid for rope.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_rope(const ilk_rope_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = 256;
  g[2] = 1;
}
