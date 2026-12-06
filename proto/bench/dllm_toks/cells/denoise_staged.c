/* denoise: the portable tier. The contract (signature, law, evidence, cage) is in ../../spec.ilk.
   Activations are feature-major [features][Lp]; the work covers Lq = ceil16(L) columns (padding columns hold
   finite values and are masked out as keys). Sizes come from the handle (weights.toml), so the same code runs any
   head count, head_dim, ff width, with or without q/k norm and q/k/v biases.
   Threads (_pool.c): each stage is cut into tasks by the sizes alone, never by the thread count, and every task
   computes its outputs exactly as one call over the whole would (gemm by 128 output features, attention by head,
   norms and the gate by 32 columns, the head by DLLM_SLICES vocabulary slices merged in slice order), so the
   result has the same bits for any DLLM_THREADS. */
#include "_prelude.h"
#include "ilk.h"

#include <time.h>
/* PROTOTYPE (proto/bench/dllm_toks): c99 denoise with wall-clock stage timers. Not a shipped cell. */
double dn_stage_ns[12]; long dn_stage_calls;
static double dn_now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
#define ST(k, stmt) do { double t_ = dn_now(); stmt; dn_stage_ns[k] += dn_now() - t_; } while (0)
enum { DN_GJ = 128, DN_GC = 32 };              /* gemm output features per task; columns per task of the column-wise cells */

typedef struct {
  dllm_model *m;
  const dllm_layer *W;
  float *x, *a, *q, *k, *v, *vt, *o, *s, *rr, *cs, *sn, *gu, *g, *hm;
  int32_t *t1; float *c1, *z1, *l1;
  const float *bias, *norm;
  long Lp, Lq, n, ldh, vs;
  /* the gemm of this dispatch */
  float *C; const float *Z0, *P, *Q; long I, J, K, qb;
} dn_job;

static long dn_min(long a, long b) { return a < b ? a : b; }

static void dn_t_gemm(void *c, long i, int tid)
{
  (void)tid;
  dn_job *j = c;
  const long j0 = i * DN_GJ, nj = dn_min(DN_GJ, j->J - j0);
  ilk_gemm(j->C + j0 * j->Lp, j->Z0 ? j->Z0 + j0 * j->Lp : NULL, j->P, j->Q + (j0 / 32) * j->qb, j->I, nj, j->K,
           j->Lp, j->Lp, j->Lp, 32, 32, j->qb);
}

/* C[J, Lp] (+= Z0) = packed weights Q (panels of K) over the activations P[K, Lp] */
static void dn_gemm(dn_job *j, float *C, const float *Z0, const float *P, const float *Q, long J, long K)
{
  j->C = C; j->Z0 = Z0; j->P = P; j->Q = Q; j->I = j->Lq; j->J = J; j->K = K; j->qb = 32 * K;
  dllm_par(j->m, (J + DN_GJ - 1) / DN_GJ, dn_t_gemm, j);
}

static void dn_t_rmsnorm(void *c, long i, int tid)
{
  (void)tid;
  dn_job *j = c;
  const long c0 = i * DN_GC;
  ilk_rmsnorm(j->a + c0, j->x + c0, j->norm, j->m->d, dn_min(DN_GC, j->Lq - c0), j->Lp);
}

static void dn_rmsnorm(dn_job *j, const float *w)
{
  j->norm = w;
  dllm_par(j->m, (j->Lq + DN_GC - 1) / DN_GC, dn_t_rmsnorm, j);
}

/* after the q|k|v product: [bias], [q/k norm] and the turn per head (q heads, then k heads), then v's transpose in
   blocks of 128 rows */
