/* expneg: the dispatch grid for expneg.comp (workgroups of 256 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_expneg(const ilk_expneg_pc *p, uint32_t g[3])
{
  g[0] = (p->n + 255) / 256;
  g[1] = 1;
  g[2] = 1;
}
