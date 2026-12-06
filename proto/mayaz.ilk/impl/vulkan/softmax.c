/* softmax: the dispatch grid for softmax.comp (workgroups of 32 x 8 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_softmax(const ilk_softmax_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 31) / 32;
  g[1] = 1;
  g[2] = 1;
}
