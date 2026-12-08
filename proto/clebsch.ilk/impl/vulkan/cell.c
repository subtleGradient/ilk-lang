/* cell: the dispatch grid for cell.comp (workgroups of 256 points; y: configurations). */
#include "ilk_vulkan.h"

void ilk_grid_cell(const ilk_cell_pc *p, uint32_t g[3])
{
  g[0] = (uint32_t)(((long)p->N * p->N * p->N + 255) / 256);
  g[1] = (uint32_t)p->B;
  g[2] = 1;
}
