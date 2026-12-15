/* BD3LM (Qwen3-0.6B block diffusion): the finished-block K/V cache and the README's block schedule, for the
   portable tier. The oracle is proto/dllm/ref/spec.py (bd3lm_generate, BlockCache, bd3lm_block_logits).

   denoise with bs > 0 and the cache on: rows [0, lo) are the prefix, rows [lo, L) the block. The prefix never
   reads the block, even a prompt tail sharing its physical block: the model card README's cache (rev 60f77bb),
   kept on purpose and noted in proto/dllm/ref/spec.py (the framework left-pads instead; training would not cut). The prefix's K/V come
   from the cache: the longest reusable part is kept and the rest encoded once (reading the cache), then only the
   block's rows are encoded, reading the cached K/V and themselves. The result equals the uncached denoise (a full
   row whose rows before lo never read rows from lo on), to float32 rounding; the evidence checks both.

   The cache lives in the arena (kv_off), K feature-major [KV hd][MAXC] per layer (the score gemm reads it as Q with
   ldq = MAXC) and V token-major [MAXC][KV hd] (the value gemm reads it as Q with ldq = KV hd), so the new rows'
   K/V are written straight into it by two cells (transpose) and attention reads cached and new keys as one. */
#include "_prelude.h"
#include "ilk.h"

static inline float *kcache(dllm_model *m, long l) {
  const size_t NK = (size_t)m->kv_heads * m->head_dim;
  return m->ws + m->kv_off + (size_t)l * 2 * NK * DLLM_MAXC;
}
static inline float *vcache(dllm_model *m, long l) { return kcache(m, l) + (size_t)m->kv_heads * m->head_dim * DLLM_MAXC; }

/* the staircase id of canvas row i: 2 (i / bs), plus 1 from the block start lo on (rows before lo never read rows
   from lo on, even in their own physical block) */
static inline int32_t stair(long i, long bs, long lo) { return (int32_t)(2 * (i / bs) + (i >= lo)); }

/* One encode on the handle's threads, cut by the sizes alone like denoise (gemm by 128 output features, heads and
   attention by head, column-wise cells by 32 columns, the head by DLLM_SLICES vocabulary slices merged in order),
   so the bits do not depend on the thread count. */
enum { BD_GJ = 128, BD_GC = 32 };

typedef struct {
  dllm_model *m;
  const dllm_layer *W;
  float *x, *a, *q, *k, *v, *kt, *o, *s, *rr, *cs, *sn, *gu, *g, *hm, *bm, *kc, *vc;
  int32_t *t1; float *c1, *z1, *l1;
  const float *norm;
  long c, J, Lp, Lq, big, n, ldh, vs;
  float *C; const float *Z0, *P, *Q; long GJ, GK, qb;
} bd_job;

static long bd_min(long a, long b) { return a < b ? a : b; }

static void bd_t_gemm(void *p, long i, int tid)
{
  (void)tid;
  bd_job *j = p;
  const long j0 = i * BD_GJ, nj = bd_min(BD_GJ, j->GJ - j0);
  ilk_gemm(j->C + j0 * j->Lp, j->Z0 ? j->Z0 + j0 * j->Lp : NULL, j->P, j->Q + (j0 / 32) * j->qb, j->Lq, nj, j->GK,
           j->Lp, j->Lp, j->Lp, 32, 32, j->qb);
}

static void bd_gemm(bd_job *j, float *C, const float *Z0, const float *P, const float *Q, long J, long K)
{
  j->C = C; j->Z0 = Z0; j->P = P; j->Q = Q; j->GJ = J; j->GK = K; j->qb = 32 * K;
  dllm_par(j->m, (J + BD_GJ - 1) / BD_GJ, bd_t_gemm, j);
}

static void bd_t_rmsnorm(void *p, long i, int tid)
{
  (void)tid;
  bd_job *j = p;
  const long c0 = i * BD_GC;
  ilk_rmsnorm(j->a + c0, j->x + c0, j->norm, j->m->d, bd_min(BD_GC, j->Lq - c0), j->Lp);
}

static void bd_rmsnorm(bd_job *j, const float *w)
{
  j->norm = w;
  dllm_par(j->m, (j->Lq + BD_GC - 1) / BD_GC, bd_t_rmsnorm, j);
}

/* [bias], [q/k norm] and the turn per q and k head; then the new rows' K into the cache (k head by k head, through
   kt) and V into the token-major cache, in blocks of 128 features */
