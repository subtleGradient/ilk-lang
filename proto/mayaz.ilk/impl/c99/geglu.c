/* geglu: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_geglu__c99(float *g, const float *gu, long L, long ld)
{
  for (long j = 0; j < 384; j++)
    for (long l = 0; l < L; l++) {
      const float a = gu[j * ld + l];
      g[j * ld + l] = ((0.5f * a) * erfcf(-a / 1.41421354f)) * gu[(j + 384) * ld + l];
    }
}
