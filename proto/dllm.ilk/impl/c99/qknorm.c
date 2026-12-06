/* qknorm: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_qknorm__c99(float *x, const float *w, long H, long hd, long L, long ld)
{
  for (long h = 0; h < H; h++) {
    float *xh = x + h * hd * ld;
    for (long l = 0; l < L; l++) {
      float ss = 0.0f;
      for (long d = 0; d < hd; d++) ss += xh[d * ld + l] * xh[d * ld + l];
      const float r = 1.0f / sqrtf(ss / (float)hd + 1e-6f);
      for (long d = 0; d < hd; d++) xh[d * ld + l] = xh[d * ld + l] * r * w[d];
    }
  }
}
