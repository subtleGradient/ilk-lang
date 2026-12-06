/* rope_heads: the dispatch grid for rope_heads.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_rope_heads(const ilk_rope_heads_pc *p, uint32_t g[3])
{
  g[0] = (p->L + 63) / 64;
  g[1] = p->H * (p->hd / 2);
  g[2] = 1;
}
