/* vocab_merge: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   In chunk order: the first chunk with the best logit gives the id; Σ exp(pz - best + ls) in double. */
#include "_prelude.h"
#include "ilk.h"

void ilk_vocab_merge__c99(int32_t *top, float *conf, float *zl, float *lse, const float *pz, const int32_t *pi,
                          const float *ls, long T, long n, long ld)
{
  for (long c = 0; c < n; c++) {
    float mx = -INFINITY;
    long best = 0;
    for (long t = 0; t < T; t++) if (pz[t * ld + c] > mx) { mx = pz[t * ld + c]; best = t; }
    double s = 0.0;
    for (long t = 0; t < T; t++) s += exp((double)pz[t * ld + c] - (double)mx + (double)ls[t * ld + c]);
    top[c] = pi[best * ld + c];
    zl[c] = mx;
    lse[c] = (float)((double)mx + log(s));
    conf[c] = (float)(1.0 / s);
  }
}
