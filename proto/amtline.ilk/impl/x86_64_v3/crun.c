/* crun: the x86_64_v3 tier: the same body as c99, compiled for AVX2 at -O3. IEEE operations only, no contraction: the bits are c99's. */
#include "_crun.h"
#include "ilk.h"

__attribute__((target("avx2"), optimize("O3")))
void ilk_crun__x86_64_v3(int32_t *rec, int32_t *st, const float *pcv, const float *law, const float *alp, const float *cl, const float *geo, const float *ro, const float *tmarks, long B, long N, long n0, long R, long press, long load,
                         long test, long broken, long mzero, long fresh, long maxsteps)
{
  crun_body(rec, st, pcv, law, alp, cl, geo, ro, tmarks, B, N, n0, R, press, load, test, broken, mzero, fresh, maxsteps);
}
