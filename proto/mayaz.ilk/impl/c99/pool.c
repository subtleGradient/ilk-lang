/* pool: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_pool__c99(float *qv, float *ov, const float *hT, const int32_t *os, const int32_t *oe, long qs, long qe,
                   long K, long ld, long ldo)
{
  memset(qv, 0, 512 * 32 * sizeof(float));
  memset(ov, 0, 512 * ldo * sizeof(float));
  for (long k = 0; k < 256; k++) {
    double s = 0;
    for (long l = qs; l < qe; l++) s += hT[k * ld + l];
    qv[k * 32] = hT[k * ld];
    qv[(k + 256) * 32] = (float)(s / (qe > qs ? qe - qs : 1));
    for (long o = 0; o < K; o++) { ov[k * ldo + o] = hT[k * ld + os[o]]; ov[(k + 256) * ldo + o] = hT[k * ld + oe[o]]; }
  }
}
