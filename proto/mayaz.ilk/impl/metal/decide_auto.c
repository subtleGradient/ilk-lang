/* decide_auto: host code of the metal tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "_runtime.h"
#include "ilk.h"
#include "ilk_metal.h"

long ilk_decide_auto__metal(void *m, void *ag, const int32_t *ids, const int32_t *pos, const int32_t *seg,
                          const int32_t *os, const int32_t *oe, float *z, long L, long qs, long qe, long K)
{
  #define MAYAZ_GPU_FROM 289                 /* tokens: PROVISIONAL, the M1's crossover until measured on the M4 */
  if (ag && L >= MAYAZ_GPU_FROM) return ilk_decide_gpu(m, ag, ids, pos, seg, os, oe, z, L, qs, qe, K);
  return ilk_decide(m, ids, pos, seg, os, oe, z, L, qs, qe, K);
}
