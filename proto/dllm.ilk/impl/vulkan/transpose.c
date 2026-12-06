/* transpose: the dispatch grid for transpose.comp (workgroups of 32 x 8 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_transpose(const ilk_transpose_pc *p, uint32_t g[3])
{
  g[0] = (p->C + 31) / 32;
  g[1] = (p->R + 31) / 32;
  g[2] = 1;
}
