/* decide_auto: host code of the metal tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "_runtime.h"
#include "ilk.h"
#include "ilk_metal.h"

long ilk_decide_auto__metal(void *m, void *ag, const int32_t *ids, const int32_t *pos, const int32_t *seg,
                          const int32_t *os, const int32_t *oe, float *z, long L, long qs, long qe, long K)
{
  /* tokens: on the M4 mini (macOS 27.0.1, `bench engines`, warm medians, 2026-12-05) the CPU wins to 64 tokens
     (64: 1043 against 1054 µs) and the GPU from 66 (1298 against 1246 µs): at 65 the CPU's padded width steps
     from 64 to 96 columns. Measured on one machine, warm; a property of the M4, not of the metal tier. */
  #define MAYAZ_GPU_FROM 65
  if (ag && L >= MAYAZ_GPU_FROM) return ilk_decide_gpu(m, ag, ids, pos, seg, os, oe, z, L, qs, qe, K);
  return ilk_decide(m, ids, pos, seg, os, oe, z, L, qs, qe, K);
}
