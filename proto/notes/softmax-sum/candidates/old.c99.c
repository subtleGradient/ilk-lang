/* softmax: the cell before 2026-12-11, its sum in float32 (bench.py): the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_common.h"
#include "ilk.h"

void ilk_softmax__c99(float *s, float *r, long M, long L, long ld)
{
  for (long l = 0; l < L; l++) {
    float mx = -INFINITY;
    for (long m = 0; m < M; m++) if (s[m * ld + l] > mx) mx = s[m * ld + l];
    float sum = 0.0f;
    for (long m = 0; m < M; m++) { float e = expf(fmaxf(s[m * ld + l] - mx, -87.33654f)); s[m * ld + l] = e; sum += e; }
    r[l] = 1.0f / sum;
  }
}
