/* bias: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_bias__c99(float *bg, float *bl, const int32_t *pos, const int32_t *seg, long L, long Lq, long ld)
{
  for (long m = 0; m < Lq; m++)
    for (long l = 0; l < Lq; l++) {
      const long sm = m < L ? seg[m] : -1, sl = l < L ? seg[l] : -1;
      const long pm = m < L ? pos[m] : 0, pl = l < L ? pos[l] : 0;
      const int eye = m == l;
      const int g = eye || (sm >= 0 && sl >= 0 && (sm == 0 || sl == 0 || sm == sl));
      const int lo = g && (eye || labs(pm - pl) <= 64);
      bg[m * ld + l] = g ? 0.0f : -INFINITY;
      bl[m * ld + l] = lo ? 0.0f : -INFINITY;
    }
}
