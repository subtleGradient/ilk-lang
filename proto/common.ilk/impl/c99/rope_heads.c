/* rope_heads: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_common.h"
#include "ilk.h"

void ilk_rope_heads__c99(float *x, const float *cs, const float *sn, long H, long hd, long L, long ld)
{
  const long h2 = hd / 2;
  for (long h = 0; h < H; h++)
    for (long d = 0; d < h2; d++) {
      float *a = x + (h * hd + d) * ld, *b = x + (h * hd + d + h2) * ld;
      const float *c = cs + d * ld, *s = sn + d * ld;
      for (long l = 0; l < L; l++) {
        const float av = a[l], bv = b[l];
        a[l] = av * c[l] - bv * s[l];
        b[l] = bv * c[l] + av * s[l];
      }
    }
}
