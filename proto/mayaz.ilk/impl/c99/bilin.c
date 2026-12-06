/* bilin: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_bilin__c99(float *z, const float *vT, const float *u, long K, long ldv, long ldu)
{
  for (long o = 0; o < K; o++) {
    double s = 0;
    for (long e = 0; e < 256; e++) s += (double)vT[e * ldv + o] * u[e * ldu];
    z[o] = (float)(s / 16.0);
  }
}
