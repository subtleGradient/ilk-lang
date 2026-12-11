/* crun: the c99 tier. The contract is in ../../spec.ilk; the arithmetic is _core.h and _crun.h, shared by every tier. */
#include "_crun.h"
#include "ilk.h"

void ilk_crun__c99(int32_t *rec, int32_t *st, const float *pcv, const float *law, const float *alp, const float *cl, const float *geo, const float *ro, const float *tmarks, long B, long N, long n0, long R, long press, long load,
                   long test, long broken, long mzero, long fresh, long maxsteps)
{
  crun_body(rec, st, pcv, law, alp, cl, geo, ro, tmarks, B, N, n0, R, press, load, test, broken, mzero, fresh, maxsteps);
}
