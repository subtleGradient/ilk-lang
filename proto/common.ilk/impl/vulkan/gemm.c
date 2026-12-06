/* gemm: the dispatch grid for gemm.comp (workgroups of 256 invocations): a 64 x 64 tile of C each when that makes
   40 or more of them, else a 32 x 32 tile each (the same test as the shader's). */
#include "ilk_vulkan.h"

void ilk_grid_gemm(const ilk_gemm_pc *p, uint32_t g[3])
{
  const int big = ((p->I + 63) / 64) * ((p->J + 63) / 64) >= 40;
  g[0] = big ? (p->I + 63) / 64 : (p->I + 31) / 32;
  g[1] = big ? (p->J + 63) / 64 : (p->J + 31) / 32;
  g[2] = 1;
}
