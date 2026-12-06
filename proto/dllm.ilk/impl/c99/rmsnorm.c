/* rmsnorm: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

/* per column: sum of squares in float, in feature order; y = x * (1 / sqrt(mean + eps)) * w */
void ilk_rmsnorm__c99(float *y, const float *x, const float *w, long D, long L, long ld)
{
  for (long l = 0; l < L; l++) {
    float ss = 0.0f;
    for (long d = 0; d < D; d++) ss += x[d * ld + l] * x[d * ld + l];
    const float r = 1.0f / sqrtf(ss / (float)D + 1e-6f);
    for (long d = 0; d < D; d++) y[d * ld + l] = x[d * ld + l] * r * w[d];
  }
}
