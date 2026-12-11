/* softmax: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_common.h"
#include "ilk.h"

void ilk_softmax__c99(float *s, float *r, long M, long L, long ld)
{
  for (long l = 0; l < L; l++) {
    float mx = -INFINITY;
    for (long m = 0; m < M; m++) if (s[m * ld + l] > mx) mx = s[m * ld + l];
    double sum = 0.0;                      /* double: in float32 the error grows with M */
    for (long m = 0; m < M; m++) { float e = expf(fmaxf(s[m * ld + l] - mx, -87.33654f)); s[m * ld + l] = e; sum += e; }
    r[l] = (float)(1.0 / sum);
  }
}
