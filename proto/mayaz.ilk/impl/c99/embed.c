/* embed: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

void ilk_embed__c99(float *xT, const float *E, const float *g, const int32_t *ids, long L, long ld, long V)
{
  for (long l = 0; l < L; l++) {
    const float *r = E + (long)ids[l] * 256;
    double s = 0, v = 0;
    for (long k = 0; k < 256; k++) s += r[k];
    s /= 256.0;
    for (long k = 0; k < 256; k++) v += (r[k] - s) * (r[k] - s);
    v = 1.0 / sqrt(v / 256.0 + 1e-5);
    for (long k = 0; k < 256; k++) xT[k * ld + l] = (float)((r[k] - s) * v) * g[k];
  }
  for (long k = 0; k < 256; k++) for (long l = L; l < ld; l++) xT[k * ld + l] = 0.0f;   /* padding: defined, finite */
}
