/* swiglu: the dispatch grid for swiglu.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_swiglu(const ilk_swiglu_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = p->F;
  g[2] = 1;
}
