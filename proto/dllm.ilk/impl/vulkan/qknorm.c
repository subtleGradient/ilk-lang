/* qknorm: the dispatch grid for qknorm.comp (workgroups of 32 x 8 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_qknorm(const ilk_qknorm_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 31) / 32;
  g[1] = p->H;
  g[2] = 1;
}
