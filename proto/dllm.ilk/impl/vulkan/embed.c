/* embed: the dispatch grid for embed.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_embed(const ilk_embed_pc *p, uint32_t g[3])
{
  g[0] = (p->ld + 63) / 64;
  g[1] = p->D;
  g[2] = 1;
}