static void bd_heads(void *p, long i, int tid)
{
  (void)tid;
  bd_job *j = p;
  dllm_model *m = j->m;
  const long H = m->heads, KV = m->kv_heads, hd = m->head_dim, Lp = j->Lp, Lq = j->Lq, NK = KV * hd;
  if (i < H + KV) {
    float *xh = i < H ? j->q + i * hd * Lp : j->k + (i - H) * hd * Lp;
    if (j->W->bqkv) ilk_addbias(xh, j->W->bqkv + i * hd, hd, Lq, Lp);
    if (j->W->qn) ilk_qknorm(xh, i < H ? j->W->qn : j->W->kn, 1, hd, Lq, Lp);
    ilk_rope_heads(xh, j->cs, j->sn, 1, hd, Lq, Lp);
    if (i >= H) {                           /* k head -> [Lq][hd] -> cache rows (i - H) hd .. +hd, columns c .. */
      const long r0 = (i - H) * hd;
      ilk_transpose(j->kt + r0, xh, hd, Lq, Lp, NK);
      ilk_transpose(j->kc + r0 * DLLM_MAXC + j->c, j->kt + r0, Lq, hd, NK, DLLM_MAXC);
    }
  } else {
    const long r0 = (i - H - KV) * 128;
    if (j->W->bqkv) ilk_addbias(j->v + r0 * Lp, j->W->bqkv + (H + KV) * hd + r0, bd_min(128, NK - r0), Lq, Lp);
    ilk_transpose(j->vc + j->c * NK + r0, j->v + r0 * Lp, bd_min(128, NK - r0), Lq, Lp, NK);
  }
}

static void bd_attn(void *p, long h, int tid)
{
  bd_job *j = p;
  dllm_model *m = j->m;
  const long hd = m->head_dim, Lp = j->Lp, Lq = j->Lq, J = j->J, kvh = h / (m->heads / m->kv_heads);
  const long NK = m->kv_heads * hd;
  float *s = j->s + (size_t)tid * j->big * j->big, *rr = j->rr + tid * j->big;
  ilk_gemm(s, j->bm, j->q + h * hd * Lp, j->kc + kvh * hd * DLLM_MAXC, Lq, J, hd, Lp, Lp, Lp, DLLM_MAXC, 32, 32);
  ilk_softmax(s, rr, J, Lq, Lp);
  ilk_gemm(j->o + h * hd * Lp, NULL, s, j->vc + kvh * hd, Lq, hd, J, Lp, Lp, Lp, NK, 32, 32);
  ilk_colscale(j->o + h * hd * Lp, rr, hd, Lq, Lp);
}

static void bd_swiglu(void *p, long i, int tid)
{
  (void)tid;
  bd_job *j = p;
  const long c0 = i * BD_GC;
  ilk_swiglu(j->g + c0, j->gu + c0, j->m->ff, bd_min(BD_GC, j->Lq - c0), j->Lp);
}

static void bd_head(void *p, long k, int tid)
{
  (void)tid;
  bd_job *j = p;
  dllm_model *m = j->m;
  const long v0 = k * j->vs, nv = bd_min(j->vs, m->vocab - v0);
  if (nv <= 0) return;
  ilk_vocab_top1(j->t1 + k * j->big, j->c1 + k * j->big, j->z1 + k * j->big, j->l1 + k * j->big, j->hm,
                 m->emb + v0 * m->d, m->d, nv, j->n, j->ldh);
}

/* Encode canvas rows [c, c + n) (ids is the whole canvas) reading the cached rows [0, c), and write their K/V into
   cache rows [c, c + Lq) (Lq covers the key padding up to ceil16(c + n)). With head, leaves the final-normed hidden
   states of the new rows in j->a [D][Lp]. The job keeps the arena pointers for the caller's head. */
