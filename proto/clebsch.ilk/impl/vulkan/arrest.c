/* arrest: the dispatch grid for arrest.comp (64 configurations per workgroup). */
#include "ilk_vulkan.h"

void ilk_grid_arrest(const ilk_arrest_pc *p, uint32_t g[3])
{
  g[0] = (uint32_t)((p->B + 63) / 64);
  g[1] = 1;
  g[2] = 1;
}
