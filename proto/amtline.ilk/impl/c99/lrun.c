/* lrun: the c99 tier. The contract is in ../../spec.ilk; the arithmetic is _line.h and _lrun.h, shared by every tier. */
#include "_lrun.h"
#include "ilk.h"

void ilk_lrun__c99(int32_t *rec, const float *phys, const float *drv, const float *cfl, const float *tm, const float *ro, long B, long N, long n0, long R,
                   long law, long hold, long kind, long wall, long face, long prof, long maxsteps)
{
  lrun_body(rec, phys, drv, cfl, tm, ro, B, N, n0, R, law, hold, kind, wall, face, prof, maxsteps);
}
