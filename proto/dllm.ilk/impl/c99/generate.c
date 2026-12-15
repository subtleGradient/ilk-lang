/* generate: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   The README sampler at temperature 0 with low-confidence remasking: per block, num_transfer_tokens(block, steps
   per block) commits per step (base = bs / spb, one more for the first bs % spb steps), each the most confident
   still-masked position of the block (ties: the lower position, as a stable descending sort). */
#include "_prelude.h"
#include "ilk.h"

long ilk_generate__c99(void *mm, int32_t *x, int32_t *at, long L, long P, long steps, long bs, long s0, long s1)
{
  dllm_model *m = (dllm_model *)mm;
  if (m->block_diffusion) return dllm_bd3lm_generate(m, x, at, L, P, steps, bs, s0, s1);
  const long N = L - P;
  if (L > DLLM_MAXL || P < 0 || N < 1 || bs < 1 || N % bs || steps < 1 || steps % (N / bs)) return -1;
  if (s0 < 0 || s0 > s1 || s1 > steps) return -3;
  const long spb = steps / (N / bs), base = bs / spb, rem = bs % spb;
  int32_t *top = (int32_t *)(m->ws + m->gen_off);
  float *conf = m->ws + m->gen_off + DLLM_MAXL;
  for (long step = s0; step < s1; step++) {
    const long b = step / spb, i = step % spb, lo = P + b * bs, hi = lo + bs, k = base + (i < rem);
    const long n = ilk_denoise(m, x, top, conf, NULL, NULL, L, lo, hi, 0);
    if (n < 0) return n;
    for (long j = 0; j < k && j < n; j++) {
      long best = -1;
      for (long p = 0; p < bs; p++)
        if (top[p] >= 0 && (best < 0 || conf[p] > conf[best])) best = p;
      x[lo + best] = top[best];
      if (at) at[lo + best] = (int32_t)step;
      top[best] = -1;
    }
  }
  return 0;
}
