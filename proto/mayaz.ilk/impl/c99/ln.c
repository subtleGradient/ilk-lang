/* ln: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_ln__c99(float *y, const float *x, const float *g, const float *b, long L, long ld)
{
  double s[MAXL + 8], v[MAXL + 8];
  for (long l = 0; l < L; l++) s[l] = v[l] = 0;
  for (long k = 0; k < 256; k++) for (long l = 0; l < L; l++) s[l] += x[k * ld + l];
  for (long l = 0; l < L; l++) s[l] /= 256.0;
  for (long k = 0; k < 256; k++) for (long l = 0; l < L; l++) { double d = x[k * ld + l] - s[l]; v[l] += d * d; }
  for (long l = 0; l < L; l++) v[l] = 1.0 / sqrt(v[l] / 256.0 + 1e-5);
  for (long k = 0; k < 256; k++)
    for (long l = 0; l < L; l++)
      y[k * ld + l] = (float)((x[k * ld + l] - s[l]) * v[l]) * g[k] + (b ? b[k] : 0.0f);
}
