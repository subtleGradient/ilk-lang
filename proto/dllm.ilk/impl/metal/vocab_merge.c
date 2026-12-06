/* vocab_merge: the dispatch for vocab_merge.metal (threadgroups of 64 x 1). */
#include "ilk_metal.h"

void ilk_grid_vocab_merge(const ilk_vocab_merge_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->n + 63) / 64;
  g[1] = 1;
  g[2] = 1;
  t[0] = 64;
  t[1] = 1;
  t[2] = 1;
}