static void encode(dllm_model *m, bd_job *j, const int32_t *ids, long c, long n, long bs, long lo, int head)
{
  const long D = m->d, H = m->heads, KV = m->kv_heads, hd = m->head_dim, F = m->ff, V = m->vocab;
  const long NQ = H * hd, NK = KV * hd;
  const long J = (c + n + 15) & ~15L;                    /* keys: cached + new, padded to 16 */
  const long Lq = (J - c + 15) & ~15L, Lp = (Lq + 31) & ~31L;
  const long big = ((J > Lq ? J : Lq) + 31) & ~31L;      /* the arena layout must hold s and bm [J][Lp] */
  const dllm_arena A = dllm_layout(m, big);
  float *w = m->ws;
  memset(j, 0, sizeof *j);
  j->m = m; j->c = c; j->J = J; j->Lq = Lq; j->Lp = Lp; j->big = big;
  j->x = w + A.x; j->a = w + A.a; j->q = w + A.qkv; j->k = j->q + NQ * Lp; j->v = j->k + NK * Lp; j->kt = w + A.vt;
  j->o = w + A.o; j->s = w + A.s; j->rr = w + A.rr; j->cs = w + A.cs; j->sn = w + A.sn; j->gu = w + A.gu;
  j->g = w + A.g; j->hm = w + A.hm; j->bm = w + A.bm;
  j->t1 = (int32_t *)(w + A.top); j->c1 = w + A.conf; j->z1 = w + A.zl; j->l1 = w + A.lse;
  int32_t *kb = (int32_t *)(w + A.kb), *qb = (int32_t *)(w + A.qb);

  ilk_embed(j->x, m->emb, ids + c, D, n, Lp, V);
  ilk_rope_gather(j->cs, j->sn, m->rope_cos, m->rope_sin, hd, c, n, Lp, DLLM_MAXP);
  for (long t = 0; t < J; t++) kb[t] = t < c + n ? stair(t, bs, lo) : (int32_t)1 << 30;
  for (long i = 0; i < Lq; i++) qb[i] = i < n ? stair(c + i, bs, lo) : (int32_t)1 << 30;
  ilk_mask(j->bm, kb, qb, J, Lq, Lp);
  for (long l = 0; l < m->layers; l++) {
    const dllm_layer *W = &m->layer[l];
    j->W = W; j->kc = kcache(m, l); j->vc = vcache(m, l);
    bd_rmsnorm(j, W->attn_norm);
    bd_gemm(j, j->q, NULL, j->a, W->wqkv, NQ + 2 * NK, D);
    dllm_par(m, H + KV + (NK + 127) / 128, bd_heads, j);
    dllm_par(m, H, bd_attn, j);
    bd_gemm(j, j->x, j->x, j->o, W->wo, D, NQ);
    bd_rmsnorm(j, W->mlp_norm);
    bd_gemm(j, j->gu, NULL, j->a, W->wi, 2 * F, D);
    dllm_par(m, (Lq + BD_GC - 1) / BD_GC, bd_swiglu, j);
    bd_gemm(j, j->x, j->x, j->g, W->wmo, D, F);
  }
  if (head) bd_rmsnorm(j, m->final_norm);
}

long dllm_bd3lm_denoise(dllm_model *m, const int32_t *ids, int32_t *top, float *conf, float *zl, float *lse, long L,
                        long lo, long hi, long bs)
{
  if (!m->kv_off) return -1;
  bd_job j;
  dllm_pool_active(m, 1);
  /* the prefix [0, lo): reuse the cached rows that are still valid, encode the rest once */
  if (m->kv_bs != bs) m->kv_n = 0;
  long same = 0;
  while (same < m->kv_n && same < lo && m->kv_ids[same] == ids[same]) same++;
  /* rows of a physical block that was complete when they were encoded hold for any longer prefix; rows of the
     block the cached prefix ended in hold only for that same prefix */
  const long r = (same == lo && m->kv_n == lo) ? lo : same / bs * bs;
  if (r < lo) {
    encode(m, &j, ids, r, lo - r, bs, lo, 0);
    memcpy(m->kv_ids + r, ids + r, (size_t)(lo - r) * sizeof(int32_t));
  }
  m->kv_n = lo; m->kv_bs = bs;
  /* the block [lo, L): encoded on top of the prefix (its K/V land past kv_n: scratch for the next call) */
  const long D = m->d, V = m->vocab;
  long n = 0;
  int32_t cols[DLLM_MAXL];
  for (long p = lo; p < hi; p++) if (ids[p] == m->mask_id) cols[n++] = (int32_t)(p - lo);
  if (L > lo) encode(m, &j, ids, lo, L - lo, bs, lo, n > 0);
  if (n) {
    j.n = n;
    j.ldh = (n + 31) & ~31L;
    j.vs = ((V + DLLM_SLICES - 1) / DLLM_SLICES + 31) & ~31L;
    ilk_gather(j.hm, j.a, cols, D, n, j.Lp, j.ldh);
    dllm_par(m, DLLM_SLICES, bd_head, &j);
    /* merge the slices in order, as denoise does */
    const long B = j.big;
    for (long c = 0; c < n; c++) {
      long b = 0;
      for (long k = 1; k < DLLM_SLICES && k * j.vs < V; k++) if (j.z1[k * B + c] > j.z1[b * B + c]) b = k;
      const double zm = j.z1[b * B + c];
      double sum = 0.0;
      for (long k = 0; k < DLLM_SLICES && k * j.vs < V; k++) sum += exp((double)j.l1[k * B + c] - zm);
      j.t1[c] = (int32_t)(b * j.vs) + j.t1[b * B + c];
      j.z1[c] = (float)zm;
      j.l1[c] = (float)(zm + log(sum));
      j.c1[c] = (float)(1.0 / sum);
    }
  }
  dllm_pool_active(m, 0);
  for (long p = lo, i = 0; p < hi; p++) {
    const int masked = i < n && cols[i] == p - lo;
    top[p - lo] = masked ? j.t1[i] : -1;
    conf[p - lo] = masked ? j.c1[i] : -1.0f;
    if (zl) zl[p - lo] = masked ? j.z1[i] : 0.0f;
    if (lse) lse[p - lo] = masked ? j.l1[i] : 0.0f;
    i += masked;
  }
  return n;
}