static void dn_heads(void *c, long i, int tid)
{
  (void)tid;
  dn_job *j = c;
  dllm_model *m = j->m;
  const long H = m->heads, KV = m->kv_heads, hd = m->head_dim, Lp = j->Lp, Lq = j->Lq;
  if (i < H + KV) {
    float *xh = i < H ? j->q + i * hd * Lp : j->k + (i - H) * hd * Lp;
    if (j->W->bqkv) ilk_addbias(xh, j->W->bqkv + i * hd, hd, Lq, Lp);
    if (j->W->qn) ilk_qknorm(xh, i < H ? j->W->qn : j->W->kn, 1, hd, Lq, Lp);
    ilk_rope_heads(xh, j->cs, j->sn, 1, hd, Lq, Lp);
  } else {
    const long r0 = (i - H - KV) * 128, NK = KV * hd;
    if (j->W->bqkv) ilk_addbias(j->v + r0 * Lp, j->W->bqkv + (H + KV) * hd + r0, dn_min(128, NK - r0), Lq, Lp);
    ilk_transpose(j->vt + r0, j->v + r0 * Lp, dn_min(128, NK - r0), Lq, Lp, NK);
  }
}

static void dn_attn(void *c, long h, int tid)
{
  dn_job *j = c;
  dllm_model *m = j->m;
  const long hd = m->head_dim, Lp = j->Lp, Lq = j->Lq, kvh = h / (m->heads / m->kv_heads), NK = m->kv_heads * hd;
  float *s = j->s + (size_t)tid * Lp * Lp, *rr = j->rr + tid * Lp;
  ilk_gemm(s, j->bias, j->q + h * hd * Lp, j->k + kvh * hd * Lp, Lq, Lq, hd, Lp, Lp, Lp, Lp, 32, 32);
  ilk_softmax(s, rr, Lq, Lq, Lp);
  ilk_gemm(j->o + h * hd * Lp, NULL, s, j->vt + kvh * hd, Lq, hd, Lq, Lp, Lp, Lp, NK, 32, 32);
  ilk_colscale(j->o + h * hd * Lp, rr, hd, Lq, Lp);
}

static void dn_swiglu(void *c, long i, int tid)
{
  (void)tid;
  dn_job *j = c;
  const long c0 = i * DN_GC;
  ilk_swiglu(j->g + c0, j->gu + c0, j->m->ff, dn_min(DN_GC, j->Lq - c0), j->Lp);
}

static void dn_head(void *c, long k, int tid)
{
  (void)tid;
  dn_job *j = c;
  dllm_model *m = j->m;
  const long v0 = k * j->vs, nv = dn_min(j->vs, m->vocab - v0);
  if (nv <= 0) return;
  ilk_vocab_top1(j->t1 + k * j->Lp, j->c1 + k * j->Lp, j->z1 + k * j->Lp, j->l1 + k * j->Lp, j->hm,
                 m->emb + v0 * m->d, m->d, nv, j->n, j->ldh);
}

