/* gemm: the dispatch for gemm.metal: a 64x64 tile per threadgroup when the product has 64 or more 32x32 tiles, else a 32x32 tile. */
#include "ilk_metal.h"

void ilk_grid_gemm(const ilk_gemm_pc *p, uint32_t g[3], uint32_t t[3])
{
  g[0] = ((p->I + 31) / 32) * ((p->J + 31) / 32) >= 64 ? (p->I + 63) / 64 : (p->I + 31) / 32;
  g[1] = ((p->I + 31) / 32) * ((p->J + 31) / 32) >= 64 ? (p->J + 63) / 64 : (p->J + 31) / 32;
  g[2] = 1;
  t[0] = 128;
  t[1] = 1;
  t[2] = 1;
}
