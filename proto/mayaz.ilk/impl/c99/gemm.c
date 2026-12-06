/* gemm: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_gemm__c99(float *C, const float *Z0, const float *P, const float *Q, long I, long J, long K, long ldc,
                   long ldz, long ldp, long ldq, long pb, long qb)
{
  for (long j = 0; j < J; j++) {
    float *c = C + j * ldc;
    for (long i = 0; i < I; i++) c[i] = Z0 ? Z0[j * ldz + i] : 0.0f;
    for (long k = 0; k < K; k++) {
      const float q = Q[(j / 32) * qb + k * ldq + j % 32];
      for (long i = 0; i < I; i++) c[i] += q * P[(i / 32) * pb + k * ldp + i % 32];
    }
  }
}
