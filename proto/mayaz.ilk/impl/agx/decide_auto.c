/* decide_auto: host code of the GPU tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "_runtime.h"
#include "ilk.h"
#include "ilk_agx.h"

long ilk_decide_auto__agx(void *m, void *ag, const int32_t *ids, const int32_t *pos, const int32_t *seg,
                          const int32_t *os, const int32_t *oe, float *z, long L, long qs, long qe, long K)
{
  #define MAYAZ_GPU_FROM 289                 /* tokens: the first 16-token step past 272, where the CPU still won */
  /* its own tier's decide_gpu by cell name: the library then loads before decide_gpu is bound (a focused check
     after a runtime change) */
  if (ag && L >= MAYAZ_GPU_FROM) return ilk_decide_gpu__agx(m, ag, ids, pos, seg, os, oe, z, L, qs, qe, K);
  return ilk_decide(m, ids, pos, seg, os, oe, z, L, qs, qe, K);
}
