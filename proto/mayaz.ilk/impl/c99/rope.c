/* rope: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_rope__c99(float *x, const float *cs, const float *sn, long L, long ld)
{
  for (long h = 0; h < 8; h++)
    for (long d = 0; d < 32; d++) {
      float *a = x + (h * 64 + d) * ld, *b = x + (h * 64 + d + 32) * ld;
      const float *c = cs + d * ld, *s = sn + d * ld;
      for (long l = 0; l < L; l++) {
        const float av = a[l], bv = b[l];
        a[l] = av * c[l] - bv * s[l];
        b[l] = bv * c[l] + av * s[l];
      }
    }
}
