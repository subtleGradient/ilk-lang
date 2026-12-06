/* bias: the dispatch grid for bias.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_bias(const ilk_bias_pc *p, uint32_t g[3])
{
  g[0] = (p->Lq + 63) / 64;
  g[1] = p->Lq;
  g[2] = 1;
}
