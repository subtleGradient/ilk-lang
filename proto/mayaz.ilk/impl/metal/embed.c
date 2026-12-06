/* embed: the dispatch for embed.metal: 32 columns per threadgroup of 32 x 8, padding included. */
#include "ilk_metal.h"

void ilk_grid_embed(const ilk_embed_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = (p->ld + 31) / 32;
  g[1] = 1;
  g[2] = 1;
  t[0] = 32;
  t[1] = 8;
  t[2] = 1;
}
