/* vocab_merge: the dispatch grid for vocab_merge.comp (workgroups of 64 x 1 x 1 invocations). */
#include "ilk_vulkan.h"

void ilk_grid_vocab_merge(const ilk_vocab_merge_pc *p, uint32_t g[3])
{
  g[0] = (p->n + 63) / 64;
  g[1] = 1;
  g[2] = 1;
}
