/* vocab_part: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   Each logit is a dot product summed in d order in float; per chunk and column the best logit (the first, so the
   lowest id, among equal ones) and log Σ exp(z - best), summed in double. Written to be obviously correct: the GPU
   tiers are where this column is fast. */
#include "_prelude.h"
#include "ilk.h"

void ilk_vocab_part__c99(float *pz, int32_t *pi, float *ls, const float *h, const float *E, long D, long V, long n,
                         long ld, long C, long T)
{
  for (long t = 0; t < T; t++) {
    const long v0 = t * C, v1 = v0 + C < V ? v0 + C : V;
    for (long c = 0; c < n; c++) {
      float mx = -INFINITY;
      long arg = v0;
      for (long v = v0; v < v1; v++) {
        float z = 0.0f;
        for (long d = 0; d < D; d++) z += E[v * D + d] * h[d * ld + c];
        if (z > mx) { mx = z; arg = v; }
      }
      double s = 0.0;
      for (long v = v0; v < v1; v++) {
        float z = 0.0f;
        for (long d = 0; d < D; d++) z += E[v * D + d] * h[d * ld + c];
        s += (double)expf(fmaxf(z - mx, -87.33654f));
      }
      pz[t * ld + c] = mx;
      pi[t * ld + c] = (int32_t)arg;
      ls[t * ld + c] = (float)log(s);
    }
  }
}
