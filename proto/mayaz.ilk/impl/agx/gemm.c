/* gemm: the dispatch grid for gemm.comp (workgroups of 128 x 1 x 1 invocations). */
#include "ilk_agx.h"

void ilk_grid_gemm(const ilk_gemm_pc *p, uint32_t g[3])
{
  g[0] = ((p->I + 31) / 32) * ((p->J + 31) / 32) >= 64 ? (p->I + 63) / 64 : (p->I + 31) / 32;
  g[1] = ((p->I + 31) / 32) * ((p->J + 31) / 32) >= 64 ? (p->J + 63) / 64 : (p->J + 31) / 32;
  g[2] = 1;
}