long ilk_denoise__c99(void *mm, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse, long L,
                      long lo, long hi, long bs)
{
  dllm_model *m = (dllm_model *)mm;
  if (L < 1 || L > DLLM_MAXL || lo < 0 || lo > hi || hi > L || bs < 0) return -1;
  for (long i = 0; i < L; i++) if (ids[i] < 0 || ids[i] >= m->vocab) return -2;
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, V = m->vocab;
  const long NQ = H * hd, NK = KV * hd;
  const long Lp = (L + 31) & ~31L, Lq = (L + 15) & ~15L;
  const dllm_arena A = dllm_layout(m, Lp);
  float *w = m->ws;
  dn_job j = {0};
  j.m = m; j.Lp = Lp; j.Lq = Lq;
  j.x = w + A.x; j.a = w + A.a; j.q = w + A.qkv; j.k = j.q + NQ * Lp; j.v = j.k + NK * Lp; j.vt = w + A.vt;
  j.o = w + A.o; j.s = w + A.s; j.rr = w + A.rr; j.cs = w + A.cs; j.sn = w + A.sn; j.gu = w + A.gu; j.g = w + A.g;
  j.hm = w + A.hm;
  float *bm = w + A.bm;
  int32_t *kb = (int32_t *)(w + A.kb), *qb = (int32_t *)(w + A.qb), *cols = (int32_t *)(w + A.cols);
  j.t1 = (int32_t *)(w + A.top); j.c1 = w + A.conf; j.z1 = w + A.zl; j.l1 = w + A.lse;

  double t_all = dn_now();
  dllm_pool_active(m, 1);
  ilk_embed(j.x, m->emb, ids, D, L, Lp, V);
  ilk_rope_gather(j.cs, j.sn, m->rope_cos, m->rope_sin, hd, 0, L, Lp, DLLM_MAXP);
  j.bias = NULL;
  if (bs > 0 || Lq > L) {                 /* staircase, or padding keys to hide; else every key is visible */
    for (long i = 0; i < Lq; i++) kb[i] = qb[i] = i < L ? (int32_t)(bs > 0 ? i / bs : 0) : (int32_t)1 << 30;
    ilk_mask(bm, kb, qb, Lq, Lq, Lp);
    j.bias = bm;
  }
  for (long l = 0; l < m->layers; l++) {
    const dllm_layer *W = &m->layer[l];
    j.W = W;
    ST(0, dn_rmsnorm(&j, W->attn_norm));
    ST(1, dn_gemm(&j, j.q, NULL, j.a, W->wqkv, NQ + 2 * NK, D));
    ST(2, dllm_par(m, H + KV + (NK + 127) / 128, dn_heads, &j));
    ST(3, dllm_par(m, H, dn_attn, &j));
    ST(4, dn_gemm(&j, j.x, j.x, j.o, W->wo, D, NQ));
    ST(0, dn_rmsnorm(&j, W->mlp_norm));
    ST(5, dn_gemm(&j, j.gu, NULL, j.a, W->wi, 2 * F, D));
    ST(6, dllm_par(m, (Lq + DN_GC - 1) / DN_GC, dn_swiglu, &j));
    ST(7, dn_gemm(&j, j.x, j.x, j.g, W->wmo, D, F));
  }
  dn_rmsnorm(&j, m->final_norm);
  long n = 0;
  for (long p = lo; p < hi; p++) if (ids[p] == m->mask_id) cols[n++] = (int32_t)p;
  if (n) {
    j.n = n;
    j.ldh = (n + 31) & ~31L;
    j.vs = ((V + DLLM_SLICES - 1) / DLLM_SLICES + 31) & ~31L;
    ilk_gather(j.hm, j.a, cols, D, n, Lp, j.ldh);
    ST(8, dllm_par(m, DLLM_SLICES, dn_head, &j));
    /* merge the slices in order: the first slice holding the largest logit wins (the lowest id among equal ones);
       the log-sum-exp adds each slice's sum, exp(lse_k - zl), in double */
    for (long c = 0; c < n; c++) {
      long b = 0;
      for (long k = 1; k < DLLM_SLICES && k * j.vs < V; k++) if (j.z1[k * Lp + c] > j.z1[b * Lp + c]) b = k;
      const double zm = j.z1[b * Lp + c];
      double sum = 0.0;
      for (long k = 0; k < DLLM_SLICES && k * j.vs < V; k++) sum += exp((double)j.l1[k * Lp + c] - zm);
      j.t1[c] = (int32_t)(b * j.vs) + j.t1[b * Lp + c];
      j.z1[c] = (float)zm;
      j.l1[c] = (float)(zm + log(sum));
      j.c1[c] = (float)(1.0 / sum);
    }
  }
  dllm_pool_active(m, 0);
  dn_stage_ns[11] += dn_now() - t_all; dn_stage_calls++;
  for (long p = lo, i = 0; p < hi; p++) {
    const int masked = i < n && cols[i] == p;
    top[p - lo] = masked ? j.t1[i] : -1;
    conf[p - lo] = masked ? j.c1[i] : -1.0f;
    if (zl) zl[p - lo] = masked ? j.z1[i] : 0.0f;
    if (lse) lse[p - lo] = masked ? j.l1[i] : 0.0f;
    i += masked;
  }
  return n;
}
