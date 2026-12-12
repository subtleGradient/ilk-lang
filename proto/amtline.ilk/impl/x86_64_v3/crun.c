/* crun: the x86_64_v3 tier: the same body as c99, compiled for AVX2 at -O3. IEEE operations only, no contraction: the bits are c99's. The contract is in ../../spec.ilk; the arithmetic is _core.h and _crun.h, shared by every tier. Parameters arrive as
   float32 triples and are widened to exact binary64 here (_wide.h). */
#include "_crun.h"
#include "_wide.h"
#include "ilk.h"

__attribute__((target("avx2"), optimize("O3")))
void ilk_crun__x86_64_v3(int32_t *rec, int32_t *st, const float *pcv, const float *law, const float *alp, const float *cl, const float *geo, const float *ro, const float *tmarks, long B, long N, long n0, long R, long press, long load,
                   long test, long broken, long mzero, long fresh, long maxsteps)
{
  double *w[7] = {ilk_wide3(pcv, B), ilk_wide3(law, 7 * B), ilk_wide3(alp, B), ilk_wide3(cl, B), ilk_wide3(geo, 2 * B), ilk_wide3(ro, B), ilk_wide3(tmarks, B * R)};
  if (w[0] && w[1] && w[2] && w[3] && w[4] && w[5] && w[6]) crun_body(rec, st, w[0], w[1], w[2], w[3], w[4], w[5], w[6], B, N, n0, R, press, load, test, broken, mzero, fresh, maxsteps);
  for (int i = 0; i < 7; i++) free(w[i]);
}
