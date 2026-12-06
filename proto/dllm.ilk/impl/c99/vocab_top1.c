/* vocab_top1: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

/* Tiles of TV vocabulary rows by TC columns: each logit is a dot product summed in d order in float; then an
   online log-sum-exp per column (running max in float, the sum of exp(logit - max) in double). Columns are read
   up to ceil(n / TC) * TC; the caller's h has ld >= that (gather pads with zeros); only n are written. */
enum { TV = 4, TC = 16 };

void ilk_vocab_top1__c99(int32_t *top, float *conf, float *zl, float *lse, const float *h, const float *E, long D,
                         long V, long n, long ld)
{
  for (long c0 = 0; c0 < n; c0 += TC) {
    const long nc = n - c0 < TC ? n - c0 : TC;
    float mx[TC];
    double sum[TC];
    int32_t arg[TC];
    for (int t = 0; t < TC; t++) { mx[t] = -INFINITY; sum[t] = 0.0; arg[t] = 0; }
    for (long v0 = 0; v0 < V; v0 += TV) {
      const long nv = V - v0 < TV ? V - v0 : TV;
      float acc[TV][TC];
      for (int u = 0; u < TV; u++) for (int t = 0; t < TC; t++) acc[u][t] = 0.0f;
      if (nv == TV && ld - c0 >= TC) {
        const float *e0 = E + v0 * D, *e1 = e0 + D, *e2 = e1 + D, *e3 = e2 + D;
        for (long d = 0; d < D; d++) {
          const float *hd = h + d * ld + c0;
          const float a0 = e0[d], a1 = e1[d], a2 = e2[d], a3 = e3[d];
#pragma GCC unroll 16
          for (int t = 0; t < TC; t++) {
            acc[0][t] += a0 * hd[t]; acc[1][t] += a1 * hd[t]; acc[2][t] += a2 * hd[t]; acc[3][t] += a3 * hd[t];
          }
        }
      } else {
        for (long u = 0; u < nv; u++)
          for (long d = 0; d < D; d++)
            for (long t = 0; t < nc; t++) acc[u][t] += E[(v0 + u) * D + d] * h[d * ld + c0 + t];
      }
      for (long t = 0; t < nc; t++)
        for (long u = 0; u < nv; u++) {
          const float z = acc[u][t];
          if (z > mx[t]) {
            sum[t] = sum[t] * exp((double)mx[t] - (double)z) + 1.0;
            mx[t] = z; arg[t] = (int32_t)(v0 + u);
          } else {
            sum[t] += (double)expf(fmaxf(z - mx[t], -87.33654f));
          }
        }
    }
    for (long t = 0; t < nc; t++) {
      top[c0 + t] = arg[t];
      zl[c0 + t] = mx[t];
      lse[c0 + t] = (float)((double)mx[t] + log(sum[t]));
      conf[c0 + t] = (float)(1.0 / sum[t]);
    }
  }
}
