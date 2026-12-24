/* dusk: the dispatch grid for dusk.comp (workgroups of 64 invocations, one invocation per pixel). */
#include "ilk_vulkan.h"

void ilk_grid_dusk(const ilk_dusk_pc *p, uint32_t g[3])
{
  g[0] = (p->n + 63) / 64;
  g[1] = g[2] = 1;
}
