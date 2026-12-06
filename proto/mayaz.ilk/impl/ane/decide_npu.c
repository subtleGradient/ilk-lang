/* decide_npu: host code of the ane tier (the encoder on the Neural Engine, through Core ML; the input columns and the
   head on the CPU, as bound). The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "_runtime.h"
#include "ilk.h"

long ilk_decide_npu__ane(void *m, void *an, const int32_t *ids, const int32_t *pos, const int32_t *seg,
                         const int32_t *os, const int32_t *oe, float *z, long L, long qs, long qe, long K)
{
  mayaz_model *M = (mayaz_model *)m;
  mayaz_npu *N = (mayaz_npu *)an;
  if (!N || N->host_w != M->packed) return -5;     /* an must be opened from this m */
  if (L < 1 || L > MAXL || K < 1 || K > MAXK || qs < 0 || qe > L || qs > qe) return -1;
  for (long i = 0; i < L; i++) if (ids[i] < 0 || ids[i] >= NV || pos[i] < 0 || pos[i] >= MAXP) return -2;
  for (long o = 0; o < K; o++) if (os[o] < 0 || os[o] >= L || oe[o] < 0 || oe[o] >= L) return -3;
  const int b = ane_bucket(N, L);
  if (b < 0) return -1;                             /* longer than the longest compiled length */
  const long Lb = N->Lb[b];                         /* every row of the graph's inputs and of h is Lb wide */
  /* CPU: the graph's inputs, padded to Lb (padding: zero vectors, angle 0, and a mask that sees only itself) */
  ilk_embed(N->x0, M->emb, M->emb_norm, ids, L, Lb, NV);
  ilk_rope_gather(N->cs, N->sn, M->rope_cos, M->rope_sin, pos, L, Lb);
  ilk_bias(N->mg, N->ml, pos, seg, L, Lb, Lb);
  /* Neural Engine: seven layers, final_norm, the head layer, head_norm -> h [256][Lb] */
  if (ane_predict(N, b)) return -10;
  /* CPU: the head, as decide */
  ilk_pool(N->qv, N->ov, N->h, os, oe, qs, qe, K, Lb, 64);
  ilk_gemm(N->qp, M->pq_bias, N->qv, M->proj_q, 32, 256, 512, 32, 32, 32, 32, 32, 512 * 32);
  ilk_ln(N->qn, N->qp, M->norm_q, M->norm_q_b, 1, 32);
  ilk_gemm(N->vp, M->pv_bias, N->ov, M->proj_v, 64, 256, 512, 64, 64, 64, 32, 32, 512 * 32);
  ilk_ln(N->vn, N->vp, M->norm_v, NULL, K, 64);
  ilk_gemm(N->u, NULL, N->qn, M->bil, 32, 256, 256, 32, 32, 32, 32, 32, 256 * 32);
  ilk_bilin(z, N->vn, N->u, K, 64, 32);
  return 0;
}
