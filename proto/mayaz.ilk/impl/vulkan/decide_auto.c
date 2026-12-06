/* decide_auto: host code of the GPU tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "_runtime.h"
#include "ilk.h"
#include "ilk_vulkan.h"

long ilk_decide_auto__vulkan(void *m, void *ag, const int32_t *ids, const int32_t *pos, const int32_t *seg,
                             const int32_t *os, const int32_t *oe, float *z, long L, long qs, long qe, long K)
{
  /* tokens: on tosh (GTX 1080 and an i7-7700K, warm medians, 2026-12-05) the GPU wins at every length: 1 token
     0.81 against 3.6 ms (short synthetic rows), 23 tokens 0.76 against 5.0, 565 tokens 3.4 against 134 (`bench
     engines`). So the GPU from 1 token, and the CPU only without a GPU handle. Measured on one machine: a property
     of tosh, not of the vulkan tier (on the M1 the agx tier holds the binding, at 289). */
  #define MAYAZ_GPU_FROM 1
  /* its own tier's decide_gpu by cell name: where another GPU tier holds the binding (agx on the M1), this
     library has no ilk_decide_gpu */
  if (ag && L >= MAYAZ_GPU_FROM) return ilk_decide_gpu__vulkan(m, ag, ids, pos, seg, os, oe, z, L, qs, qe, K);
  return ilk_decide(m, ids, pos, seg, os, oe, z, L, qs, qe, K);
}
