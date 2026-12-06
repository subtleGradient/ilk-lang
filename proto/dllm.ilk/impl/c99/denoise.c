/* denoise: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   Activations are feature-major [features][Lp]; the work covers Lq = ceil16(L) columns (padding columns hold
   finite values and are masked out as keys). Sizes come from the handle (weights.toml), so the same code runs any
   head count, head_dim, ff width, with or without q/k norm and q/k/v biases. */
#include "_prelude.h"
#include "ilk.h"

long ilk_denoise__c99(void *mm, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse, long L,
                      long lo, long hi, long bs)
{
  dllm_model *m = (dllm_model *)mm;
  if (L < 1 || L > DLLM_MAXL || lo < 0 || lo > hi || hi > L || bs < 0) return -1;
  for (long i = 0; i < L; i++) if (ids[i] < 0 || ids[i] >= m->vocab) return -2;
  if (bs > 0) {                           /* BD3LM: no pad tokens (not a column yet); the cached path when asked */
    for (long i = 0; i < L; i++) if (ids[i] == m->pad_id) return -4;
    if (m->kv_on) return dllm_bd3lm_denoise(m, ids, top, conf, zl, lse, L, lo, hi, bs);
  }
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, V = m->vocab;
  const long NQ = H * hd, NK = KV * hd, rep = H / KV;
  const long Lp = (L + 31) & ~31L, Lq = (L + 15) & ~15L;
  const dllm_arena A = dllm_layout(m, Lp);
  float *w = m->ws;
  float *x = w + A.x, *a = w + A.a, *q = w + A.qkv, *k = q + NQ * Lp, *v = k + NK * Lp, *vt = w + A.vt;
  float *o = w + A.o, *s = w + A.s, *bm = w + A.bm, *rr = w + A.rr, *cs = w + A.cs, *sn = w + A.sn;
  float *gu = w + A.gu, *g = w + A.g, *hm = w + A.hm;
  int32_t *kb = (int32_t *)(w + A.kb), *qb = (int32_t *)(w + A.qb), *cols = (int32_t *)(w + A.cols);
  int32_t *t1 = (int32_t *)(w + A.top);
  float *c1 = w + A.conf, *z1 = w + A.zl, *l1 = w + A.lse;

  ilk_embed(x, m->emb, ids, D, L, Lp, V);
  ilk_rope_gather(cs, sn, m->rope_cos, m->rope_sin, hd, 0, L, Lp, DLLM_MAXP);
  const float *bias = NULL;
  if (bs > 0 || Lq > L) {                 /* staircase, or padding keys to hide; else every key is visible */
    /* staircase ids 2 (i / bs) + (i >= lo): rows before lo are the cached prefix and never read rows from lo on,
       even in their own block (the README encodes the prefix before the block exists) */
    for (long i = 0; i < Lq; i++)
      kb[i] = qb[i] = i < L ? (int32_t)(bs > 0 ? 2 * (i / bs) + (i >= lo) : 0) : (int32_t)1 << 30;
    ilk_mask(bm, kb, qb, Lq, Lq, Lp);
    bias = bm;
  }
  for (long l = 0; l < m->layers; l++) {
    const dllm_layer *W = &m->layer[l];
    ilk_rmsnorm(a, x, W->attn_norm, D, Lq, Lp);
    ilk_gemm(q, NULL, a, W->wqkv, Lq, NQ + 2 * NK, D, Lp, Lp, Lp, 32, 32, 32 * D);
    if (W->bqkv) ilk_addbias(q, W->bqkv, NQ + 2 * NK, Lq, Lp);
    if (W->qn) { ilk_qknorm(q, W->qn, H, hd, Lq, Lp); ilk_qknorm(k, W->kn, KV, hd, Lq, Lp); }
    ilk_rope_heads(q, cs, sn, H, hd, Lq, Lp);
    ilk_rope_heads(k, cs, sn, KV, hd, Lq, Lp);
    ilk_transpose(vt, v, NK, Lq, Lp, NK);
    for (long h = 0; h < H; h++) {
      const long kvh = h / rep;
      ilk_gemm(s, bias, q + h * hd * Lp, k + kvh * hd * Lp, Lq, Lq, hd, Lp, Lp, Lp, Lp, 32, 32);
      ilk_softmax(s, rr, Lq, Lq, Lp);
      ilk_gemm(o + h * hd * Lp, NULL, s, vt + kvh * hd, Lq, hd, Lq, Lp, Lp, Lp, NK, 32, 32);
      ilk_colscale(o + h * hd * Lp, rr, hd, Lq, Lp);
    }
    ilk_gemm(x, x, o, W->wo, Lq, D, NQ, Lp, Lp, Lp, 32, 32, 32 * NQ);
    ilk_rmsnorm(a, x, W->mlp_norm, D, Lq, Lp);
    ilk_gemm(gu, NULL, a, W->wi, Lq, 2 * F, D, Lp, Lp, Lp, 32, 32, 32 * D);
    ilk_swiglu(g, gu, F, Lq, Lp);
    ilk_gemm(x, x, g, W->wmo, Lq, D, F, Lp, Lp, Lp, 32, 32, 32 * F);
  }
  ilk_rmsnorm(a, x, m->final_norm, D, Lq, Lp);
  long n = 0;
  for (long p = lo; p < hi; p++) if (ids[p] == m->mask_id) cols[n++] = (int32_t)p;
  if (n) {
    const long ldh = (n + 31) & ~31L;
    ilk_gather(hm, a, cols, D, n, Lp, ldh);
    ilk_vocab_top1(t1, c1, z1, l1, hm, m->emb, D, V, n, ldh);
  }
  for (long p = lo, j = 0; p < hi; p++) {
    const int masked = j < n && cols[j] == p;
    top[p - lo] = masked ? t1[j] : -1;
    conf[p - lo] = masked ? c1[j] : -1.0f;
    if (zl) zl[p - lo] = masked ? z1[j] : 0.0f;
    if (lse) lse[p - lo] = masked ? l1[j] : 0.0f;
    j += masked;
  }
  return n;
}
