/* vocab_part: the dispatch grid for vocab_part.comp (workgroups of 256 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_vocab_part(const ilk_vocab_part_pc *p, uint32_t g[3])
{
  g[0] = p->T;
  g[1] = (p->n + 63) / 64;
  g[2] = 1;
}
