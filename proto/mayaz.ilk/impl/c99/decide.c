/* decide: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */
#include "_prelude.h"
#include "ilk.h"

long ilk_decide__c99(void *m, const int32_t *ids, const int32_t *pos, const int32_t *seg, const int32_t *os,
                     const int32_t *oe, float *z, long L, long qs, long qe, long K)
{
  mayaz_model *M = (mayaz_model *)m;
  if (L < 1 || L > MAXL || K < 1 || K > MAXK || qs < 0 || qe > L || qs > qe) return -1;
  for (long i = 0; i < L; i++) if (ids[i] < 0 || ids[i] >= NV || pos[i] < 0 || pos[i] >= MAXP) return -2;
  for (long o = 0; o < K; o++) if (os[o] < 0 || os[o] >= L || oe[o] < 0 || oe[o] >= L) return -3;
  const long Lp = (L + 31) & ~31L, Lq = (L + 15) & ~15L;   /* Lp: row stride (128-byte rows); Lq: columns of work */
  float *w = M->ws;
  float *xT = w; w += 256 * Lp;  float *aT = w; w += 256 * Lp;  float *qk = w; w += 512 * Lp;
  float *v = w;  w += Lp * 256;  float *oT = w; w += 256 * Lp;  float *gu = w; w += 768 * Lp;
  float *g = w;  w += 384 * Lp;  float *s = w;  w += Lp * Lp;   float *bg = w; w += Lp * Lp;
  float *bl = w; w += Lp * Lp;   float *cs = w; w += 32 * Lp;   float *sn = w; w += 32 * Lp;
  float *qv = w; w += 512 * 32;  float *ov = w; w += 512 * 64;  float *qp = w; w += 256 * 32;
  float *qn = w; w += 256 * 32;  float *vp = w; w += 256 * 64;  float *vn = w; w += 256 * 64;
  float *u = w;  w += 256 * 32;  float *rr = w; w += Lp;
  ilk_embed(xT, M->emb, M->emb_norm, ids, L, Lp, NV);
  ilk_rope_gather(cs, sn, M->rope_cos, M->rope_sin, pos, L, Lp);
  ilk_bias(bg, bl, pos, seg, L, Lq, Lp);
  for (int l = 0; l < 8; l++) {
    const layer_w *W = &M->layer[l];
    const float *mask = (l == 1 || l == 2 || l == 4 || l == 5) ? bl : bg;
    const float *a = xT;
    if (l) { ilk_ln(aT, xT, W->attn_norm, NULL, Lq, Lp); a = aT; }
    ilk_gemm(qk, NULL, a, W->wqkv, Lq, 512, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
    ilk_gemm(v, NULL, W->wqkv + 16 * 256 * 32, a, 256, Lq, 256, 256, 256, 32, Lp, 256 * 32, 32);
    ilk_rope(qk, cs, sn, Lq, Lp);
    for (long h = 0; h < 4; h++) {
      ilk_gemm(s, mask, qk + h * 64 * Lp, qk + (256 + h * 64) * Lp, Lq, Lq, 64, Lp, Lp, Lp, Lp, 32, 32);
      ilk_softmax(s, rr, Lq, Lq, Lp);
      ilk_gemm(oT + h * 64 * Lp, NULL, s, v + h * 64, Lq, 64, Lq, Lp, Lp, Lp, 256, 32, 32);
      ilk_colscale(oT + h * 64 * Lp, rr, 64, Lq, Lp);
    }
    ilk_gemm(xT, xT, oT, W->wo, Lq, 256, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
    ilk_ln(aT, xT, W->mlp_norm, NULL, Lq, Lp);
    ilk_gemm(gu, NULL, aT, W->wi, Lq, 768, 256, Lp, Lp, Lp, 32, 32, 256 * 32);
    ilk_geglu(g, gu, Lq, Lp);
    ilk_gemm(xT, xT, g, W->wmo, Lq, 256, 384, Lp, Lp, Lp, 32, 32, 384 * 32);
    if (l == 6) { ilk_ln(aT, xT, M->final_norm, NULL, Lq, Lp); float *t = xT; xT = aT; aT = t; }
  }
  ilk_ln(aT, xT, M->head_norm, M->head_norm_b, Lq, Lp);
  ilk_pool(qv, ov, aT, os, oe, qs, qe, K, Lp, 64);
  ilk_gemm(qp, M->pq_bias, qv, M->proj_q, 32, 256, 512, 32, 32, 32, 32, 32, 512 * 32);
  ilk_ln(qn, qp, M->norm_q, M->norm_q_b, 1, 32);
  ilk_gemm(vp, M->pv_bias, ov, M->proj_v, 64, 256, 512, 64, 64, 64, 32, 32, 512 * 32);
  ilk_ln(vn, vp, M->norm_v, NULL, K, 64);
  ilk_gemm(u, NULL, qn, M->bil, 32, 256, 256, 32, 32, 32, 32, 32, 256 * 32);
  ilk_bilin(z, vn, u, K, 64, 32);
  return 0;
}
