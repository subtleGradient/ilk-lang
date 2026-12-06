/* geglu: the dispatch grid for geglu.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_geglu(const ilk_geglu_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = 384;
  g[2] = 1;
}
