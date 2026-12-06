/* vocab_part: the dispatch for vocab_part.metal (threadgroups of 256 x 1). */
#include "ilk_metal.h"

void ilk_grid_vocab_part(const ilk_vocab_part_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = p->T;
  g[1] = (p->n + 63) / 64;
  g[2] = 1;
  t[0] = 256;
  t[1] = 1;
  t[2] = 1;
}
