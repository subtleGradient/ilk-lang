/* lrun: the x86_64_v3 tier: the same body as c99 (_line.h, _lrun.h), compiled for AVX2 at -O3, so each four-lane loop is one 256-bit
   operation. IEEE operations only and no contraction: the bits are c99's. */
#include "_lrun.h"
#include "ilk.h"

__attribute__((target("avx2"), optimize("O3")))
void ilk_lrun__x86_64_v3(int32_t *rec, const float *phys, const float *drv, const float *cfl, const float *tm, const float *ro, long B, long N, long n0, long R,
                         long law, long hold, long kind, long wall, long face, long prof, long maxsteps)
{
  lrun_body(rec, phys, drv, cfl, tm, ro, B, N, n0, R, law, hold, kind, wall, face, prof, maxsteps);
}
