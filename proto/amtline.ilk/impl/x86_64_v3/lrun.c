/* lrun: the x86_64_v3 tier: the same body as c99, compiled for AVX2 at -O3. IEEE operations only, no contraction: the bits are c99's. The contract is in ../../spec.ilk; the arithmetic is _line.h and _lrun.h, shared by every tier. Parameters arrive as
   float32 triples and are widened to exact binary64 here (_wide.h). */
#include "_lrun.h"
#include "_wide.h"
#include "ilk.h"

__attribute__((target("avx2"), optimize("O3")))
void ilk_lrun__x86_64_v3(int32_t *rec, const float *phys, const float *drv, const float *cfl, const float *tm, const float *ro, long B, long N, long n0, long R,
                   long law, long hold, long kind, long wall, long face, long prof, long maxsteps)
{
  double *w[5] = {ilk_wide3(phys, 8 * B), ilk_wide3(drv, 3 * B), ilk_wide3(cfl, B), ilk_wide3(tm, 2 * B), ilk_wide3(ro, B)};
  if (w[0] && w[1] && w[2] && w[3] && w[4]) lrun_body(rec, w[0], w[1], w[2], w[3], w[4], B, N, n0, R, law, hold, kind, wall, face, prof, maxsteps);
  for (int i = 0; i < 5; i++) free(w[i]);
}
