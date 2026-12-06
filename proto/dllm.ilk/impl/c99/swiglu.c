/* swiglu: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

/* silu(a) = a * sigmoid(a), with the exponential on the non-positive side only (expneg's domain and clamp) */
void ilk_swiglu__c99(float *g, const float *gu, long F, long L, long ld)
{
  for (long f = 0; f < F; f++)
    for (long l = 0; l < L; l++) {
      const float a = gu[f * ld + l], u = gu[(F + f) * ld + l];
      const float e = expf(fmaxf(-fabsf(a), -87.33654f));
      const float sg = a >= 0.0f ? 1.0f / (1.0f + e) : e / (1.0f + e);
      g[f * ld + l] = a * sg * u;
    }
}