/* The README BD3LM schedule (spec.py bd3lm_generate, temperature 0, low-confidence remasking, stop "block"): the
   canvas x[0, L) holds the prompt (P tokens) then masks. Blocks are physical: each fills the current block of bs
   (the first one may be shorter), steps per block spb = ceil(steps / ceil((L - P) / bs)), a block of cur rows runs
   min(cur, spb) steps committing base + (i < rem) each (base, rem = divmod(cur, spb)). Steps are numbered over the
   whole generation, so s0 .. s1 can resume or watch it. A block starts only if no earlier generated block holds
   <|im_end|>: after that every step is a no-op and the masks stay. This is the dllm framework's stop rule (_refs/dllm
   rev ca17675, samplers/bd3lm.py:431-434), not the model card README's (rev 60f77bb, generate() L220-223), which
   stops after the first step that commits <|im_end|> and so returns a block of masks for short answers ("What is
   the capital of France?" -> 27 masks + <|im_end|>, golden chat-short-readme-stop; the oracle keeps it as
   stop="readme" for comparison only). Each step is one
   denoise over x[0, T1) with lo = T0 (the block), bs > 0. */
long dllm_bd3lm_steps(long L, long P, long steps, long bs)
{
  const long N = L - P;
  if (L > DLLM_MAXL || P < 0 || N < 1 || bs < 1 || steps < 1) return -1;
  const long nb = (N + bs - 1) / bs, spb = (steps + nb - 1) / nb;
  long total = 0;
  for (long T0 = P; T0 < L;) {
    const long cur = (bs - T0 % bs) < (L - T0) ? (bs - T0 % bs) : (L - T0);
    total += cur < spb ? cur : spb;
    T0 += cur;
  }
  return total;
}

long dllm_bd3lm_generate(dllm_model *m, int32_t *x, int32_t *at, long L, long P, long steps, long bs, long s0,
                         long s1)
{
  const long total = dllm_bd3lm_steps(L, P, steps, bs);
  if (total < 0) return -1;
  if (s0 < 0 || s0 > s1 || s1 > total) return -3;
  const long nb = (L - P + bs - 1) / bs, spb = (steps + nb - 1) / nb;
  int32_t *top = (int32_t *)(m->ws + m->gen_off);
  float *conf = m->ws + m->gen_off + DLLM_MAXL;
  long s = 0;
  for (long T0 = P; T0 < L && s < s1;) {
    const long cur = (bs - T0 % bs) < (L - T0) ? (bs - T0 % bs) : (L - T0), T1 = T0 + cur;
    const long ns = cur < spb ? cur : spb, base = cur / spb, rem = cur % spb;
    if (s + ns > s0) {
      for (long p = P; p < T0; p++) if (x[p] == m->eos_id) return 0;    /* stopped after an earlier block */
      for (long i = 0; i < ns; i++) {
        const long step = s + i;
        if (step < s0) continue;
        if (step >= s1) break;
        const long k = base + (i < rem);
        const long n = ilk_denoise(m, x, top, conf, NULL, NULL, T1, T0, T1, bs);
        if (n < 0) return n;
        for (long j = 0; j < k && j < n; j++) {
          long best = -1;
          for (long p = 0; p < cur; p++)
            if (top[p] >= 0 && (best < 0 || conf[p] > conf[best])) best = p;
          x[T0 + best] = top[best];
          if (at) at[T0 + best] = (int32_t)step;
          top[best] = -1;
        }
      }
    }
    s += ns;
    T0 = T1;
  }
  return 0;
}
