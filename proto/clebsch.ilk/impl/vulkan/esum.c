/* esum: the dispatch grid for esum.comp (one workgroup of 256 per configuration, along y). */
#include "ilk_vulkan.h"

void ilk_grid_esum(const ilk_esum_pc *p, uint32_t g[3])
{
  g[0] = 1;
  g[1] = (uint32_t)p->B;
  g[2] = 1;
}
